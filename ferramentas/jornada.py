#!/usr/bin/env python3
"""Jornada do comprador: etapa do estrategista-de-oferta dentro da ficha (método: referencias/jornada-do-comprador.md).

Parte da concepção que o operador escolheu e da ficha atual. Não cria concepção, não refaz a lista de bônus do
Completo (isso é do gerador-de-ideias, pelo Arquiteto de Modelagem) e não abre outra aprovação: os achados entram
na ficha que o estrategista já fecha. Com a escada aprovada, o que a análise encontra vira SUGESTÃO pendente e só
substitui a escolha anterior quando o operador aprovar (`decidir ... aprovar`). O checkout e a página só recebem a
configuração aprovada (`para-checkout`).

Os itens da escada (bônus, bump, upsell, downsell) ficam em `oferta.json > escada`, cada um com a justificativa e
a evidência. O relatório legível é `05-ficha/jornada.md` (gerado) e o resumo aparece no OFERTA.md.

Uso (na raiz do repositório):
  python ferramentas/jornada.py carregar <id>          # traz planos, preços sugeridos, bônus e escada da escolhida e da ficha
  python ferramentas/jornada.py item <id> --tipo bonus|bump|upsell|downsell --nome "..." [--planos completo]
        [--preco ...] [--momento "..."] [--necessidade "..."] [--funcao "..."] [--essencial] [--irma <oferta>]
        [--origem modelagem|ficha|operador] [--estado aprovado|proposto|aberto] [--mesmo-que <chave>] [--evidencia "forca: texto"]
  python ferramentas/jornada.py planos <id> basico completo     # ordem dos planos (cada um inclui o anterior)
  python ferramentas/jornada.py analisar <id>          # "revise a jornada do comprador": só achados e lacunas
  python ferramentas/jornada.py sugerir <id> --tipo upsell|bump  # "me sugira um upsell": ofertas irmãs + feedback
  python ferramentas/jornada.py decidir <id> <S-id> aprovar|recusar|aplicar [--motivo "..."]
  python ferramentas/jornada.py ver <id>               # retomada: o que foi escolhido, a evidência, o que está pendente
  python ferramentas/jornada.py para-checkout <id>     # só o aprovado (cadastro-de-produto e construtor-de-pagina)
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import oferta  # noqa: E402

TIPOS = ["bonus", "bump", "upsell", "downsell"]
ROT_TIPO = {"bonus": "Bônus", "bump": "Order bump", "upsell": "Upsell", "downsell": "Downsell"}
ESTADOS = ["aprovado", "proposto", "aberto", "recusado"]
FORCA = {"pedido_de_cliente": "pedido real de cliente", "comportamento_de_compra": "comportamento observado em compras",
         "hipotese": "hipótese do estrategista"}
PARADA = set("""a o e as os um uma uns umas de da do das dos del la el los las lo y en em no na nos nas para pra por pelo
pela con com sem sin que se su sus seu sua mais mas mas muy muito ja ya tudo todo toda todos cada como mesmo misma mismo
ao al este esta isso eso ese esa the and of to plano bonus bono kit pack guia guía""".split())
CAMPOS_ITEM = ["nome", "planos", "preco", "momento", "necessidade", "funcao", "essencial", "irma", "origem", "estado", "mesmo_que"]


# ---------------------------------------------------------------- base
def tokens(txt):
    t = oferta.sem_acento(txt or "")
    return {w for w in re.split(r"[^a-z0-9]+", t) if len(w) > 2 and w not in PARADA}


def parecidos(a, b):
    """0..1: quanto o nome (e a função) de um item cobre o do outro."""
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb:
        return 0.0
    return len(ta & tb) / min(len(ta), len(tb))


def escada(o):
    e = o.setdefault("escada", {})
    e.setdefault("itens", {})
    e.setdefault("sugestoes", [])
    e.setdefault("analises", [])
    return e


def ordem_planos(o):
    e = escada(o)
    if e.get("planos"):
        return e["planos"]
    ps = list((o.get("planos") or {}).keys())
    for i in e["itens"].values():
        for p in i.get("planos") or []:
            if i["tipo"] == "bonus" and p not in ps:
                ps.append(p)
    base = [p for p in ("basico", "completo") if p in ps or not ps]
    return base + [p for p in ps if p not in base]


def incluidos(o, plano):
    """Bônus que quem escolheu `plano` já recebe (escada cumulativa: cada plano inclui os anteriores)."""
    ps = ordem_planos(o)
    alcance = ps[: ps.index(plano) + 1] if plano in ps else [plano]
    return [i for i in escada(o)["itens"].values()
            if i["tipo"] == "bonus" and i.get("estado") != "recusado" and set(i.get("planos") or []) & set(alcance)]


def chave_de(tipo, nome):
    return f"{tipo}:{oferta.slugify(nome)}"


def ficha_aprovada(o):
    return o["partes"]["ficha"]["estado"] == "aprovada"


def agora():
    return oferta.agora()


def _ler_jsonl(p):
    if not p.exists():
        return []
    out = []
    for l in p.read_text(encoding="utf-8").splitlines():
        l = l.strip()
        if l:
            try:
                out.append(json.loads(l))
            except json.JSONDecodeError:
                pass
    return out


# ---------------------------------------------------------------- evidência (GPS, objeções, vendas, ofertas irmãs)
def evidencias_publico(oid):
    """Trechos do GPS (linguagem do público) e objeções já registradas. Nada é coletado aqui."""
    gps = oferta.pasta(oid) / "04-gps"
    ling = _ler_jsonl(gps / "linguagem.jsonl")
    obj = _ler_jsonl(gps / "objecoes.jsonl")
    ev = []
    for x in ling:
        if not x.get("trecho") or not x.get("link"):
            continue
        tema = x.get("tema") or ""
        forca = "pedido_de_cliente" if x.get("perspectiva") == "depois_da_compra" and tema in ("pedido", "nova_tarefa") else (
            "relato" if x.get("perspectiva") == "depois_da_compra" else "lead")
        ev.append({"origem": "linguagem", "perspectiva": x.get("perspectiva"), "tema": tema, "texto": x["trecho"],
                   "significado": x.get("significado", ""), "fonte": f"{x.get('fonte', '')} {x.get('data', '')} {x['link']}".strip(),
                   "autor": x.get("autor") or x["link"], "forca": forca})
    for x in obj:
        if x.get("tipo") == "hipotese":
            continue
        txt = "; ".join(x.get("objecoes") or []) + (f" ({x['trecho']})" if x.get("trecho") else "")
        depois = x.get("etapa") == "depois_da_compra"
        ev.append({"origem": "objecoes", "perspectiva": "depois_da_compra" if depois else "antes_da_compra",
                   "tema": "pedido" if depois else "duvida", "texto": txt, "significado": "",
                   "fonte": f"04-gps/objecoes.jsonl {x.get('fonte', '')} {x.get('data', '')}".strip(),
                   "autor": x.get("conversa") or txt, "forca": "pedido_de_cliente" if depois else "lead"})
    return ev


def casar(texto, evs, minimo=2):
    t = tokens(texto)
    out = []
    for e in evs:
        comuns = t & tokens(e["texto"] + " " + e.get("significado", ""))
        if len(comuns) >= minimo or (t and len(comuns) / len(t) >= 0.5 and len(comuns) >= 1 and len(t) <= 2):
            out.append(e)
    return out


def ofertas_irmas(o):
    """Outras ofertas da agência no mesmo mercado. Exemplos só enxergam exemplos; ofertas reais só enxergam reais."""
    exemplo = o["id"].startswith("_exemplo")
    base = oferta.pasta_ofertas()
    irmas = []
    for p in sorted(base.iterdir()) if base.exists() else []:
        if not p.is_dir() or p.name == o["id"] or p.name in ("_modelo", "_mineracao"):
            continue
        if p.name.startswith("_exemplo") != exemplo or (p.name.startswith("_") and not exemplo):
            continue
        oj = p / "oferta.json"
        if oj.exists():
            x = json.loads(oj.read_text(encoding="utf-8"))
            nome, mercado = x.get("nome") or x["id"], (x.get("mercado") or "").upper()
            texto = " ".join([nome, *x.get("aliases", []), str((x.get("decisoes", {}).get("modelagem") or {}).get("titulo", ""))])
            irmas.append({"id": x["id"], "nome": nome, "mercado": mercado, "texto": texto, "registrada": True,
                          "planos": x.get("planos") or {}})
        else:
            m = re.search(r"-(br|mx|latam)$", p.name)
            irmas.append({"id": p.name, "nome": p.name.replace("-", " "), "mercado": m.group(1).upper() if m else "",
                          "texto": p.name.replace("-", " "), "registrada": False, "planos": {}})
    mercado = (o.get("mercado") or "").upper()
    return [i for i in irmas if not mercado or not i["mercado"] or i["mercado"] == mercado]


def _vendas(oid):
    try:
        import metricas
        return metricas.vendas(oid)
    except Exception:
        return []


def resultados_escada(o):
    """Bump e upsell que já venderam, por plano, a partir do histórico de vendas que o gestor de tráfego mantém
    (metricas.py, checkout importado). Com linhas 'exibida' há exposição: a adesão é calculada sobre quem viu."""
    vs = _vendas(o["id"])
    if not vs:
        return None
    pedidos = {}
    for v in vs:
        p = pedidos.setdefault(v["pedido"], {"plano": None, "itens": {}, "exibidos": set()})
        item = oferta.slugify(v.get("item") or "principal")
        if item == "principal":
            if v.get("status") == "aprovada":
                p["plano"] = oferta.slugify(v.get("plano") or "") or "sem-plano"
        elif v.get("status") == "exibida":
            p["exibidos"].add(item)
        elif v.get("status") == "aprovada":
            p["itens"][item] = v.get("plano")
    confirmados = {k: p for k, p in pedidos.items() if p["plano"]}
    out = {"pedidos": len(confirmados), "por_item": {}}
    for i in escada(o)["itens"].values():
        if i["tipo"] not in ("bump", "upsell", "downsell"):
            continue
        slug = oferta.slugify(i["nome"])
        alvo = set(i.get("planos") or []) or {p["plano"] for p in confirmados.values()}
        eleg = [p for p in confirmados.values() if p["plano"] in alvo]
        tem_exp = any(slug in p["exibidos"] or slug in p["itens"] for p in confirmados.values()) and \
            any(p["exibidos"] for p in confirmados.values())
        por_plano = {}
        for pl in sorted({p["plano"] for p in eleg}):
            ps = [p for p in eleg if p["plano"] == pl]
            aceit = sum(1 for p in ps if slug in p["itens"])
            viram = sum(1 for p in ps if slug in p["exibidos"] or slug in p["itens"]) if tem_exp else None
            por_plano[pl] = {"pedidos": len(ps), "aceitaram": aceit, "viram": viram}
        out["por_item"][i["chave"]] = {"exposicao": tem_exp, "por_plano": por_plano}
    return out


def compras_cruzadas(o, irma_id):
    a = {v.get("comprador") for v in _vendas(o["id"]) if v.get("comprador") and v.get("status") == "aprovada"}
    b = {v.get("comprador") for v in _vendas(irma_id) if v.get("comprador") and v.get("status") == "aprovada"}
    return len(a & b), len(a)


# ---------------------------------------------------------------- análise
def _sug(e, tipo, alvo, texto, motivo, evid, item=None):
    sid = "S-" + hashlib.sha1(f"{tipo}|{alvo}".encode()).hexdigest()[:6]
    e.setdefault("_vistas", []).append(sid)
    for s in e["sugestoes"]:
        if s["id"] == sid:
            if s["estado"] == "pendente" and (s["texto"], s["motivo"], s["evidencias"]) != (texto, motivo, evid):
                s.update(texto=texto, motivo=motivo, evidencias=evid, atualizada=agora())
            return s, False
    s = {"id": sid, "tipo": tipo, "alvo": alvo, "item": item, "texto": texto, "motivo": motivo, "evidencias": evid,
         "estado": "pendente", "quando": agora()}
    e["sugestoes"].append(s)
    return s, True


def _ev_curta(evs, n=2):
    return [{"forca": x["forca"] if x["forca"] in FORCA else "hipotese", "texto": x["texto"], "fonte": x["fonte"],
             "nota": "" if x["forca"] in FORCA else ("relato de cliente" if x["forca"] == "relato" else "fala de lead (antes da compra)")}
            for x in evs[:n]]


def analisar(o):
    """Devolve (achados, lacunas, novas_sugestoes, preservado). Não muda item nenhum: só registra sugestões pendentes."""
    e = escada(o)
    itens = e["itens"]
    evs = evidencias_publico(o["id"])
    achados, lacunas, novas = [], [], []
    ps = ordem_planos(o)

    # 1. bônus: quando é usado, que necessidade cobre, se o Básico continua de pé sem ele
    for i in [x for x in itens.values() if x["tipo"] == "bonus" and x.get("estado") != "recusado"]:
        falta = [c for c, rot in (("momento", "quando é usado"), ("necessidade", "que tarefa da promessa facilita")) if not i.get(c)]
        if falta:
            lacunas.append(f"{i['nome']}: falta dizer " + " e ".join(dict((("momento", "quando é usado"),
                                                                           ("necessidade", "que tarefa da promessa facilita")))[c] for c in falta))
        ligados = casar(i["nome"] + " " + (i.get("funcao") or ""), [x for x in evs if x["perspectiva"] == "depois_da_compra"])
        if ligados:
            achados.append(f"{i['nome']} ({', '.join(i.get('planos') or [])}): cliente fala disso depois da compra: "
                           f"\"{ligados[0]['texto']}\" ({ligados[0]['fonte']})")
        if i.get("essencial") and ps and ps[0] in (i.get("planos") or []):
            achados.append(f"{i['nome']}: essencial pra promessa e já está no plano de entrada ({ps[0]}): correto")
        elif i.get("essencial"):
            s, nova = _sug(e, "melhoria_produto", i["chave"],
                           f"Levar o essencial de \"{i['nome']}\" pro produto principal (Básico)",
                           "o Básico precisa cumprir a promessa sozinho; se o cliente só precisa disso porque faltou uma instrução, "
                           "é melhoria do produto, não bônus", _ev_curta(ligados) or [{"forca": "hipotese", "texto": "marcado como essencial pelo estrategista", "fonte": "", "nota": ""}],
                           item=i["chave"])
            achados.append(f"{i['nome']}: o Básico depende dele → melhoria do produto pro operador ({s['id']})")
            novas += [s] if nova else []
    dif = [x for x in evs if x["perspectiva"] == "depois_da_compra" and x["tema"] == "dificuldade"]
    for x in dif[:3]:
        achados.append(f"Dificuldade relatada depois da compra: \"{x['texto']}\" ({x['fonte']}). Se faltou instrução essencial, "
                       "é melhoria do produto (conferir no material antes)")

    # 2. bump, upsell e downsell: duplicidade com o que o plano já inclui
    for i in [x for x in itens.values() if x["tipo"] in ("bump", "upsell", "downsell") and x.get("estado") not in ("recusado", "aberto")]:
        for pl in i.get("planos") or ps:  # sem planos = oferecido a todos
            for b in incluidos(o, pl):
                if i.get("mesmo_que") == b["chave"] or parecidos(i["nome"], b["nome"]) >= 0.6 or (
                        i.get("funcao") and b.get("funcao") and parecidos(i["funcao"], b["funcao"]) >= 0.75):
                    s, nova = _sug(e, "duplicidade", f"{i['chave']}@{pl}",
                                   f"Não oferecer \"{i['nome']}\" como {ROT_TIPO[i['tipo']].lower()} pra quem escolheu {pl}",
                                   f"quem escolheu {pl} já recebe \"{b['nome']}\" ({b.get('funcao') or b.get('necessidade') or 'mesma função'})",
                                   [{"forca": "hipotese", "texto": f"{b['nome']} incluído no plano {pl}", "fonte": "oferta.json > escada", "nota": "conferência da escada"}],
                                   item=i["chave"])
                    achados.append(f"Duplicidade: {ROT_TIPO[i['tipo']]} \"{i['nome']}\" pra quem escolheu {pl}, que já recebe "
                                   f"\"{b['nome']}\" ({s['id']})")
                    novas += [s] if nova else []

    # 3. resultados (quando houver pedidos): o bump ou upsell fez sentido pra aquele plano?
    res = resultados_escada(o)
    if res:
        for ch, r in res["por_item"].items():
            i = itens[ch]
            for pl, c in r["por_plano"].items():
                if r["exposicao"] and c["viram"]:
                    achados.append(f"{ROT_TIPO[i['tipo']]} \"{i['nome']}\" no plano {pl}: {c['aceitaram']} de {c['viram']} compradores "
                                   f"elegíveis que viram a oferta aceitaram ({round(100 * c['aceitaram'] / c['viram'])}%)")
                else:
                    achados.append(f"{ROT_TIPO[i['tipo']]} \"{i['nome']}\" no plano {pl}: {c['aceitaram']} pedido(s) com o item em "
                                   f"{c['pedidos']} pedido(s) do plano (sem dado de exposição: é contagem, não taxa de adesão)")

    # 4. campos em aberto: propor só com evidência
    avaliados = set()
    for tipo in ("bump", "upsell"):
        do_tipo = [x for x in itens.values() if x["tipo"] == tipo and x.get("estado") != "recusado"]
        if not do_tipo or all(x.get("estado") == "aberto" for x in do_tipo):
            avaliados.add(tipo)
            prop = propor(o, tipo, evs)
            if prop:
                s, nova = prop
                achados.append(f"{ROT_TIPO[tipo]} em aberto: proposta {s['id']} \"{s['texto']}\" (força: "
                               f"{FORCA.get(s['evidencias'][0]['forca'], 'hipótese')})")
                novas += [s] if nova else []
            else:
                lacunas.append(f"{ROT_TIPO[tipo]}: fica em aberto (sem evidência que sustente uma ideia convincente)")

    # 5. perguntas de pós-compra sem resposta
    if not [x for x in evs if x["perspectiva"] == "depois_da_compra"]:
        lacunas.append("Sem evidência de pós-compra (feedback, avaliação, suporte): bônus e escada avaliados só pela promessa; "
                       "as perguntas em aberto estão em 04-gps/linguagem.md")

    # sugestão pendente que os dados de hoje não sustentam mais fica registrada como obsoleta (não some, não duplica)
    vistas = set(e.pop("_vistas", []))
    for s in e["sugestoes"]:
        if s["estado"] == "pendente" and s["id"] not in vistas and (s["tipo"] in ("duplicidade", "melhoria_produto") or (s["tipo"] == "novo" and s["alvo"].split(":")[0] in avaliados)):
            s.update(estado="obsoleta", decidida=agora(), decisao_motivo="os dados da última análise não sustentam mais")
            achados.append(f"{s['id']} ficou obsoleta: {s['texto']}")
    preservado = preservado_txt(o)
    return achados, lacunas, novas, preservado


def propor(o, tipo, evs=None):
    """Proposta complementar com evidência. Upsell: oferta irmã antes de produzir algo novo. Sem evidência: None."""
    e = escada(o)
    evs = evidencias_publico(o["id"]) if evs is None else evs
    pos = [x for x in evs if x["perspectiva"] == "depois_da_compra" and x["tema"] in ("pedido", "nova_tarefa", "dificuldade", "expectativa_errada")]
    ja = [x for x in e["itens"].values() if x.get("estado") != "recusado"]
    if tipo == "upsell":
        melhores = []
        for irma in ofertas_irmas(o):
            ligados = casar(irma["texto"], pos, minimo=1)
            cruz, base = compras_cruzadas(o, irma["id"]) if irma["registrada"] else (0, 0)
            if not ligados and not cruz:
                continue
            ev = []
            if cruz:
                ev.append({"forca": "comportamento_de_compra", "texto": f"{cruz} de {base} compradores desta oferta também compraram {irma['id']}",
                           "fonte": "metricas.py (vendas confirmadas)", "nota": ""})
            ev += _ev_curta(ligados)
            if any(parecidos(irma["nome"], x["nome"]) >= 0.6 for x in ja):
                continue  # o comprador já recebe algo igual em algum plano
            melhores.append((cruz, len(ligados), irma, ev))
        if not melhores:
            return None
        melhores.sort(key=lambda m: (m[0], m[1]), reverse=True)
        _c, _n, irma, ev = melhores[0]
        momento = ev[0]["texto"] if ev else ""
        texto = f"Upsell: {irma['nome']} (oferta irmã {irma['id']}" + ("" if irma["registrada"] else ", pasta antiga sem oferta.json") + ")"
        motivo = (f"depois da compra o cliente quer {('fazer o que aparece em: ' + momento) if momento else 'o projeto seguinte'}; "
                  "a oferta já existe, então não precisa produzir nada novo")
        return _sug(e, "novo", f"upsell:{irma['id']}", texto, motivo, ev)
    # bump: complemento rápido de entender no checkout, ligado a uma dificuldade ou pedido de quem comprou
    candidatos = [x for x in pos if x["tema"] in ("pedido", "dificuldade")]
    for x in candidatos:
        if any(casar(b["nome"] + " " + (b.get("funcao") or ""), [x], minimo=1) for b in ja):
            continue  # já coberto por um bônus ou item da escada
        return _sug(e, "novo", f"bump:{oferta.slugify(x['texto'])[:40]}",
                    f"Bump a formular a partir de: \"{x['texto']}\"",
                    "complemento opcional que a pessoa entende rápido no checkout; confira antes se não é instrução que falta no produto",
                    _ev_curta([x]))
    return None


def preservado_txt(o):
    m = (o.get("decisoes") or {}).get("modelagem") or {}
    itens = escada(o)["itens"].values()
    planos = []
    for p in ordem_planos(o):
        v = (o.get("planos") or {}).get(p) or {}
        planos.append(f"{v.get('nome') or p} {v.get('preco') or ''}".strip())
    bon = [f"{i['nome']} ({'/'.join(i.get('planos') or [])})" for i in itens if i["tipo"] == "bonus" and i.get("estado") != "recusado"]
    esc = [f"{ROT_TIPO[i['tipo']]}: {i['nome'] if i.get('estado') != 'aberto' else 'em aberto'}" for i in itens
           if i["tipo"] != "bonus" and i.get("estado") != "recusado"]
    return {"concepcao": (f"#{m.get('numero')} {m.get('titulo', '')}".strip() if m else (o.get("nome") or o["id"])),
            "planos": planos, "bonus": bon, "escada": esc, "ficha": f"v{o['partes']['ficha'].get('versao', 1)} "
            + ("aprovada" if ficha_aprovada(o) else oferta.ROTULO.get(o["partes"]["ficha"]["estado"], ""))}


def _hash_entrada(o):
    e = escada(o)
    base = {"itens": e["itens"], "planos": ordem_planos(o), "ev": evidencias_publico(o["id"]),
            "irmas": [i["id"] for i in ofertas_irmas(o)], "res": resultados_escada(o),
            "recusadas": sorted(s["id"] for s in e["sugestoes"] if s["estado"] != "pendente")}
    return hashlib.sha1(json.dumps(base, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()[:12]


# ---------------------------------------------------------------- relatório
def escrever_md(o, achados=None, lacunas=None):
    e = escada(o)
    pv = preservado_txt(o)
    out = [f"# Jornada do comprador: {o.get('nome') or o['id']}", "",
           "> Gerado por `ferramentas/jornada.py` (etapa do estrategista dentro da ficha). Não edite à mão. "
           "A concepção, os planos e os bônus escolhidos continuam valendo; sugestão só substitui algo com a aprovação do operador.", "",
           f"- Concepção escolhida: {pv['concepcao']}", f"- Ficha: {pv['ficha']}",
           f"- Planos: {' · '.join(pv['planos']) or 'a definir'}", ""]
    out += ["## Itens da escada (o que foi escolhido e por quê)", "",
            "| Item | Tipo | Planos | Estado | Origem | Quando usa | Necessidade | Justificativa e evidência |", "|---|---|---|---|---|---|---|---|"]
    for i in sorted(e["itens"].values(), key=lambda x: (TIPOS.index(x["tipo"]), x["nome"])):
        just = " / ".join(f"{j['texto']}" + "".join(f" [{FORCA.get(v['forca'], v['forca'])}: {v['texto']} {v.get('fonte', '')}]"
                                                    for v in j.get("evidencias", [])) for j in i.get("justificativa", []))
        out.append(f"| {i['nome']} | {ROT_TIPO[i['tipo']]} | {', '.join(i.get('planos') or []) or '-'} | {i.get('estado', '')} | "
                   f"{i.get('origem', '')} | {i.get('momento') or ''} | {i.get('necessidade') or i.get('funcao') or ''} | {just.replace('|', '/')} |")
    out.append("")
    if achados is not None:
        out += ["## Última análise", "", *([f"- {a}" for a in achados] or ["- nenhum achado"]), "",
                "### Lacunas", "", *([f"- {x}" for x in lacunas] or ["- nenhuma"]), ""]
    pend = [s for s in e["sugestoes"] if s["estado"] == "pendente"]
    out += ["## Sugestões pendentes (esperam o operador; checkout e página não mudam até a aprovação)", ""]
    for s in pend:
        out.append(f"- **{s['id']}** {s['texto']}. Motivo: {s['motivo']}.")
        out += [f"  - {FORCA.get(v['forca'], v['forca'])}{(' (' + v['nota'] + ')') if v.get('nota') else ''}: {v['texto']} {v.get('fonte', '')}".rstrip()
                for v in s["evidencias"]]
    if not pend:
        out.append("- nenhuma")
    out.append("")
    dec = [s for s in e["sugestoes"] if s["estado"] != "pendente"]
    if dec:
        out += ["## Sugestões decididas", ""]
        out += [f"- {s['id']} {s['estado']} em {s.get('decidida', '')[:10]}: {s['texto']}" + (f" · {s['decisao_motivo']}" if s.get("decisao_motivo") else "")
                for s in dec]
        out.append("")
    p = oferta.pasta(o["id"]) / "05-ficha" / "jornada.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(out) + "\n", encoding="utf-8")
    return p


def secao_oferta_md(o):
    """Resumo pro OFERTA.md (retomada)."""
    e = o.get("escada") or {}
    if not e.get("itens") and not e.get("sugestoes"):
        return []
    out = ["## Escada comercial e jornada do comprador (`05-ficha/jornada.md`)", ""]
    for i in sorted(e.get("itens", {}).values(), key=lambda x: (TIPOS.index(x["tipo"]), x["nome"])):
        if i.get("estado") == "recusado":
            continue
        ult = (i.get("justificativa") or [{}])[-1].get("texto", "")
        out.append(f"- {ROT_TIPO[i['tipo']]} · {i['nome'] if i.get('estado') != 'aberto' else '(em aberto)'} · "
                   f"{', '.join(i.get('planos') or []) or '-'} · {i.get('estado')}" + (f" · por quê: {ult}" if ult else ""))
    pend = [s for s in e.get("sugestoes", []) if s["estado"] == "pendente"]
    out += [f"- **Sugestão pendente {s['id']}:** {s['texto']} (`jornada.py decidir {o['id']} {s['id']} aprovar|recusar`)" for s in pend]
    if e.get("analises"):
        out.append(f"- Última análise: {e['analises'][-1]['quando'][:16].replace('T', ' ')}")
    return out + [""]


# ---------------------------------------------------------------- comandos
def _salvar(o, msg=None):
    oferta.salvar(o, msg)


def upsert_item(o, tipo, nome, **kw):
    e = escada(o)
    ch = kw.pop("chave", None) or chave_de(tipo, nome)
    i = e["itens"].get(ch)
    nova = i is None
    if nova:
        i = e["itens"][ch] = {"chave": ch, "tipo": tipo, "nome": nome, "planos": [], "estado": "proposto",
                              "origem": "ficha", "justificativa": [], "criado": agora()}
    mudou = {}
    for c in CAMPOS_ITEM:
        v = kw.get(c)
        if v is None or v == i.get(c):
            continue
        if not nova and i.get("estado") == "aprovado" and c in ("nome", "planos", "preco") and ficha_aprovada(o) and not kw.get("_decidido"):
            raise SystemExit(f"{i['nome']} está aprovado na ficha. Mudança vira sugestão (jornada.py analisar/sugerir) e só vale com o ok do operador.")
        mudou[c] = [i.get(c), v]
        i[c] = v
    ev = kw.get("evidencias") or []
    txt = kw.get("justificativa")
    if txt or ev:
        j = {"quando": agora(), "texto": txt or "", "evidencias": ev}
        if not any(x.get("texto") == j["texto"] and x.get("evidencias") == ev for x in i["justificativa"]):
            i["justificativa"].append(j)
            mudou["justificativa"] = True
    if mudou:
        i["atualizado"] = agora()
    return i, nova, mudou


def _evidencia_arg(lista):
    out = []
    for x in lista or []:
        forca, _, texto = x.partition(":")
        forca = forca.strip()
        if forca not in FORCA:
            raise SystemExit(f"--evidencia começa com a força: {', '.join(FORCA)} (ex.: \"pedido_de_cliente: 3 pediram a versão da porta\")")
        texto, _, fonte = texto.partition("|")
        out.append({"forca": forca, "texto": texto.strip(), "fonte": fonte.strip(), "nota": ""})
    return out


def cmd_item(a):
    o = oferta.carregar(a.id)
    kw = {c: getattr(a, c, None) for c in CAMPOS_ITEM if c != "nome"}
    kw["planos"] = a.planos.split(",") if a.planos else None
    kw["essencial"] = True if a.essencial else None
    i, nova, mudou = upsert_item(o, a.tipo, a.nome, chave=a.chave, justificativa=a.justificativa,
                                 evidencias=_evidencia_arg(a.evidencia), **kw)
    if not nova and not mudou:
        print(f"{i['chave']}: sem mudança")
        return
    _salvar(o, f"escada: {ROT_TIPO[a.tipo].lower()} \"{a.nome}\" {'registrado' if nova else 'atualizado'}")
    escrever_md(o)
    print(f"{i['chave']}: {'registrado' if nova else 'atualizado (' + ', '.join(mudou) + ')'}")


def cmd_planos(a):
    o = oferta.carregar(a.id)
    escada(o)["planos"] = a.planos
    _salvar(o, "escada: ordem dos planos " + " < ".join(a.planos))
    print(" < ".join(a.planos))


PRECO = re.compile(r"((?:R\$|MX\$|US\$|\$)\s?\d+(?:[.,]\d+)?)")


def _bonus_da_lista(txt):
    """Lista numerada logo depois de um título ou linha que fala de bônus."""
    out, dentro = [], False
    for l in txt.splitlines():
        s = l.strip()
        if re.search(r"b[oô]nus", oferta.sem_acento(s)) and not re.match(r"^\d+[.)]", s):
            dentro = True
            continue
        if dentro:
            m = re.match(r"^\d+[.)]\s+(.+)", s)
            if m:
                out.append(m.group(1).strip())
            elif s.startswith("#") or (s and not s.startswith("-") and out):
                dentro = False
    return out


def _item_de_texto(t):
    t = re.sub(r"\*\*", "", t)
    plano = None
    m = re.search(r"\(([^)]*)\)\s*$", t)
    if m and (PRECO.search(m.group(1)) or m.group(1).strip().lower() in ("base", "basico", "básico", "completo")):
        plano = oferta.slugify(m.group(1))
        t = t[: m.start()].strip()
    partes = re.split(r"\s+·\s+|:\s+", t, maxsplit=2)
    nome = partes[0].strip(" .")
    return nome, plano, (partes[1].strip() if len(partes) > 1 else ""), (partes[2].strip() if len(partes) > 2 else "")


def confirmar_ficha(o):
    """Confirma somente itens presentes na ficha, sem promover hipóteses da modelagem."""
    texto = (oferta.pasta(o["id"]) / "05-ficha/ficha.md").read_text("utf8")
    nomes = {chave_de("bonus", _item_de_texto(t)[0]) for t in _bonus_da_lista(texto)}
    tipos = {"order bump": "bump", "upsell": "upsell", "downsell": "downsell"}
    for tipo, valor in re.findall(r"^-\s*(Order bump|Upsell|Downsell):[ \t]*(.+)$", texto, re.M | re.I):
        nomes.add(chave_de(tipos[tipo.lower()], _item_de_texto(valor)[0]))
    for item in escada(o)["itens"].values():
        if item["estado"] == "proposto" and chave_de(item["tipo"], item["nome"]) in nomes:
            item["estado"] = "aprovado"
            item["confirmado_na_ficha"] = o["partes"]["ficha"]["versao"]
        elif item.get("confirmado_na_ficha") and item["estado"] == "aprovado" and chave_de(item["tipo"], item["nome"]) not in nomes:
            item["estado"] = "proposto"


def cmd_carregar(a):
    o = oferta.carregar(a.id)
    base = oferta.pasta(o["id"])
    lidos, ignorados = [], []
    fontes = [("modelagem", base / "03-modelagens" / "escolhida.md"),
              ("ficha", base / "05-ficha" / "ficha.md")]
    for origem, arq in fontes:
        if not arq.exists():
            continue
        txt = arq.read_text(encoding="utf-8")
        for m in re.finditer(r"Plano (B[aá]sico|Completo)\*{0,2}[^:\n]*:\*{0,2}\s*([^\n]*)", txt):
            plano = oferta.slugify(m.group(1))
            preco = PRECO.search(m.group(2))
            if preco and not (o.get("planos") or {}).get(plano, {}).get("preco"):
                o.setdefault("planos", {}).setdefault(plano, {})["preco_sugerido"] = preco.group(1)
                lidos.append(f"preço sugerido {plano} {preco.group(1)} ({origem})")
        for t in _bonus_da_lista(txt):
            nome, plano, momento, nec = _item_de_texto(t)
            if not nome or len(nome) < 3 or "abre/preenche" in nome:  # linha-modelo da ficha vazia
                continue
            ch = chave_de("bonus", nome)
            if ch in escada(o)["itens"]:
                ignorados.append(f"{nome} (já registrado)")
                continue
            if origem == "modelagem" and any(parecidos(nome, x["nome"]) >= 0.8
                                            for x in escada(o)["itens"].values() if x["tipo"] == "bonus"):
                ignorados.append(f"{nome} (igual a um bônus já registrado)")
                continue
            upsert_item(o, "bonus", nome, planos=[plano or "completo"], momento=momento or None, necessidade=nec or None,
                        origem=origem, estado="proposto",
                        justificativa=f"vem da {'concepção escolhida' if origem == 'modelagem' else 'ficha'}, redação preservada")
            lidos.append(f"bônus {nome} ({origem})")
        for m in re.finditer(r"^-\s*(Order bump|Upsell|Downsell):[ \t]*(.*)$", txt, re.M | re.I):
            tipo = {"order bump": "bump", "upsell": "upsell", "downsell": "downsell"}[m.group(1).lower()]
            val = m.group(2).strip()
            aberto = not val or oferta.sem_acento(val) in ("a definir", "em aberto", "-", "nao", "nenhum")
            nome = "em aberto" if aberto else _item_de_texto(val)[0]
            ch = chave_de(tipo, nome)
            if ch in escada(o)["itens"] or (aberto and any(x["tipo"] == tipo for x in escada(o)["itens"].values())):
                ignorados.append(f"{tipo} {nome} (já registrado)")
                continue
            upsert_item(o, tipo, nome, origem=origem, estado="aberto" if aberto else "proposto",
                        justificativa=f"vem da {'concepção escolhida' if origem == 'modelagem' else 'ficha'}")
            lidos.append(f"{tipo} {nome} ({origem})")
    if ficha_aprovada(o):
        confirmar_ficha(o)
    if lidos or ficha_aprovada(o):
        _salvar(o, "escada carregada da concepção escolhida e da ficha: " + "; ".join(lidos)[:300])
    escrever_md(o)
    print("Carregado: " + ("; ".join(lidos) if lidos else "nada novo"))
    if ignorados:
        print("Mantido como estava: " + "; ".join(ignorados))
    if not escada(o)["itens"]:
        print("Nenhum item reconhecido no formato padrão. Registre com `jornada.py item` (a redação da concepção continua valendo).")


def cmd_analisar(a):
    o = oferta.carregar(a.id)
    e = escada(o)
    achados, lacunas, novas, pv = analisar(o)
    h = _hash_entrada(o)  # depois da análise: o estado das sugestões já é o de hoje
    repetida = bool(e["analises"]) and e["analises"][-1]["entrada"] == h and not novas and not any("ficou obsoleta" in a for a in achados)
    if not repetida:
        e["analises"].append({"quando": agora(), "entrada": h, "achados": len(achados), "lacunas": len(lacunas),
                              "sugestoes_novas": [s["id"] for s in novas]})
        e["analises"] = e["analises"][-20:]
        _salvar(o, f"jornada do comprador analisada: {len(achados)} achado(s), {len(lacunas)} lacuna(s), {len(novas)} sugestão(ões) nova(s)")
    escrever_md(o, achados, lacunas)
    print(f"# Jornada do comprador: {o.get('nome') or o['id']}")
    print(f"Preservado: concepção {pv['concepcao']} · ficha {pv['ficha']} · planos {', '.join(pv['planos']) or 'a definir'} · "
          f"bônus {', '.join(pv['bonus']) or 'nenhum registrado'}" + (f" · {', '.join(pv['escada'])}" if pv["escada"] else ""))
    if repetida:
        print(f"Mesmos dados da análise de {e['analises'][-1]['quando'][:16].replace('T', ' ')}: nada novo, nada duplicado.")
    print("\nAchados:")
    print("\n".join(f"- {x}" for x in achados) or "- nenhum")
    print("\nLacunas:")
    print("\n".join(f"- {x}" for x in lacunas) or "- nenhuma")
    pend = [s for s in e["sugestoes"] if s["estado"] == "pendente"]
    if pend:
        print("\n" + ("Sugestões pendentes (valem só com o seu ok; checkout fica como está):" if ficha_aprovada(o)
                      else "Sugestões pra fechar a ficha (entram na ficha que você vai aprovar):"))
        for s in pend:
            print(f"- {s['id']} {s['texto']}")
    print(f"\nRelatório: {oferta.pasta(o['id']) / '05-ficha' / 'jornada.md'}")


def cmd_sugerir(a):
    o = oferta.carregar(a.id)
    prop = propor(o, a.tipo)
    escada(o).pop("_vistas", None)
    if not prop:
        irmas = ofertas_irmas(o)
        print(f"Sem {ROT_TIPO[a.tipo].lower()} com evidência. "
              + (f"Ofertas irmãs olhadas: {', '.join(i['id'] for i in irmas)}; nenhuma ligada a um pedido ou compra observada."
                 if irmas else "Nenhuma oferta irmã no mesmo mercado.")
              + (" O que já está aprovado continua como está." if any(x["tipo"] == a.tipo and x.get("estado") == "aprovado" for x in escada(o)["itens"].values())
                 else " O campo fica em aberto (nada é produzido nem configurado)."))
        return
    s, nova = prop
    _salvar(o, f"sugestão {s['id']} registrada: {s['texto']}" if nova else None)
    escrever_md(o)
    print(f"{s['id']} {s['texto']}")
    print(f"Por quê: {s['motivo']}")
    for v in s["evidencias"]:
        print(f"- {FORCA.get(v['forca'], v['forca'])}{(' (' + v['nota'] + ')') if v.get('nota') else ''}: {v['texto']} {v.get('fonte', '')}".rstrip())
    print(f"O checkout continua como está. Pra valer: `python ferramentas/jornada.py decidir {o['id']} {s['id']} aprovar` "
          "(com o seu ok); depois o cadastro-de-produto configura.")


def cmd_decidir(a):
    o = oferta.carregar(a.id)
    e = escada(o)
    s = next((x for x in e["sugestoes"] if x["id"] == a.sugestao), None)
    if not s:
        raise SystemExit(f"Sugestão {a.sugestao} não encontrada (jornada.py ver {a.id}).")
    if s["estado"] != "pendente":
        print(f"{s['id']} já está {s['estado']}")
        return
    if a.decisao == "aplicar" and ficha_aprovada(o):
        raise SystemExit("A ficha já está aprovada: só o operador aprova a mudança (decidir ... aprovar, com o ok dele).")
    s.update(estado={"aprovar": "aprovada", "recusar": "recusada", "aplicar": "aplicada_na_ficha"}[a.decisao],
             decidida=agora(), decisao_motivo=a.motivo or "")
    afetadas = []
    if a.decisao in ("aprovar", "aplicar"):
        estado = "aprovado" if a.decisao == "aprovar" else "proposto"
        just = f"{s['texto']} ({s['id']}): {s['motivo']}"
        if s["tipo"] == "duplicidade":
            ch, _, pl = s["alvo"].partition("@")
            i = e["itens"][ch]
            upsert_item(o, i["tipo"], i["nome"], chave=ch, planos=[p for p in (i.get("planos") or ordem_planos(o)) if p != pl], _decidido=True,
                        justificativa=just, evidencias=s["evidencias"])
        elif s["tipo"] == "novo":
            tipo = s["alvo"].split(":")[0]
            nome = re.sub(r"^(Upsell|Bump a formular a partir de):\s*", "", s["texto"]).strip('"')
            for x in e["itens"].values():
                if x["tipo"] == tipo and x.get("estado") == "aberto":
                    x["estado"] = "recusado"  # o campo em aberto foi preenchido
            irma = s["alvo"].split(":", 1)[1] if tipo == "upsell" else None
            upsert_item(o, tipo, nome, origem="sugestao", estado=estado, irma=irma, _decidido=True, justificativa=just,
                        evidencias=s["evidencias"])
        elif s["tipo"] == "melhoria_produto":
            oferta_pend = o.setdefault("pendencias", [])
            txt = f"melhoria do produto (jornada {s['id']}): {s['texto']}"
            if not any(p.get("texto") == txt for p in oferta_pend):
                oferta_pend.append({"texto": txt, "origem": "estrategista-de-oferta", "quando": agora()})
        if a.decisao == "aprovar" and s["tipo"] != "melhoria_produto":
            for parte in ("checkout", "pagina"):
                info = o["partes"][parte]
                if info["estado"] in ("concluida", "aprovada", "em_andamento", "aguardando_operador"):
                    info.update(estado="desatualizada", nota=f"revisar: escada mudou ({s['id']})")
                    afetadas.append(parte)
    _salvar(o, f"sugestão {s['id']} {s['estado']}: {s['texto']}" + (f" ({a.motivo})" if a.motivo else ""))
    escrever_md(o)
    print(f"{s['id']} {s['estado']}" + (f". Marcadas pra revisar: {', '.join(afetadas)}" if afetadas else ""))


def cmd_ver(a):
    o = oferta.carregar(a.id)
    p = escrever_md(o)
    print(p.read_text(encoding="utf-8"))


def cmd_para_checkout(a):
    o = oferta.carregar(a.id)
    e = escada(o)
    if not ficha_aprovada(o):
        raise SystemExit("A ficha ainda não foi aprovada. Nada vai pro checkout antes disso.")
    print(f"# Configuração comercial aprovada: {o.get('nome') or o['id']}")
    for p in ordem_planos(o):
        v = (o.get("planos") or {}).get(p) or {}
        bon = [i["nome"] for i in incluidos(o, p) if i.get("estado") == "aprovado"]
        print(f"- Plano {v.get('nome') or p}: {v.get('preco') or 'preço não registrado (oferta.py preco)'}"
              + (f" · inclui {', '.join(bon)}" if bon else ""))
    for i in e["itens"].values():
        if i["tipo"] != "bonus" and i.get("estado") == "aprovado":
            print(f"- {ROT_TIPO[i['tipo']]}: {i['nome']}" + (f" · {i['preco']}" if i.get("preco") else "")
                  + f" · oferecer a: {', '.join(i.get('planos') or []) or 'todos os planos'}")
    pend = [s for s in e["sugestoes"] if s["estado"] == "pendente"]
    if pend:
        print("NÃO configurar (sugestões esperando o operador): " + "; ".join(f"{s['id']} {s['texto']}" for s in pend))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("carregar"); s.add_argument("id"); s.set_defaults(f=cmd_carregar)
    s = sp.add_parser("item"); s.add_argument("id"); s.add_argument("--tipo", choices=TIPOS, required=True)
    s.add_argument("--nome", required=True); s.add_argument("--chave"); s.add_argument("--planos")
    s.add_argument("--preco"); s.add_argument("--momento"); s.add_argument("--necessidade"); s.add_argument("--funcao")
    s.add_argument("--essencial", action="store_true"); s.add_argument("--irma"); s.add_argument("--mesmo-que", dest="mesmo_que")
    s.add_argument("--origem", choices=["modelagem", "ficha", "operador", "sugestao"]); s.add_argument("--estado", choices=ESTADOS)
    s.add_argument("--justificativa"); s.add_argument("--evidencia", action="append")
    s.set_defaults(f=cmd_item)
    s = sp.add_parser("planos"); s.add_argument("id"); s.add_argument("planos", nargs="+"); s.set_defaults(f=cmd_planos)
    s = sp.add_parser("analisar"); s.add_argument("id"); s.set_defaults(f=cmd_analisar)
    s = sp.add_parser("sugerir"); s.add_argument("id"); s.add_argument("--tipo", choices=["upsell", "bump"], required=True)
    s.set_defaults(f=cmd_sugerir)
    s = sp.add_parser("decidir"); s.add_argument("id"); s.add_argument("sugestao"); s.add_argument("decisao", choices=["aprovar", "recusar", "aplicar"])
    s.add_argument("--motivo"); s.set_defaults(f=cmd_decidir)
    s = sp.add_parser("ver"); s.add_argument("id"); s.set_defaults(f=cmd_ver)
    s = sp.add_parser("para-checkout"); s.add_argument("id"); s.set_defaults(f=cmd_para_checkout)
    a = ap.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
