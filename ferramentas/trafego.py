#!/usr/bin/env python3
"""Leitura de desempenho do gestor de tráfego: junta Meta Ads, Utmify, Leona e checkout num período só
e diz, item por item, o que manter, pausar, retestar ou escalar (com justificativa).

Uso:
  python ferramentas/trafego.py ofertas/<id>/13-resultados/<inicio>_<fim>.json            # imprime o relatório
  python ferramentas/trafego.py ofertas/<id>/13-resultados/<inicio>_<fim>.json --salvar   # grava o .md ao lado

Entrada (JSON montado pelo gestor-de-trafego a partir dos conectores, mesmo período, moeda e fuso):
{
  "oferta": "atlas-mx", "canal": "direct" | "x1",
  "periodo": {"inicio": "2026-12-01", "fim": "2026-12-03"}, "moeda": "BRL", "fuso": "America/Sao_Paulo",
  "economia": {"cpa_maximo": 7.0, "custo_variavel_por_venda": 0.99},
  "regras": {"min_vendas_para_decidir": 3, "gasto_sem_venda_pausa_em_x_cpa": 1.5, "escala_se_cpa_ate_x_cpa": 0.7},
  "cobertura": {"meta": "ok", "utmify": "ok", "checkout": "sem acesso", "leona": "sem dados por etapa"},
  "itens": [
    {"nivel": "anuncio", "id": "120...", "nome": "A1-G2", "campanha": "...", "conjunto": "...", "criativo": "A1-G2",
     "gasto": 21.4,
     "vendas": {"meta": 2, "utmify": 3, "checkout": null, "leona": null},
     "receita": {"utmify": 29.7, "checkout": null},
     "funil": {"cliques": 120, "lp_views": 90, "checkouts": 12, "compras": 3},
     "x1": {"conversas": 40, "pagamentos_confirmados": 3, "etapas": {"apresentacao": 40, "preco": 31, "pix_enviado": 12}}}
  ]
}
null = dado ausente (não é zero). 0 = zero de verdade.
Prioridade da venda usada na decisão: checkout > utmify > leona > meta (a fonte usada aparece no relatório).
"""
import json
import sys
from pathlib import Path

PRIORIDADE = ["checkout", "utmify", "leona", "meta"]
REGRAS = {"min_vendas_para_decidir": 3, "gasto_sem_venda_pausa_em_x_cpa": 1.5, "escala_se_cpa_ate_x_cpa": 0.7,
          "pausa_se_cpa_acima_x_cpa": 1.3, "roas_minimo": 1.6}  # padrão de referencias/trafego.md


def fmt(v, moeda=""):
    if v is None:
        return "sem dado"
    if isinstance(v, float):
        return f"{moeda} {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".").strip()
    return str(v)


def vendas_de(item):
    vs = item.get("vendas") or {}
    for f in PRIORIDADE:
        if vs.get(f) is not None:
            return vs[f], f
    return None, None


def divergencia(item):
    vs = {k: v for k, v in (item.get("vendas") or {}).items() if v is not None}
    if len(set(vs.values())) > 1:
        return ", ".join(f"{k} {v}" for k, v in vs.items())
    return ""


def receita_de(item, vendas, fonte):
    rc = item.get("receita") or {}
    for f in ([fonte] if fonte else []) + PRIORIDADE:
        if rc.get(f) is not None:
            return float(rc[f])
    return None


def decidir(item, eco, reg):
    gasto = item.get("gasto")
    vendas, fonte = vendas_de(item)
    cpa_max = eco.get("cpa_maximo")
    if gasto is None:
        return "dado ausente", "sem gasto no período (conferir se o item rodou ou se o conector trouxe o dado)"
    if vendas is None:
        return "dado ausente", "nenhuma fonte trouxe vendas: não é zero venda, é falta de dado (ligar Utmify/checkout ou pixel)"
    if vendas == 0:
        if cpa_max and gasto >= reg["gasto_sem_venda_pausa_em_x_cpa"] * cpa_max:
            return "pausar", f"gastou {fmt(gasto)} sem venda, acima de {reg['gasto_sem_venda_pausa_em_x_cpa']}x o CPA máximo"
        return "inconclusivo", "sem venda, mas ainda não gastou o bastante pra julgar"
    cpa = gasto / vendas
    rec = receita_de(item, vendas, fonte)
    roas = (rec / gasto) if (rec is not None and gasto) else None
    if vendas < reg["min_vendas_para_decidir"]:
        return "inconclusivo", f"{vendas} venda(s) é pouco volume (mínimo {reg['min_vendas_para_decidir']}); CPA {fmt(cpa)} ainda oscila"
    if not cpa_max:
        if roas is not None:
            return ("escalar", f"ROAS {roas:.2f} a partir de {reg['roas_minimo']}") if roas >= reg["roas_minimo"] else \
                   ("pausar", f"ROAS {roas:.2f} abaixo de {reg['roas_minimo']}")
        return "inconclusivo", "a ficha não tem CPA máximo nem há receita pra ROAS: defina antes de decidir"
    if roas is not None and roas < reg["roas_minimo"] and cpa <= cpa_max:
        return "retestar", f"CPA {fmt(cpa)} dentro do máximo, mas ROAS {roas:.2f} abaixo de {reg['roas_minimo']}"
    if cpa <= reg["escala_se_cpa_ate_x_cpa"] * cpa_max:
        return "escalar", f"CPA {fmt(cpa)} bem abaixo do máximo ({fmt(cpa_max)}) com {vendas} vendas"
    if cpa <= cpa_max:
        return "manter", f"CPA {fmt(cpa)} dentro do máximo ({fmt(cpa_max)})"
    if cpa <= reg["pausa_se_cpa_acima_x_cpa"] * cpa_max:
        return "retestar", f"CPA {fmt(cpa)} um pouco acima do máximo: testar gancho ou criativo novo no mesmo ângulo"
    return "pausar", f"CPA {fmt(cpa)} acima de {reg['pausa_se_cpa_acima_x_cpa']}x o máximo"


def perda_funil(item):
    f = item.get("funil") or {}
    etapas = [("cliques", "clique"), ("lp_views", "página"), ("checkouts", "checkout"), ("compras", "compra")]
    vals = [(rot, f.get(k)) for k, rot in etapas]
    pares = []
    for (r1, v1), (r2, v2) in zip(vals, vals[1:]):
        if v1 is None or v2 is None:
            pares.append((f"{r1} → {r2}", None))
        else:
            pares.append((f"{r1} → {r2}", (v2 / v1) if v1 else 0.0))
    validos = [p for p in pares if p[1] is not None]
    pior = min(validos, key=lambda p: p[1]) if validos else None
    return pares, pior


def perda_x1(item):
    x = item.get("x1") or {}
    conv, pag = x.get("conversas"), x.get("pagamentos_confirmados")
    taxa = (pag / conv) if conv and pag is not None else None
    etapas = list((x.get("etapas") or {}).items())
    pior = None
    for (e1, v1), (e2, v2) in zip(etapas, etapas[1:]):
        if v1:
            q = 1 - v2 / v1
            if pior is None or q > pior[1]:
                pior = (f"{e1} → {e2}", q)
    return conv, pag, taxa, pior


def analisar(d):
    eco, reg = d.get("economia") or {}, {**REGRAS, **(d.get("regras") or {})}
    m = d.get("moeda", "")
    linhas = [f"# Resultados {d.get('oferta', '')}: {d['periodo']['inicio']} a {d['periodo']['fim']}", "",
              f"Moeda {m} · fuso {d.get('fuso', '')} · canal {d.get('canal', '')} · CPA máximo {fmt(eco.get('cpa_maximo'), m)}",
              "Cobertura: " + (", ".join(f"{k}: {v}" for k, v in (d.get("cobertura") or {}).items()) or "não informada"),
              "Critérios: referencias/trafego.md. Decisões abaixo são recomendações: quem pausa, escala ou mexe em orçamento é o Rafael, no Gerenciador de Anúncios.", "",
              "| Nível | Item | Gasto | Vendas (fonte) | CPA | Receita | Margem | Decisão | Por quê |", "|---|---|---|---|---|---|---|---|---|"]
    tot = {"gasto": 0.0, "vendas": 0, "receita": 0.0, "sem_receita": False, "sem_vendas": False}
    divergencias, saida = [], []
    for it in d.get("itens", []):
        vendas, fonte = vendas_de(it)
        gasto = it.get("gasto")
        cpa = (gasto / vendas) if (gasto is not None and vendas) else None
        rec = receita_de(it, vendas, fonte)
        margem = None
        if rec is not None and gasto is not None:
            margem = rec - gasto - (eco.get("custo_variavel_por_venda") or 0) * (vendas or 0)
        dec, pq = decidir(it, eco, reg)
        saida.append({"id": it.get("id"), "nome": it.get("nome"), "nivel": it.get("nivel"), "gasto": gasto, "vendas": vendas,
                      "fonte_vendas": fonte, "cpa": cpa, "receita": rec, "margem": margem, "decisao": dec, "motivo": pq})
        linhas.append(f"| {it.get('nivel', '')} | {it.get('nome') or it.get('id')} | {fmt(gasto, m)} | "
                      f"{fmt(vendas)}{f' ({fonte})' if fonte else ''} | {fmt(cpa, m) if cpa is not None else ('sem venda' if vendas == 0 else 'sem dado')} | "
                      f"{fmt(rec, m)} | {fmt(margem, m)} | **{dec}** | {pq} |")
        if gasto is not None:
            tot["gasto"] += gasto
        if vendas is None:
            tot["sem_vendas"] = True
        else:
            tot["vendas"] += vendas
        if rec is None:
            tot["sem_receita"] = True
        else:
            tot["receita"] += rec
        dv = divergencia(it)
        if dv:
            divergencias.append(f"- {it.get('nome') or it.get('id')}: {dv}")
    linhas += ["", "## Totais do período", "",
               f"- Gasto: {fmt(tot['gasto'], m)}",
               f"- Vendas: {tot['vendas']}" + (" (há itens sem dado de venda: total incompleto)" if tot["sem_vendas"] else ""),
               f"- Receita: {fmt(tot['receita'], m)}" + (" (há itens sem receita: total incompleto)" if tot["sem_receita"] else "")]
    if not tot["sem_receita"]:
        mg = tot["receita"] - tot["gasto"] - (eco.get("custo_variavel_por_venda") or 0) * tot["vendas"]
        linhas.append(f"- Margem calculável: {fmt(mg, m)}")
    else:
        linhas.append("- Margem: não dá pra calcular inteira com os dados disponíveis")
    linhas += ["", "## Divergência entre plataformas", ""] + (divergencias or ["- nenhuma (ou só uma fonte com dado)"])
    if d.get("canal") == "direct":
        linhas += ["", "## Onde o Direct perde (clique → página → checkout → compra)", ""]
        for it in d.get("itens", []):
            pares, pior = perda_funil(it)
            if not it.get("funil"):
                continue
            txt = " · ".join(f"{p}: {round(v * 100)}%" if v is not None else f"{p}: sem dado" for p, v in pares)
            linhas.append(f"- {it.get('nome') or it.get('id')}: {txt}" + (f" → maior perda em **{pior[0]}**" if pior else ""))
    if d.get("canal") == "x1":
        linhas += ["", "## X1: conversas que viraram pagamento", ""]
        for it in d.get("itens", []):
            if not it.get("x1"):
                continue
            conv, pag, taxa, pior = perda_x1(it)
            linhas.append(f"- {it.get('nome') or it.get('id')}: {fmt(conv)} conversas, {fmt(pag)} pagamentos confirmados"
                          + (f" ({round(taxa * 100)}%)" if taxa is not None else "")
                          + (f"; mais gente para em **{pior[0]}** ({round(pior[1] * 100)}% saem)" if pior else "; sem dados por etapa"))
    return "\n".join(linhas) + "\n", saida


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    arq = Path(sys.argv[1])
    md, _ = analisar(json.loads(arq.read_text(encoding="utf-8")))
    if "--salvar" in sys.argv:
        arq.with_suffix(".md").write_text(md, encoding="utf-8")
        print(arq.with_suffix(".md"))
    else:
        sys.stdout.write(md)


if __name__ == "__main__":
    main()
