#!/usr/bin/env python3
"""Conta as dores da coleta do GPS e monta a tabela de frequências e o banco de frases.

Uso:
  python ferramentas/gps_contagem.py ofertas/<id>/04-gps/coleta.jsonl > ofertas/<id>/04-gps/frequencias.md

Cada linha do .jsonl é uma observação:
  {"fonte": "youtube", "link": "...", "data_consulta": "2026-12-03", "id": "...", "autor_ou_pagina": "...",
   "metricas": {...}, "texto": "...", "dores": ["preço alto", "não sabe por onde começar"], "tipo": "relato_publico"}

Regras de contagem:
- `tipo: promessa_anunciante` (texto de anúncio) fica FORA da contagem e vai numa tabela à parte.
- Republicação (mesmo texto normalizado, mesma fonte ou não) conta uma vez só.
- Uma dor conta no máximo uma vez por comentário, mesmo repetida na lista.
- Observação sem link não conta (e aparece no aviso de cobertura).
"""
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict


def normalizar(t):
    t = unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\W+", " ", t).strip()


def contar(linhas):
    vistos, rel, anuncio, sem_link = set(), [], [], 0
    for o in linhas:
        if not o.get("link"):
            sem_link += 1
            continue
        if o.get("tipo") == "promessa_anunciante":
            anuncio.append(o)
            continue
        chave = normalizar(o.get("texto", ""))
        if not chave or chave in vistos:
            continue
        vistos.add(chave)
        rel.append(o)
    freq, banco, fontes, rotulo = Counter(), defaultdict(list), Counter(), {}
    for o in rel:
        fontes[o.get("fonte", "outro")] += 1
        for chave, original in {normalizar(x): x for x in o.get("dores", [])}.items():
            d = rotulo.setdefault(chave, original)  # mesma dor escrita de jeitos diferentes conta junto
            freq[d] += 1
            banco[d].append(o)
    return {"relatos": rel, "anuncios": anuncio, "sem_link": sem_link, "freq": freq, "banco": banco, "fontes": fontes}


def relatorio(r):
    out = ["# Frequência das dores", "",
           f"Amostra contada: {len(r['relatos'])} relatos únicos do público "
           f"({', '.join(f'{k}: {v}' for k, v in r['fontes'].most_common()) or 'nenhum'}).",
           f"Fora da contagem: {len(r['anuncios'])} promessas de anunciante; {r['sem_link']} observações sem link.", "",
           "| # | Dor | Menções | % dos relatos |", "|---|---|---|---|"]
    total = len(r["relatos"]) or 1
    for i, (d, n) in enumerate(r["freq"].most_common(), 1):
        out.append(f"| {i} | {d} | {n} | {round(100 * n / total)}% |")
    if len(r["freq"]) < 5:
        out += ["", f"Atenção: só {len(r['freq'])} dor(es) com evidência. Entregue as sustentadas e explique a cobertura."]
    out += ["", "## Banco de frases por dor", ""]
    for d, _ in r["freq"].most_common():
        out.append(f"### {d}")
        for o in r["banco"][d][:8]:
            out.append(f"- \"{o.get('texto', '').strip()}\" ({o.get('fonte', '')}, {o.get('data_consulta', '')}) {o['link']}")
        out.append("")
    if r["anuncios"]:
        out += ["## Promessas dos anunciantes (não entram na contagem)", ""]
        for o in r["anuncios"][:20]:
            out.append(f"- {o.get('autor_ou_pagina', '')}: \"{o.get('texto', '').strip()[:200]}\" {o['link']}")
    return "\n".join(out) + "\n"


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    linhas = []
    with open(sys.argv[1], encoding="utf-8") as fh:
        for n, l in enumerate(fh, 1):
            l = l.strip()
            if l:
                try:
                    linhas.append(json.loads(l))
                except json.JSONDecodeError:
                    print(f"linha {n} inválida, ignorada", file=sys.stderr)
    sys.stdout.write(relatorio(contar(linhas)))


if __name__ == "__main__":
    main()
