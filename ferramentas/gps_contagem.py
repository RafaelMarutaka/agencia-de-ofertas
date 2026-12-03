#!/usr/bin/env python3
"""Conta as dores da coleta do GPS e monta a tabela de frequências e o banco de frases.

Uso:
  python ferramentas/gps_contagem.py ofertas/<id>/04-gps/coleta.jsonl > ofertas/<id>/04-gps/frequencias.md
  python ferramentas/gps_contagem.py --objecoes ofertas/<id>/04-gps/objecoes.jsonl [--etapa antes_do_pagamento]
      > ofertas/<id>/04-gps/objecoes.md      # dúvidas de quem pagou x quem ficou sem pagamento confirmado
  python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl > ofertas/<id>/04-gps/linguagem.md
  python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl --para tsl|vsl
      # a mesma pesquisa salva, organizada pro formato de quem escreve (não refaz a coleta)

Linguagem do público (método: referencias/linguagem-do-publico.md). Uma linha por expressão observada nas MESMAS
fontes da coleta do GPS (e, depois da compra, feedback, avaliações e suporte autorizados), sem dado pessoal:
  {"trecho": "el molde se me achicó", "significado": "imprimiu e saiu menor que o tamanho real",
   "pais": "MX", "regiao": "", "fonte": "youtube", "link": "https://...", "data": "2026-12-03",
   "situacao": "comentário num tutorial de nacimiento", "autor": "apelido ou página (pra contar recorrência)",
   "perspectiva": "antes_da_compra" | "depois_da_compra",
   "tema": antes: problema | ja_tentou | duvida | resultado_desejado
           depois: percebeu_ao_usar | surpresa | expectativa_errada | dificuldade | nova_tarefa | pedido,
   "tipo": palavra | verbo | giria | expressao | comparacao | ditado}
- recorrente = a mesma expressão (normalizada) em 2 ou mais fontes ou autores diferentes; senão, isolada;
- sem link ou sem perspectiva a linha não entra (aparece no aviso);
- telefone ou e-mail no trecho: a linha é recusada (dado pessoal não entra);
- falta de pós-compra vira pergunta em aberto, nunca frase inventada.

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


# ---------------------------------------------------------------- linguagem do público
TEMAS = {
    "antes_da_compra": [("problema", "como descreve o problema"), ("ja_tentou", "o que já tentou"),
                        ("duvida", "dúvidas"), ("resultado_desejado", "resultado que deseja")],
    "depois_da_compra": [("percebeu_ao_usar", "o que só percebeu ao usar"), ("surpresa", "o que surpreendeu"),
                         ("expectativa_errada", "expectativa que estava errada"), ("dificuldade", "onde teve dificuldade"),
                         ("nova_tarefa", "tarefa que passou a querer fazer"), ("pedido", "o que pediu")],
}
PERGUNTAS_POS = {
    "percebeu_ao_usar": "O que a pessoa só percebe depois de abrir e usar o material?",
    "surpresa": "O que surpreendeu quem comprou (pro bem ou pro mal)?",
    "expectativa_errada": "Que expectativa de quem comprou não bateu com o que recebeu?",
    "dificuldade": "Em que passo quem comprou travou ou pediu ajuda ao suporte?",
    "nova_tarefa": "Depois de usar, que tarefa ou projeto a pessoa passou a querer fazer?",
    "pedido": "O que os compradores pediram que o produto não tinha?",
}
# uso de cada tema por formato: a TSL é lida (nomear, explicar, demonstrar, esclarecer); a VSL é ouvida (cena)
USO_TSL = {"problema": "nomear a dor", "ja_tentou": "nomear a dor (o que não funcionou)",
           "resultado_desejado": "promessa e resultado", "duvida": "esclarecer objeção (FAQ, perto do botão)",
           "expectativa_errada": "esclarecer objeção (o que a pessoa recebe de fato)",
           "dificuldade": "explicar o mecanismo / passo a passo", "percebeu_ao_usar": "demonstrar o uso",
           "surpresa": "demonstrar o uso", "nova_tarefa": "demonstrar o uso (o que dá pra fazer depois)",
           "pedido": "esclarecer objeção ou levar ao estrategista (escada)"}
CENA_VSL = {"problema": "abertura (a pessoa se reconhece na cena)", "ja_tentou": "virada (o que ela já tentou)",
            "resultado_desejado": "promessa", "duvida": "quebra de objeção", "expectativa_errada": "quebra de objeção",
            "dificuldade": "mecanismo / demonstração", "percebeu_ao_usar": "demonstração",
            "surpresa": "demonstração", "nova_tarefa": "fechamento (o que vem depois)", "pedido": "quebra de objeção"}
DADO_PESSOAL = re.compile(r"(\+?\d[\d\s().-]{8,}\d)|([\w.+-]+@[\w-]+\.[\w.]+)")


def contar_linguagem(linhas):
    ok, recusadas, incompletas = [], 0, 0
    for o in linhas:
        if DADO_PESSOAL.search(str(o.get("trecho", ""))):
            recusadas += 1
            continue
        if not o.get("trecho") or not o.get("link") or o.get("perspectiva") not in TEMAS:
            incompletas += 1
            continue
        ok.append(o)
    grupos = {}
    for o in ok:
        g = grupos.setdefault((o["perspectiva"], normalizar(o["trecho"])), {"o": o, "origens": set(), "linhas": []})
        g["origens"].add(normalizar(o.get("autor") or o.get("link")))
        g["linhas"].append(o)
    for g in grupos.values():
        g["n"] = len(g["origens"])
        g["recorrente"] = g["n"] >= 2
    datas = sorted(o.get("data", "") for o in ok if o.get("data"))
    return {"grupos": list(grupos.values()), "recusadas": recusadas, "incompletas": incompletas, "total": len(ok),
            "periodo": (datas[0], datas[-1]) if datas else None}


def _linha_expr(g, extra=""):
    o = g["o"]
    onde = " / ".join(x for x in (o.get("pais"), o.get("regiao")) if x) or "país não informado"
    rec = f"recorrente ({g['n']} fontes)" if g["recorrente"] else "isolada"
    return (f"- \"{o['trecho']}\" ({o.get('tipo', 'expressao')}, {rec}) = {o.get('significado', 'significado não anotado')}"
            f" · {onde} · {o.get('situacao', '')} · {o.get('fonte', '')} {o.get('data', '')} {o['link']}" + extra)


def relatorio_linguagem(r, para=None):
    cab = f"{r['total']} trechos de {len({g['o'].get('fonte') for g in r['grupos']})} tipo(s) de fonte" + \
          (f", coletados de {r['periodo'][0]} a {r['periodo'][1]}" if r["periodo"] else "")
    aviso = []
    if r["incompletas"]:
        aviso.append(f"{r['incompletas']} linha(s) sem trecho, link ou perspectiva ficaram fora.")
    if r["recusadas"]:
        aviso.append(f"{r['recusadas']} linha(s) recusadas por conter telefone ou e-mail (dado pessoal não entra).")
    por = defaultdict(list)
    for g in r["grupos"]:
        por[(g["o"]["perspectiva"], g["o"].get("tema"))].append(g)
    for v in por.values():
        v.sort(key=lambda g: (-g["n"], g["o"]["trecho"]))
    if para in ("tsl", "vsl"):
        return _para_formato(r, por, para, cab, aviso)
    out = ["# Linguagem do público", "", f"Base: `04-gps/linguagem.jsonl` ({cab}).",
           "Trecho no original, com o significado no contexto. Recorrente = 2 ou mais fontes ou autores; isolada = 1.",
           "É fala observada do público, nunca depoimento: não vira citação de cliente na copy.", *aviso, ""]
    for persp, titulo in (("antes_da_compra", "Antes da compra (lead)"), ("depois_da_compra", "Depois da compra (cliente)")):
        out += [f"## {titulo}", ""]
        algum = False
        for tema, rot in TEMAS[persp]:
            gs = por.get((persp, tema))
            if not gs:
                continue
            algum = True
            out += [f"### {rot}", *[_linha_expr(g) for g in gs], ""]
        sem_tema = [g for (p, t), gs in por.items() if p == persp and t not in dict(TEMAS[persp]) for g in gs]
        if sem_tema:
            algum = True
            out += ["### sem tema", *[_linha_expr(g) for g in sem_tema], ""]
        if not algum:
            out += ["- sem evidência nesta perspectiva ainda", ""]
    faltam = [t for t, _ in TEMAS["depois_da_compra"] if not por.get(("depois_da_compra", t))]
    if faltam:
        out += ["## Perguntas em aberto (pós-compra)", "",
                "Sem evidência de cliente pra estes pontos. Responder com feedback, avaliações ou suporte autorizados; não preencher com hipótese.", ""]
        out += [f"- {PERGUNTAS_POS[t]}" for t in faltam]
        out.append("")
    return "\n".join(out) + "\n"


def _para_formato(r, por, para, cab, aviso):
    if para == "tsl":
        out = ["# Linguagem do público para a TSL (copywriter-pagina)", "",
               f"Mesma pesquisa salva do GPS: `04-gps/linguagem.jsonl` ({cab}). Não refaça a coleta.",
               "Use a expressão onde ela melhora a compreensão: nomear a dor, explicar o mecanismo, demonstrar o uso, "
               "esclarecer uma objeção. Sem cota de gíria. Fala de pesquisa não vira depoimento. Uso do produto "
               "(\"imprimem só as fichas que usam\") só entra depois de conferir no material do Rafael.", *aviso, ""]
        usos = defaultdict(list)
        for (persp, tema), gs in por.items():
            for g in gs:
                usos[USO_TSL.get(tema, "outros")].append(g)
        ordem = ["nomear a dor", "nomear a dor (o que não funcionou)", "promessa e resultado", "explicar o mecanismo / passo a passo",
                 "demonstrar o uso", "demonstrar o uso (o que dá pra fazer depois)", "esclarecer objeção (FAQ, perto do botão)",
                 "esclarecer objeção (o que a pessoa recebe de fato)", "esclarecer objeção ou levar ao estrategista (escada)", "outros"]
        for u in ordem:
            if usos.get(u):
                out += [f"## {u}", *[_linha_expr(g, " · conferir no produto" if g["o"]["perspectiva"] == "depois_da_compra" else "")
                                     for g in sorted(usos[u], key=lambda g: -g["n"])], ""]
        return "\n".join(out) + "\n"
    out = ["# Linguagem do público para a VSL (arquiteto-vsl)", "",
           f"Mesma pesquisa salva do GPS: `04-gps/linguagem.jsonl` ({cab}). Não refaça a coleta.",
           "Escolha o que soa natural em voz alta e ajuda a pessoa a reconhecer a cena. Recorrente vem primeiro. "
           "Trecho longo: use o sentido, não a frase. Sem cota de gíria; fala de pesquisa não vira depoimento.", *aviso, ""]
    cenas = defaultdict(list)
    for (persp, tema), gs in por.items():
        for g in gs:
            cenas[CENA_VSL.get(tema, "outros")].append(g)
    for c in ["abertura (a pessoa se reconhece na cena)", "virada (o que ela já tentou)", "promessa", "mecanismo / demonstração",
              "demonstração", "quebra de objeção", "fechamento (o que vem depois)", "outros"]:
        gs = sorted(cenas.get(c, []), key=lambda g: (not g["recorrente"], -g["n"]))
        if not gs:
            continue
        out += [f"## {c}"]
        for g in gs:
            longo = len(g["o"]["trecho"].split()) > 12
            fala = "longo pra falar: use o sentido" if longo else ("dá pra falar" if g["recorrente"] else "isolada: usar só se soar natural")
            out.append(_linha_expr(g, f" · {fala}"))
        out.append("")
    return "\n".join(out) + "\n"


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--linguagem":
        para = sys.argv[sys.argv.index("--para") + 1] if "--para" in sys.argv else None
        with open(sys.argv[2], encoding="utf-8") as fh:
            linhas = [json.loads(l) for l in fh if l.strip()]
        sys.stdout.write(relatorio_linguagem(contar_linguagem(linhas), para))
        return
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
