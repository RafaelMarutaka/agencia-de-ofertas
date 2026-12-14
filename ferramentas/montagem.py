#!/usr/bin/env python3
"""Pacote de montagem manual: tudo que o operador precisa pra criar a campanha no Gerenciador de Anúncios da Meta.

Este pacote serve à montagem manual e à skill /subir-campanha (rascunho na Meta; ativa só a pedido do operador). Ela prepara criativos, textos, botão,
destino e UTMs; este script junta tudo, confere o que dá pra conferir e escreve um resumo por anúncio.

Uso (na raiz do repositório):
  python ferramentas/montagem.py <id-da-oferta>               # gera/atualiza 11-campanha/montagem-manual.md
  python ferramentas/montagem.py <id-da-oferta> --registrar   # idem e marca a parte "montagem" (concluída ou bloqueada)

Lê ofertas/<id>/11-campanha/anuncios.json (escrito pelo gestor-de-trafego a partir do plano de mídia,
de 10-anuncios/copy-anuncios.md e de 10-anuncios/criativos/criativos.md). Formato:

{
  "conta": "CA 2 (ou 'a definir pelo operador')",
  "campanha": {"nome": "[ATLAS] [MX] [TSL] - TESTE - 2026-12-03", "objetivo": "Vendas", "estrutura": "1-1-1 CBO",
               "orcamento_diario": "MX$100 por campanha", "observacoes": "..."},
  "pixel": "id ou 'o da oferta'",
  "utm": "utm_source=FB&utm_campaign=...",          (opcional; padrão Utmify abaixo)
  "anuncios": [
    {"id": "A1-G1", "conjunto": "ABERTO - dor nas costas", "arquivo": "10-anuncios/criativos/A1-G1.mp4",
     "formato": "vídeo 9:16", "texto_principal": "...", "titulo": "...", "descricao": "...",
     "botao": "Saiba mais", "destino": "https://pagina.com/"}
  ]
}
Sai com código 1 se faltar alguma coisa pra subir (arquivo, copy, destino ou botão).
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
import oferta  # noqa: E402

UTM_PADRAO = ("utm_source=FB&utm_campaign={{campaign.name}}|{{campaign.id}}&utm_medium={{adset.name}}|{{adset.id}}"
              "&utm_content={{ad.name}}|{{ad.id}}&utm_term={{placement}}")
BOTOES = ["Saiba mais", "Más información", "Learn more", "Comprar agora", "Comprar", "Compra ahora", "Shop now"]
BOTAO_PADRAO = "Saiba mais"


def _bloco(txt):
    return "```\n" + (txt or "").strip() + "\n```"


from urllib.parse import urlsplit, urlunsplit

def url_valida(url):
    try:
        u = urlsplit(url)
        return u.scheme in ("http", "https") and bool(u.hostname) and not u.username and not re.search(r"\s",url)
    except ValueError:
        return False

import re

def montar(oid):
    o = oferta.carregar(oid)
    base = oferta.pasta(oid)
    arq = base / "11-campanha" / "anuncios.json"
    if not arq.exists():
        raise SystemExit(f"Falta ofertas/{oid}/11-campanha/anuncios.json (o gestor-de-trafego escreve a partir do plano, da copy e dos criativos).")
    d = json.loads(arq.read_text(encoding="utf-8"))
    anuncios, erros = [], []
    x1 = o.get("canal") == "whatsapp"
    for i, ad in enumerate(d.get("anuncios") or [],1):
        if not isinstance(ad,dict) or not isinstance(ad.get("id"),str) or not ad["id"].strip():
            erros.append(f"linha {i}: identificador ausente ou inválido")
            continue
        ad["id"] = ad["id"].strip()
        anuncios.append(ad)
    utm = d.get("utm") or UTM_PADRAO
    faltas, avisos, vistos = erros, [], set()

    if not anuncios:
        faltas.append("nenhum anúncio em anuncios.json")
    if not (o.get("entrega") or {}).get("entrega_verificada"):
        avisos.append("**Não ative a campanha ainda:** a entrega não foi verificada (produto final, link de entrega e acesso "
                      "do comprador). Dá pra montar e deixar desligada; vender só depois da verificação.")
    if not d.get("conta") or "definir" in str(d.get("conta")).lower():
        avisos.append("conta de anúncio a definir: escolha no Gerenciador (todas rodam qualquer país)")

    linhas_resumo, blocos = [], []
    for n, a in enumerate(anuncios, 1):
        aid = a["id"]
        if aid in vistos:
            faltas.append(f"{aid}: id repetido (cada anúncio precisa de um nome único pra UTM e leitura)")
        vistos.add(aid)

        arquivo = a.get("arquivo") or ""
        caminho = base / arquivo if arquivo else None
        if not arquivo:
            faltas.append(f"{aid}: sem arquivo de criativo")
            ok_arq = "FALTA"
        elif not caminho.is_file() or not caminho.resolve().is_relative_to(base.resolve()) or not caminho.stat().st_size:
            faltas.append(f"{aid}: arquivo não encontrado ({arquivo})")
            ok_arq = "FALTA"
        elif caminho.suffix.lower() not in {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg"}:
            faltas.append(f"{aid}: entregue vídeo com ação na abertura e no corpo. Revise o formato de {arquivo}")
            ok_arq = "VÍDEO PENDENTE"
        else:
            import video_hd
            try:
                video_hd.exigir_hd(video_hd.analisar(caminho), arquivo)
                ok_arq = "ok"
            except (OSError, ValueError) as erro:
                faltas.append(f"{aid}: {erro}")
                ok_arq = "VÍDEO PENDENTE"
        for campo, rot in (("texto_principal", "texto principal"), ("titulo", "título")):
            if not (a.get(campo) or "").strip():
                faltas.append(f"{aid}: sem {rot}")
        if not (a.get("descricao") or "").strip():
            avisos.append(f"{aid}: sem descrição (opcional)")
        for campo in ("texto_principal", "titulo", "descricao"):
            if "—" in (a.get(campo) or ""):
                faltas.append(f"{aid}: travessão no {campo} (regra de humanização: tirar)")

        botao = a.get("botao") or ""
        if not botao:
            faltas.append(f"{aid}: sem botão (padrão: {BOTAO_PADRAO})")
        elif x1 and "whatsapp" not in botao.lower() and botao not in ("Enviar mensagem","Send message","Enviar mensaje"):
            faltas.append(f"{aid}: use CTA de conversa para WhatsApp")
        elif not x1 and botao not in BOTOES:
            avisos.append(f"{aid}: botão \"{botao}\" fora do padrão ({' / '.join(BOTOES)}); confira a decisão da oferta")

        destino = (a.get("destino") or "").strip()
        if x1:
            destino_txt, url_final = "WhatsApp · " + destino, ""
            if destino != "whatsapp" or not (a.get("mensagem_inicial") or "").strip() or not d.get("whatsapp_id"):
                faltas.append(f"{aid}: conferir destino whatsapp, whatsapp_id e mensagem_inicial")
            destino_txt += " · " + str(a.get("mensagem_inicial") or "")
        elif not url_valida(destino):
            faltas.append(f"{aid}: sem link de destino (página publicada)")
            destino_txt, url_final = "FALTA o link da página", ""
        else:
            destino_txt = destino
            u = urlsplit(destino)
            url_final = urlunsplit(u._replace(query="&".join(filter(None,[u.query,utm.lstrip("?&")]))))

        linhas_resumo.append(f"| {n} | `{aid}` | {a.get('conjunto', '')} | `{arquivo or '-'}` ({ok_arq}) | {aid} | {botao or 'FALTA'} | "
                             f"{destino or 'FALTA'} |")
        b = [f"### Anúncio {n} · `{aid}`", "",
             f"- **Conjunto:** {a.get('conjunto') or 'o único da campanha'}",
             f"- **Nome do anúncio (use exatamente):** `{aid}`",
             f"- **Arquivo:** `ofertas/{oid}/{arquivo}`" + ("" if ok_arq == "ok" else " **(FALTA)**") +
             (f" · {a['formato']}" if a.get("formato") else ""),
             f"- **Copy:** variação `{aid}` de `10-anuncios/copy-anuncios.md`",
             f"- **Botão (chamada pra ação):** {botao or '**FALTA**'}",
             f"- **Clique leva pra:** {destino_txt}"]
        if url_final:
            b += [f"- **Site (URL do anúncio):** {destino}", "- **Parâmetros de URL** (campo \"Parâmetros de URL\" do anúncio):", _bloco(utm),
                  f"- URL final de conferência: {url_final}"]
        b += ["", "**Texto principal**", _bloco(a.get("texto_principal")), "",
              "**Título**", _bloco(a.get("titulo")), "",
              "**Descrição**", _bloco(a.get("descricao") or "(deixe em branco)"), ""]
        blocos += b

    camp = d.get("campanha") or {}
    conjuntos = []
    for a in anuncios:
        c = a.get("conjunto") or "único"
        if c not in conjuntos:
            conjuntos.append(c)

    nome = o.get("nome") or oid
    linhas = [f"# Pacote de montagem manual · {nome}", "",
              f"> Gerado por `ferramentas/montagem.py` a partir de `11-campanha/anuncios.json`. A agência **não criou nada na Meta**: "
              "você cria a campanha no Gerenciador de Anúncios com o que está aqui. Regerar depois de mudar criativo, copy ou link: "
              f"`python ferramentas/montagem.py {oid}`.", "",
              "## Antes de subir", ""]
    linhas += [f"- [ ] **Falta:** {f}" for f in faltas] or ["- Nada faltando pra montar."]
    linhas += [f"- Aviso: {x}" for x in avisos]
    linhas += ["", "## Campanha", "", "| | |", "|---|---|",
               f"| Conta | {d.get('conta') or 'a definir pelo operador'} |",
               f"| Nome | `{camp.get('nome', '')}` |",
               f"| Objetivo | {camp.get('objetivo', '')} |",
               f"| Estrutura | {camp.get('estrutura', '')} |",
               f"| Orçamento | {camp.get('orcamento_diario', '')} |",
               f"| WhatsApp | {d.get('whatsapp_id') or 'pendente'} |" if x1 else f"| Pixel | {d.get('pixel') or 'o da oferta (OFERTA.md > Recursos)'} |"]
    if camp.get("observacoes"):
        linhas.append(f"| Observações | {camp['observacoes']} |")
    linhas += ["", f"Conjuntos ({len(conjuntos)}): " + " · ".join(f"`{c}`" for c in conjuntos), "",
               "Plano e critérios de corte: `11-campanha/plano-de-midia.md` (leitura no 3º dia, sem mexer antes).", "",
               "## Resumo por anúncio", "",
               "| # | Nome do anúncio | Conjunto | Arquivo | Copy | Botão | Destino |", "|---|---|---|---|---|---|---|"]
    linhas += linhas_resumo
    linhas += ["", "## Anúncio por anúncio", ""] + blocos
    linhas += ["## Depois de criar", "",
               "Mande o ID da campanha: *\"Já subi a campanha, esse é o ID 120... Analisa os últimos três dias.\"* "
               f"O gestor de tráfego vincula (`python ferramentas/oferta.py campanha {oid} --id <ID>`) e começa pela leitura.", ""]
    saida = base / "11-campanha" / "montagem-manual.md"
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return saida, anuncios, faltas, avisos


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    ids = [x for x in argv if not x.startswith("--")]
    if not ids:
        print(__doc__)
        sys.exit(1)
    oid = ids[0]
    oferta.exigir_dependencias(oferta.carregar(oid), "montagem")
    saida, anuncios, faltas, avisos = montar(oid)
    print(f"{saida}: {len(anuncios)} anúncio(s), {len(faltas)} falta(s), {len(avisos)} aviso(s)")
    for f in faltas:
        print("  falta: " + f)
    if "--registrar" in argv:
        if faltas:
            oferta.main(["fase", oid, "montagem", "bloqueada", "--agente", "gestor-de-trafego",
                         "--bloqueio", ("faltam: " + "; ".join(faltas))[:300]])
        else:
            oferta.main(["fase", oid, "montagem", "concluida", "--agente", "gestor-de-trafego",
                         "--nota", f"{len(anuncios)} anúncios prontos pra você montar (11-campanha/montagem-manual.md)"])
    if faltas:
        sys.exit(1)


if __name__ == "__main__":
    main()
