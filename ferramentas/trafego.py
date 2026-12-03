#!/usr/bin/env python3
"""Leitura de desempenho do gestor de tráfego: junta Meta Ads, Utmify, Leona e checkout num período só
e diz, item por item, o que manter, pausar, retestar ou escalar (com justificativa).

Uso:
  python ferramentas/trafego.py ofertas/<id>/13-resultados/<inicio>_<fim>.json            # imprime o relatório
  python ferramentas/trafego.py ofertas/<id>/13-resultados/<inicio>_<fim>.json --salvar   # grava o .md ao lado
  python ferramentas/trafego.py ofertas/<id>/13-resultados/<inicio>_<fim>.json --salvar --registrar  # e entra no histórico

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

Campos opcionais pra aprender com o percurso (todos com null = sem dado). Definições: referencias/aprendizado.md.
  topo: "destino": "x1" | "tsl" | "vsl", "mercado": "MX", "janela_confirmacao_h": 72,
        "vendas_sem_anuncio": {"compradores": 2, "receita": 200.0, "origem": "checkout sem utm"}   # entra só no total da oferta
  item: "entradas": {"conversas": 80, "fonte": "leona"} (X1) | {"visitas": 300, "tipo": "sessao"|"visitante_unico", "fonte": "utmify"} (Direct)
        "compradores_unicos": 6,
        "financeiro": {"receita_recebida": 72.0, "ja_liquida": false, "taxas": 4.1, "reembolsos": 0.0,
                       "outros_custos_variaveis": null, "bumps_upsells_incluidos": 12.0,
                       "pendente": {"qtd": 3, "valor": 30.0}},
        "percursos": {"anuncio→página→checkout": 4, "anuncio→whatsapp→link de checkout": 1},
        Direct: "funil": {"cliques": 400, "visitas": 300, "secao_vista": {"secao": "amostra", "n": 60, "posicao": "fim da página"},
                          "clique_cta": 40, "checkout_carregado": 30, "pagamento_iniciado": 12, "compra_aprovada": 6},
                "cliques_cta": {"premium": 30, "basico": 10},
                "checkout_planos": [{"botao": "premium", "abriu": "basico", "conferido": "2026-12-05 celular"}],
        VSL:    "vsl": {"versao": "vsl-v2", "carregamentos": 280, "plays": 140, "alcance": {"30": 90, "74": 35, "300": 12},
                        "marcos": {"primeira_demonstracao": 74, "oferta": 300, "preco": 320, "cta": 330},
                        "compras_com_play": 5, "compras_sem_play": 1},
        X1:     "x1": {"fluxo": "paga_antes"|"envia_antes"|"previa", "conversas": 80, "etapas": {...},
                       "instrucao_pagamento": 30, "material_recebido": null, "pagamentos_confirmados": 6,
                       "pendentes": {"qtd": 4, "metodo": "oxxo", "valor": 400.0},
                       "contribuicao_variavel": {"recebido_total": 690.0, "pagantes": 6}}
  --registrar grava a leitura no histórico de aprendizado da oferta (ferramentas/aprendizado.py).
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
        n = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        return f"{moeda} {n}".strip()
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
    f = dict(item.get("funil") or {})
    for antigo, novo in (("lp_views", "visitas"), ("checkouts", "checkout_carregado"), ("compras", "compra_aprovada")):
        if f.get(antigo) is None and f.get(novo) is not None:
            f[antigo] = f[novo]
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


# ---------------------------------------------------------------- indicadores por unidade de entrada
def pct(a, b):
    return f"{round(100 * a / b)}%" if (a is not None and b) else "sem base"


def destino_de(d):
    c = d.get("canal", "")
    return d.get("destino") or ("x1" if c == "x1" else "")


def entradas_de(item, canal):
    """Unidade de entrada do item e a definição dela (conversa no X1, visita no Direct)."""
    e = item.get("entradas") or {}
    if canal == "x1":
        n = e.get("conversas")
        if n is None:
            n = (item.get("x1") or {}).get("conversas")
        fonte = e.get("fonte") or (item.get("x1") or {}).get("fonte_conversas")
        return n, f"conversas ({'contatos identificados na Leona' if fonte == 'leona' else 'conversas iniciadas da Meta' if fonte == 'meta' else 'fonte não informada'})"
    f = item.get("funil") or {}
    n, defin = e.get("visitas"), None
    if n is not None:
        tipo = {"sessao": "sessões", "visitante_unico": "visitantes únicos"}.get(e.get("tipo"), "sessão ou visitante não informado")
        defin = f"visitas ({tipo}, {e.get('fonte') or 'fonte não informada'})"
    elif f.get("visitas") is not None:
        n, defin = f["visitas"], "visitas (sessão ou visitante não informado)"
    elif f.get("lp_views") is not None:
        n, defin = f["lp_views"], "visualizações da página de destino (Meta)"
    return n, defin or "visitas (sem dado de página carregada)"


def compradores_de(item):
    if item.get("compradores_unicos") is not None:
        return item["compradores_unicos"], ""
    v, fonte = vendas_de(item)
    if v is None:
        return None, ""
    return v, f"vendas da fonte {fonte} usadas como compradores (bump ou upsell vendido à parte pode contar a mesma pessoa duas vezes)"


def margem_de(item, eco, compradores, gasto, fonte_vendas):
    """Margem de contribuição do grupo: receita recebida − taxas − reembolsos − mídia − custos variáveis conhecidos."""
    f = item.get("financeiro") or {}
    avisos, ausentes = [], []
    rec = f.get("receita_recebida")
    if rec is None:
        rec = receita_de(item, compradores, fonte_vendas)
        if rec is not None:
            avisos.append("receita da plataforma de venda, sem confirmação de que foi recebida")
    if rec is None or gasto is None:
        return None, ausentes + (["receita recebida"] if rec is None else []) + (["gasto"] if gasto is None else []), avisos
    taxas = 0.0 if f.get("ja_liquida") else f.get("taxas")
    if f.get("ja_liquida"):
        avisos.append("receita já veio líquida de taxas (não descontei de novo)")
    if taxas is None:
        ausentes.append("taxas da plataforma de pagamento")
    reemb = f.get("reembolsos")
    if reemb is None:
        ausentes.append("reembolsos")
    outros = f.get("outros_custos_variaveis")
    cv = eco.get("custo_variavel_por_venda")
    if outros is None and cv is None:
        ausentes.append("custos variáveis (entrega, ferramenta por venda)")
    m = float(rec) - (taxas or 0) - (reemb or 0) - gasto - (outros or 0) - (cv or 0) * (compradores or 0)
    if f.get("bumps_upsells_incluidos"):
        avisos.append(f"inclui {fmt(float(f['bumps_upsells_incluidos']))} de bumps e upsells (mesmos compradores, sem contar duas vezes)")
    return m, ausentes, avisos


def indicadores(item, d, eco):
    canal = d.get("canal", "")
    gasto = item.get("gasto")
    n, defin = entradas_de(item, canal)
    comp, aviso_comp = compradores_de(item)
    _v, fonte = vendas_de(item)
    m, ausentes, avisos = margem_de(item, eco, comp, gasto, fonte)
    if aviso_comp:
        avisos.append(aviso_comp)
    rec = (item.get("financeiro") or {}).get("receita_recebida")
    if rec is None:
        rec = receita_de(item, comp, fonte)
    pend = (item.get("financeiro") or {}).get("pendente") or (item.get("x1") or {}).get("pendentes") or {}
    ind = {"entradas": n, "definicao_entrada": defin, "compradores": comp, "gasto": gasto, "receita": rec, "margem": m,
           "custo_entrada": (gasto / n) if (gasto is not None and n) else None,
           "conversao": (comp / n) if (comp is not None and n) else None,
           "custo_comprador": (gasto / comp) if (gasto is not None and comp) else None,
           "receita_100": (rec / n * 100) if (rec is not None and n) else None,
           "margem_100": (m / n * 100) if (m is not None and n) else None,
           "margem_por_comprador": (m / comp) if (m is not None and comp) else None,
           "pendentes": pend.get("qtd"), "valor_pendente": pend.get("valor"),
           "custos_ausentes": ausentes, "avisos": avisos}
    if n == 0:
        ind["avisos"].append("denominador zero: nenhuma entrada no período")
    elif n is None:
        ind["avisos"].append("sem a unidade de entrada: custo de entrada, conversão e valores por 100 não calculáveis")
    return ind


def classificar(item, ind, dec, d):
    """Que tipo de leitura é esta: separa desempenho de verba baixa, pagamento pendente, erro e medição."""
    for c in item.get("checkout_planos") or []:
        if c.get("abriu") and c.get("botao") and c["abriu"] != c["botao"]:
            return "erro-operacional", f"botão {c['botao']} abre o checkout do {c['abriu']}"
    if ind["compradores"] is None:
        return "medicao", "sem dado de compra: falta vínculo com o pagamento"
    if ind["pendentes"] and (ind["compradores"] or 0) < 3:
        return "pagamento-pendente", f"{ind['pendentes']} pagamento(s) ainda pendente(s) na janela de confirmação"
    if dec == "inconclusivo":
        return "pouca-verba", "volume ou gasto insuficiente pra julgar"
    if dec == "dado ausente":
        return "medicao", "dado ausente"
    return "desempenho", f"decisão {dec} com volume"


def bloco_direct(item, d):
    """Etapas observáveis do Direct, com o denominador de cada uma."""
    f = item.get("funil") or {}
    nome = item.get("nome") or item.get("id")
    out = [f"### {nome}"]
    vis = f.get("visitas", f.get("lp_views"))
    if vis is None and f.get("cliques") is not None:
        out.append(f"- Só temos {f['cliques']} cliques no anúncio: **ainda não sabemos quantas pessoas carregaram a página**. "
                   "Ligar a contagem de visitas (Utmify, pixel PageView) antes de culpar a página.")
    etapas = [("cliques", "clique no anúncio"), ("visitas", "visita à página"), ("clique_cta", "clique no CTA"),
              ("checkout_carregado", "checkout carregado"), ("pagamento_iniciado", "pagamento iniciado"),
              ("compra_aprovada", "compra aprovada")]
    vals = [(rot, (f.get(k) if k != "visitas" else vis)) for k, rot in etapas]
    anterior = None
    for rot, v in vals:
        if v is None:
            out.append(f"- {rot}: sem dado")
            continue
        out.append(f"- {rot}: {v}" + (f" ({pct(v, anterior[1])} de {anterior[0]})" if anterior else ""))
        anterior = (rot, v)
    sv = f.get("secao_vista")
    if sv and sv.get("n") is not None:
        out.append(f"- seção \"{sv.get('secao')}\" ({sv.get('posicao') or 'posição não informada'}) vista por {sv['n']} "
                   f"({pct(sv['n'], vis)} das visitas)" + (
                       ". **Hipótese de visibilidade** (não é objeção do público): pouca gente chega até ela."
                       if vis and sv["n"] / vis < 0.4 else ""))
    elif sv is not None:
        out.append(f"- seção \"{sv.get('secao')}\": exposição não medida")
    cta = item.get("cliques_cta") or {}
    if cta:
        out.append("- cliques por botão: " + ", ".join(f"{k} {v}" for k, v in cta.items()))
    for c in item.get("checkout_planos") or []:
        if c.get("abriu") and c.get("botao") and c["abriu"] != c["botao"]:
            out.append(f"- **ERRO VERIFICÁVEL:** o botão do {c['botao']} abre o checkout do {c['abriu']}"
                       + (f" (conferido {c['conferido']})" if c.get("conferido") else "") +
                       ". Corrigir o destino e conferir no celular; dispensa teste de copy.")
    if item.get("vsl"):
        out += bloco_vsl(item["vsl"], vis)
    return out


def mmss(seg):
    seg = int(seg)
    return f"{seg // 60}:{seg % 60:02d}"


def alcance_no(alc, seg):
    """Quantos chegaram ao segundo pedido; usa o ponto medido mais próximo antes dele."""
    pontos = sorted((int(k), v) for k, v in (alc or {}).items() if v is not None)
    antes = [p for p in pontos if p[0] <= seg]
    if not antes:
        return None, None
    return antes[-1][1], antes[-1][0]


def bloco_vsl(v, visitas):
    out = [f"- VSL {v.get('versao') or '(versão não informada)'}: carregou {fmt(v.get('carregamentos'))}, "
           f"play {fmt(v.get('plays'))} ({pct(v.get('plays'), visitas)} das visitas"
           + (f", {pct(v.get('plays'), v.get('carregamentos'))} de quem carregou o player" if v.get('carregamentos') else "") + ")"]
    alc = v.get("alcance") or {}
    plays = v.get("plays")
    for marco, seg in (v.get("marcos") or {}).items():
        n, ponto = alcance_no(alc, seg)
        if n is None:
            out.append(f"  - {marco.replace('_', ' ')} em {mmss(seg)}: o player não mediu esse trecho")
            continue
        aprox = "" if ponto == seg else f" (ponto medido mais próximo antes: {mmss(ponto)})"
        out.append(f"  - {marco.replace('_', ' ')} em {mmss(seg)}: {n} chegaram{aprox} = {pct(n, plays)} de quem deu play, "
                   f"{pct(n, visitas)} das visitas")
    pontos = sorted((int(k), x) for k, x in alc.items() if x is not None)
    if plays and pontos:
        seq = [(0, plays)] + pontos
        pior = max(zip(seq, seq[1:]), key=lambda p: (p[0][1] - p[1][1]) / p[0][1] if p[0][1] else 0)
        (s1, n1), (s2, n2) = pior
        if n1:
            out.append(f"  - maior queda medida: {mmss(s1)} a {mmss(s2)} ({round(100 * (n1 - n2) / n1)}% de quem assistia sai). "
                       "Trecho a investigar: confira o que aparece e o que é dito ali antes de recomendar edição.")
    if v.get("compras_sem_play") is not None or v.get("compras_com_play") is not None:
        out.append(f"  - compras de quem deu play: {fmt(v.get('compras_com_play'))}; de quem não deu play: {fmt(v.get('compras_sem_play'))}")
    return out


def bloco_x1(item, d):
    x = item.get("x1") or {}
    nome = item.get("nome") or item.get("id")
    out = [f"### {nome}" + (f" (flow {x['fluxo'].replace('_', ' ')})" if x.get("fluxo") else "")]
    conv = x.get("conversas")
    for chave, rot in (("instrucao_pagamento", "receberam a instrução de pagamento"),
                       ("material_recebido", "receberam o material (envia antes / prévia)"),
                       ("pagamentos_confirmados", "pagamento confirmado (financeiro)")):
        if chave in x:
            out.append(f"- {rot}: {fmt(x.get(chave))}" + (f" ({pct(x.get(chave), conv)} das conversas)" if x.get(chave) is not None else ""))
    p = x.get("pendentes") or {}
    if p.get("qtd"):
        jan = d.get("janela_confirmacao_h")
        out.append(f"- pendentes: {p['qtd']} ({p.get('metodo') or 'método não informado'})"
                   + (f", valor {fmt(float(p['valor']))}" if p.get("valor") is not None else "")
                   + (f"; dentro da janela de {jan} h ainda não contam como perda" if jan else "; janela de confirmação não informada"))
    cv = x.get("contribuicao_variavel") or {}
    if cv.get("recebido_total") is not None:
        out.append(f"- contribuição variável: recebido {fmt(float(cv['recebido_total']))} de {fmt(cv.get('pagantes'))} pagantes"
                   + (f" (média {fmt(cv['recebido_total'] / cv['pagantes'])})" if cv.get("pagantes") else ""))
    return out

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
        ind = indicadores(it, d, eco)
        lt, lpq = classificar(it, ind, dec, d)
        saida.append({"id": it.get("id"), "nome": it.get("nome"), "nivel": it.get("nivel"), "gasto": gasto, "vendas": vendas,
                      "fonte_vendas": fonte, "cpa": cpa, "receita": rec, "margem": margem, "decisao": dec, "motivo": pq,
                      "indicadores": ind, "leitura": lt, "leitura_motivo": lpq})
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
    linhas += secao_indicadores(d, saida, eco)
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
        detalhes = [l for it in d.get("itens", []) if it.get("x1") for l in bloco_x1(it, d)]
        if detalhes:
            linhas += ["", "## X1: instrução de pagamento, material e confirmação (separados)", ""] + detalhes
    if d.get("canal") == "direct":
        detalhes = [l for it in d.get("itens", []) if (it.get("funil") or it.get("vsl") or it.get("checkout_planos"))
                    for l in bloco_direct(it, d) + [""]]
        if detalhes:
            linhas += ["", f"## Direct ({destino_de(d) or 'TSL ou VSL'}): etapas observáveis com denominador", ""] + detalhes
    perc = {}
    for it in d.get("itens", []):
        for k, v in (it.get("percursos") or {}).items():
            perc[k] = perc.get(k, 0) + v
    if perc:
        linhas += ["", "## Percurso observado (cada compra contada uma vez)", ""] + [f"- {k}: {v}" for k, v in perc.items()]
    linhas += ["", "## Tipo de leitura por item", "",
               "Desempenho só é desempenho com volume. Verba baixa, pagamento pendente, erro operacional e falha de medição "
               "pedem decisões diferentes.", ""]
    linhas += [f"- {x['nome'] or x['id']}: **{x['leitura']}** ({x['leitura_motivo']})" for x in saida]
    return "\n".join(linhas) + "\n", saida


def secao_indicadores(d, saida, eco):
    m = d.get("moeda", "")
    canal = d.get("canal", "")
    unidade = "conversas" if canal == "x1" else "visitas"
    out = ["", f"## Indicadores por unidade de entrada ({unidade})", "",
           f"Mercado {d.get('mercado') or 'não informado'} · moeda {m} · janela de confirmação "
           f"{(str(d['janela_confirmacao_h']) + ' h') if d.get('janela_confirmacao_h') else 'não informada'}. "
           "Fórmulas e definições: referencias/aprendizado.md.", "",
           f"| Item | Entrada considerada | Custo por entrada | Conversão em comprador | Custo por comprador | "
           f"Receita por 100 {unidade} | Margem por 100 {unidade} | Margem após mídia por comprador | Falta |",
           "|---|---|---|---|---|---|---|---|---|"]
    tot = {"gasto": 0.0, "entradas": 0, "compradores": 0, "receita": 0.0, "margem": 0.0, "ok_m": True, "ok_e": True, "defs": set()}
    for x in saida:
        i = x["indicadores"]
        falta = "; ".join(i["custos_ausentes"] + i["avisos"]) or "nada"
        ent = f"{i['entradas']} {i['definicao_entrada']}" if i["entradas"] is not None else f"sem dado: {i['definicao_entrada']}"
        out.append(f"| {x['nome'] or x['id']} | {ent} | {fmt(i['custo_entrada'], m)} | "
                   f"{(str(round(100 * i['conversao'], 1)).replace('.', ',') + '%') if i['conversao'] is not None else 'sem dado'} | "
                   f"{fmt(i['custo_comprador'], m)} | {fmt(i['receita_100'], m)} | {fmt(i['margem_100'], m)} | "
                   f"{fmt(i['margem_por_comprador'], m)} | {falta.replace('|', '/')} |")
        tot["gasto"] += i["gasto"] or 0
        tot["defs"].add(i["definicao_entrada"])
        if i["entradas"] is None:
            tot["ok_e"] = False
        else:
            tot["entradas"] += i["entradas"]
        tot["compradores"] += i["compradores"] or 0
        tot["receita"] += i["receita"] or 0
        if i["margem"] is None:
            tot["ok_m"] = False
        else:
            tot["margem"] += i["margem"]
    sem = d.get("vendas_sem_anuncio") or {}
    comp_sem = sem.get("compradores") or 0
    todos = tot["compradores"] + comp_sem
    out += ["", f"- Compradores atribuídos a anúncio: {tot['compradores']}"
            + (f"; sem anúncio identificado: {comp_sem} ({sem.get('origem') or 'origem não informada'}), "
               f"somados só no total da oferta, sem distribuir entre criativos" if comp_sem else ""),
            f"- Cobertura de atribuição: {pct(tot['compradores'], todos)} dos compradores da oferta têm anúncio identificado"]
    if todos:
        out.append(f"- Custo por comprador da oferta (gasto ÷ todos os compradores): {fmt(tot['gasto'] / todos, m)}; "
                   f"só atribuídos: {fmt(tot['gasto'] / tot['compradores'], m) if tot['compradores'] else 'sem base'}")
    if tot["ok_e"] and len(tot["defs"]) == 1 and tot["entradas"]:
        out.append(f"- Total: {tot['entradas']} {next(iter(tot['defs']))}, conversão {str(round(100 * tot['compradores'] / tot['entradas'], 1)).replace('.', ',')}% "
                   f"(só atribuídos)")
    elif len(tot["defs"]) > 1:
        out.append("- Itens com definições de entrada diferentes: não somei as entradas (não são a mesma unidade)")
    if tot["ok_m"] and tot["compradores"]:
        out.append(f"- Margem após mídia por comprador atribuído: {fmt(tot['margem'] / tot['compradores'], m)} "
                   f"(compara X1 com Direct; por 100 {unidade} só diagnostica este canal)")
    pend = sum((x["indicadores"].get("pendentes") or 0) for x in saida)
    if pend:
        out.append(f"- Pagamentos pendentes no período: {pend} (não contam como venda nem como perda até a janela fechar)")
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    arq = Path(sys.argv[1])
    dados = json.loads(arq.read_text(encoding="utf-8"))
    md, saida = analisar(dados)
    if "--salvar" in sys.argv or "--registrar" in sys.argv:
        arq.with_suffix(".md").write_text(md, encoding="utf-8")
        print(arq.with_suffix(".md"))
    else:
        sys.stdout.write(md)
    if "--registrar" in sys.argv:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import aprendizado
        rid = aprendizado.registrar_leitura(arq, dados, saida)
        print(f"leitura registrada no histórico da oferta: {rid} (acrescente a decisão com "
              f"python ferramentas/aprendizado.py decidir <oferta> {rid} --decisao \"...\" --motivo \"...\")")


if __name__ == "__main__":
    main()
