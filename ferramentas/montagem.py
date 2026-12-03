#!/usr/bin/env python3
"""Pacote de montagem manual: tudo que o Rafael precisa pra criar a campanha no Gerenciador de Anúncios da Meta.

A agência NÃO cria campanha, conjunto, anúncio nem rascunho na Meta. Ela prepara criativos, textos, botão,
destino e UTMs; este script junta tudo, confere o que dá pra conferir e escreve um resumo por anúncio.

Uso (na raiz do repositório):
  python ferramentas/montagem.py <id-da-oferta>               # gera/atualiza 11-campanha/montagem-manual.md
  python ferramentas/montagem.py <id-da-oferta> --registrar   # idem e marca a parte "montagem" (concluída ou bloqueada)

Lê ofertas/<id>/11-campanha/anuncios.json (escrito pelo gestor-de-trafego a partir do plano de mídia,
de 10-anuncios/copy-anuncios.md e de 10-anuncios/criativos/criativos.md). Formato:

{
  "conta": "CA 2 (ou 'a definir pelo Rafael')",
  "canal": "direct | x1",
  "campanha": {"nome": "[ATLAS] [MX] [DIRECT] - TESTE - 2026-12-03", "objetivo": "Vendas", "estrutura": "1-1-1 CBO",
               "orcamento_diario": "MX$100 por campanha", "observacoes": "..."},
  "pixel": "id ou 'o da oferta'",
  "utm": "utm_source=FB&utm_campaign=...",          (opcional; padrão Utmify abaixo)
  "whatsapp": "número da página, só X1",             (opcional)
  "anuncios": [
    {"id": "A1-G1", "conjunto": "ABERTO - dor nas costas", "arquivo": "10-anuncios/criativos/A1-G1.mp4",
     "formato": "vídeo 9:16", "texto_principal": "...", "titulo": "...", "descricao": "...",
     "botao": "Saiba mais", "destino": "https://pagina.com/  (Direct)  |  whatsapp  (X1)", "canal": "direct"}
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
BOTOES = {"x1": ["Enviar mensagem", "Enviar mensaje"],
          "direct": ["Saiba mais", "Más información", "Comprar agora", "Comprar", "Compra ahora"]}
BOTAO_PADRAO = {"x1": "Enviar mensagem", "direct": "Saiba mais"}


def _bloco(txt):
    return "```\n" + (txt or "").strip() + "\n```"


def montar(oid):
    o = oferta.carregar(oid)
    base = oferta.pasta(oid)
    arq = base / "11-campanha" / "anuncios.json"
    if not arq.exists():
        raise SystemExit(f"Falta ofertas/{oid}/11-campanha/anuncios.json (o gestor-de-trafego escreve a partir do plano, da copy e dos criativos).")
    d = json.loads(arq.read_text(encoding="utf-8"))
    anuncios = [a for a in d.get("anuncios", []) if a.get("id")]
    canal_oferta = (d.get("canal") or o.get("canal") or "").lower()
    utm = d.get("utm") or UTM_PADRAO
    faltas, avisos, vistos = [], [], set()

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
        canal = (a.get("canal") or canal_oferta or "direct").lower()
        canal = "x1" if canal == "x1" else "direct"

        arquivo = a.get("arquivo") or ""
        caminho = base / arquivo if arquivo else None
        if not arquivo:
            faltas.append(f"{aid}: sem arquivo de criativo")
            ok_arq = "FALTA"
        elif not caminho.exists():
            faltas.append(f"{aid}: arquivo não encontrado ({arquivo})")
            ok_arq = "FALTA"
        else:
            ok_arq = "ok"
        for campo, rot in (("texto_principal", "texto principal"), ("titulo", "título")):
            if not (a.get(campo) or "").strip():
                faltas.append(f"{aid}: sem {rot}")
        if not (a.get("descricao") or "").strip():
            avisos.append(f"{aid}: sem descrição (opcional)")
        for campo in ("texto_principal", "titulo", "descricao"):
            if "—" in (a.get(campo) or ""):
                avisos.append(f"{aid}: travessão no {campo} (regra de humanização: tirar)")

        botao = a.get("botao") or ""
        if not botao:
            faltas.append(f"{aid}: sem botão (padrão {canal.upper()}: {BOTAO_PADRAO[canal]})")
        elif botao not in BOTOES[canal]:
            avisos.append(f"{aid}: botão \"{botao}\" fora do padrão {canal.upper()} ({' / '.join(BOTOES[canal])}); confira a decisão da oferta")

        destino = (a.get("destino") or "").strip()
        if canal == "x1":
            numero = a.get("whatsapp") or d.get("whatsapp") or "o número da página ligado à Leona"
            destino_txt = f"WhatsApp: {numero} (anúncio de mensagem; o flow da Leona responde)"
            url_final = ""
        else:
            if not destino.startswith("http"):
                faltas.append(f"{aid}: sem link de destino (página publicada)")
                destino_txt, url_final = "FALTA o link da página", ""
            else:
                destino_txt = destino
                url_final = destino + ("&" if "?" in destino else "?") + utm

        linhas_resumo.append(f"| {n} | `{aid}` | {a.get('conjunto', '')} | `{arquivo or '-'}` ({ok_arq}) | {aid} | {botao or 'FALTA'} | "
                             f"{'WhatsApp' if canal == 'x1' else (destino or 'FALTA')} |")
        b = [f"### Anúncio {n} · `{aid}`", "",
             f"- **Conjunto:** {a.get('conjunto') or 'o único da campanha'}",
             f"- **Nome do anúncio (use exatamente):** `{aid}`",
             f"- **Arquivo:** `ofertas/{oid}/{arquivo}`" + ("" if ok_arq == "ok" else " **(FALTA)**") +
             (f" · {a['formato']}" if a.get("formato") else ""),
             f"- **Copy:** variação `{aid}` de `10-anuncios/copy-anuncios.md`",
             f"- **Botão (chamada pra ação):** {botao or '**FALTA**'}",
             f"- **Clique leva pra:** {destino_txt}"]
        if canal == "direct" and url_final:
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
               f"| Conta | {d.get('conta') or 'a definir pelo Rafael'} |",
               f"| Nome | `{camp.get('nome', '')}` |",
               f"| Objetivo | {camp.get('objetivo', '')} |",
               f"| Estrutura | {camp.get('estrutura', '')} |",
               f"| Orçamento | {camp.get('orcamento_diario', '')} |",
               f"| Pixel | {d.get('pixel') or 'o da oferta (OFERTA.md > Recursos)'} |",
               f"| Canal | {canal_oferta.upper() or 'ver anúncio'} |"]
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
    saida, anuncios, faltas, avisos = montar(oid)
    print(f"{saida.relative_to(RAIZ)}: {len(anuncios)} anúncio(s), {len(faltas)} falta(s), {len(avisos)} aviso(s)")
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
