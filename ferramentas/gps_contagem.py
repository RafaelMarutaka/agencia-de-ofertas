#!/usr/bin/env python3
"""Conta as dores da coleta do GPS e monta a tabela de frequências e o banco de frases.

Uso:
  python ferramentas/gps_contagem.py ofertas/<id>/04-gps/coleta.jsonl > ofertas/<id>/04-gps/frequencias.md
  python ferramentas/gps_contagem.py --objecoes ofertas/<id>/04-gps/objecoes.jsonl [--etapa antes_do_pagamento]
      > ofertas/<id>/04-gps/objecoes.md      # dúvidas de quem pagou x quem ficou sem pagamento confirmado

Objeções (depois do lançamento: conversas do X1, perguntas pré-venda, avaliações e suporte já autorizados).
Cada linha do objecoes.jsonl é um trecho de uma conversa ou de um feedback, SEM dado pessoal (nada de nome, telefone,
e-mail, comprovante; o id da conversa é um apelido) e com a frase resumida, não a conversa bruta:
  {"conversa": "c017", "fonte": "leona" | "pergunta_pre_venda" | "avaliacao" | "suporte" | "pos_compra",
   "canal": "x1" | "direct", "etapa": "antes_do_pagamento" | "depois_da_compra" | "pagina",
   "resultado": "pagou" | "sem_pagamento_confirmado" | "desconhecido", "janela_h": 72, "data": "2026-12-05",
   "tipo": "expressa" | "hipotese", "objecoes": ["como recebo o material"], "trecho": "perguntou se chega por e-mail"}
- cada objeção conta uma vez por conversa (várias linhas da mesma conversa se juntam);
- "pagou" vale se qualquer linha da conversa tiver pagamento confirmado; sem vínculo com o pagamento fica "desconhecido";
- tipo "hipotese" (ex.: saiu da página, parou no player, abandonou o checkout) não é objeção: vai numa lista à parte.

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


def contar_objecoes(linhas, etapa=None):
    conversas, hipoteses = {}, []
    for o in linhas:
        if etapa and o.get("etapa") != etapa:
            continue
        if o.get("tipo") == "hipotese":
            hipoteses.append(o)
            continue
        cid = o.get("conversa")
        if not cid:
            continue
        c = conversas.setdefault(cid, {"objecoes": {}, "resultado": "desconhecido", "fontes": set()})
        res = o.get("resultado") or "desconhecido"
        if res == "pagou" or (res == "sem_pagamento_confirmado" and c["resultado"] == "desconhecido"):
            c["resultado"] = res
        c["fontes"].add(o.get("fonte", "outro"))
        for x in o.get("objecoes", []):
            c["objecoes"].setdefault(normalizar(x), x)
    grupos = Counter(c["resultado"] for c in conversas.values())
    por_obj = defaultdict(Counter)
    rotulo = {}
    for c in conversas.values():
        for chave, original in c["objecoes"].items():
            rotulo.setdefault(chave, original)
            por_obj[rotulo[chave]][c["resultado"]] += 1
    return {"conversas": len(conversas), "grupos": grupos, "por_obj": por_obj, "hipoteses": hipoteses, "etapa": etapa}


def relatorio_objecoes(r):
    g = r["grupos"]
    np_, ns, nd = g.get("pagou", 0), g.get("sem_pagamento_confirmado", 0), g.get("desconhecido", 0)
    p = lambda n, t: f"{n}/{t} ({round(100 * n / t)}%)" if t else f"{n}/0"
    out = ["# Dúvidas e objeções: quem pagou x quem ficou sem pagamento confirmado", "",
           f"{r['conversas']} conversas ou feedbacks contados" + (f", etapa {r['etapa']}" if r["etapa"] else "") +
           f". Grupos: pagou {np_} · sem pagamento confirmado na janela {ns} · resultado desconhecido {nd}.",
           "Cada objeção conta uma vez por conversa. Resultado desconhecido = falta vínculo com o pagamento (não é perda).", ""]
    if min(np_, ns) < 10:
        out += [f"Atenção: grupo pequeno (pagou {np_}, sem pagamento {ns}). Diferenças de poucos pontos não sustentam conclusão.", ""]
    out += ["| Objeção | Pagou | Sem pagamento confirmado | Desconhecido | Leitura |", "|---|---|---|---|---|"]
    for obj, c in sorted(r["por_obj"].items(), key=lambda kv: -sum(kv[1].values())):
        fp = c["pagou"] / np_ if np_ else 0
        fs = c["sem_pagamento_confirmado"] / ns if ns else 0
        if np_ and fp >= 0.2:
            leitura = "frequente também entre compradores: vale explicar melhor, mesmo sem ser a causa da perda"
        elif ns and fs - fp >= 0.15 and c["sem_pagamento_confirmado"] >= 3:
            leitura = "mais comum entre quem não pagou: candidata a responder antes do pagamento"
        else:
            leitura = "sem diferença clara entre os grupos"
        out.append(f"| {obj} | {p(c['pagou'], np_)} | {p(c['sem_pagamento_confirmado'], ns)} | {c['desconhecido']} | {leitura} |")
    if r["hipoteses"]:
        out += ["", "## Hipóteses de comportamento (não são objeções ditas pelo público)", "",
                "Abandono de página, saída do player e abandono de checkout mostram a etapa, não o que a pessoa pensou.", ""]
        out += [f"- {h.get('etapa', '')}: {h.get('trecho', '')} ({h.get('fonte', '')}, {h.get('data', '')})" for h in r["hipoteses"]]
    return "\n".join(out) + "\n"


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--objecoes":
        etapa = sys.argv[sys.argv.index("--etapa") + 1] if "--etapa" in sys.argv else None
        with open(sys.argv[2], encoding="utf-8") as fh:
            linhas = [json.loads(l) for l in fh if l.strip()]
        sys.stdout.write(relatorio_objecoes(contar_objecoes(linhas, etapa)))
        return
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
