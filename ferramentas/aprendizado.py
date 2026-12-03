#!/usr/bin/env python3
"""Histórico de aprendizado de cada oferta: testes, mudanças, erros, leituras e decisões num lugar só.

Um histórico por oferta, em ofertas/<id>/14-aprendizado/historico.jsonl (só acrescenta, nunca apaga),
com canal (x1 | direct) e destino (x1 | tsl | vsl) em cada registro. O legível é gerado em
14-aprendizado/APRENDIZADO.md e o resumo entra no OFERTA.md. Método e definições: referencias/aprendizado.md.

O que estava no ar
  componente <oferta> --tipo flow|pagina|vsl|checkout|planos|criativo|copy|anuncio --chave <nome> --versao v2 --desde 2026-12-05
             [--ate D] [--descricao "..."] [--arquivo caminho] [--elemento chave=valor ...] [--mercado MX] [--parte pagina]
  veiculacao <oferta> --anuncio A1-G2 [--anuncio-id 120...] --arquivo 10-anuncios/criativos/A1-G2.mp4 --copy A1-G2
             --destino x1|tsl|vsl [--destino-versao pagina-principal=v2] [--plano premium] --desde D [--ate D]
             [--primeiro-frame ".."] [--primeira-frase ".."] [--demonstracao-s 4] [--promessa ".."] [--cta ".."]
  no-ar <oferta> [--data D]                     o que o público recebia naquela data (componentes e anúncios)

Registrar sem abrir experimento ("troquei o gancho", "o checkout do Premium abria o Básico")
  registrar <oferta|termo> --tipo mudanca|erro|teste|decisao|aprendizado|limitacao|rodada --titulo "..."
             [--canal x1|direct] [--destino x1|tsl|vsl] [--mercado MX] [--data D] [--inicio D] [--fim D]
             [--motivo ".."] [--mudou ".."] [--comparavel ".."] [--evidencia ".."] [--limitacao ".." ...] [--decisao ".."]
             [--origem rafael|agencia] [--componente tipo:chave=versao ...] [--anuncio A1-G2 ...] [--ref caminho ...]
             erro:        [--sintoma ..] [--causa ..] [--causa-status confirmada|investigando] [--correcao ..] [--reconhecer ..]
             aprendizado: [--reaproveitar ..] [--contexto ..] [--origem-aprendizado <oferta>#A-0003]
             teste/hipótese: [--hipotese ..] [--observar ..] [--esforco ..] [--verba ..]
             [--condicao chave=valor ...]   condições em que valeu (canal, destino, mercado, checkout.plataforma, flow.fluxo...)
  atualizar <oferta> <A-id> [--causa ..] [--causa-status ..] [--correcao ..] [--verificacao ..] [--status corrigido|verificado|aberto]
  decidir <oferta> <A-id> --decisao ".." --motivo ".."           decisão tomada a partir de uma leitura
  releitura <oferta> <A-id> --leitura ".." --categoria ... --por-que-parecia-razoavel ".."   nova leitura datada (a antiga fica)

Consultar
  historico <oferta> [--desde-rodada] [--tipo erro] [--anuncio A1-G2]   o que mudou (desde a última rodada)
  explicar <oferta> --anuncio A1-G1           por que mexemos nesse anúncio e se o problema estava nele ou depois do clique
  ver <oferta> <A-id>                         um registro, o que estava no ar, mudanças simultâneas e releituras
  buscar "<texto>" [--tipo erro] [--canal x1] [--exemplos]          entre todas as ofertas
  checar <oferta> "<o que vai fazer na rodada nova>" [--exemplos]   avisa se já deu errado, onde e se as condições ainda valem
  vsl <oferta> [--data D]                     em que minuto a VSL mostra o produto e quantos chegaram lá
  objecoes <oferta>                           dúvidas de quem pagou x quem ficou sem pagamento (04-gps/objecoes.jsonl)
  transferir --de x1 --para direct [--exemplos]                    aprendizados de um canal e o que muda no outro
  comparar <oferta> [<oferta> ...]             X1 x Direct com indicadores de mesma definição
  proximos [--oferta X] [--exemplos]          até 3 próximos passos com evidência (CEO)
  gerar <oferta>                              reescreve 14-aprendizado/APRENDIZADO.md

Ofertas de exemplo (pasta ofertas/_exemplo-*) ficam fora das buscas entre ofertas, a menos que se peça --exemplos:
exemplo valida o fluxo, nunca sustenta conclusão comercial.
"""
import argparse
import json
import re
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import oferta  # noqa: E402

TIPOS = ["mudanca", "erro", "teste", "leitura", "decisao", "aprendizado", "limitacao", "rodada", "componente", "veiculacao",
         "atualizacao", "releitura"]
ROTULO_TIPO = {"mudanca": "Mudança", "erro": "Erro", "teste": "Teste/hipótese", "leitura": "Leitura de resultado",
               "decisao": "Decisão", "aprendizado": "Aprendizado", "limitacao": "Limitação", "rodada": "Rodada",
               "componente": "Versão no ar", "veiculacao": "Anúncio veiculado"}
CATEGORIAS = {"desempenho": "desempenho com volume", "pouca-verba": "recebeu pouca verba / pouco volume",
              "pagamento-pendente": "pagamento ainda pendente", "erro-operacional": "erro operacional",
              "medicao": "falha de medição ou atribuição", "inconclusivo": "inconclusivo"}
COMPONENTES = ["flow", "pagina", "vsl", "checkout", "planos", "criativo", "copy", "anuncio", "outro"]
SINONIMOS = [{"gancho", "hook", "abertura", "primeira frase"}, {"checkout", "pagamento", "pagar"},
             {"botao", "cta", "link"}, {"previa", "amostra", "demonstracao", "por dentro"}, {"pix", "spei", "oxxo"},
             {"premium", "completo"}, {"basico", "simples"}, {"preco", "valor", "ticket"}, {"pixel", "utm", "atribuicao", "rastreio"},
             {"flow", "fluxo", "mensagem", "whatsapp"}, {"pagina", "tsl", "landing"}, {"vsl", "video de vendas", "player"}]
VAZIAS = {"o", "a", "os", "as", "de", "do", "da", "dos", "das", "e", "em", "no", "na", "um", "uma", "que", "pra", "para", "com",
          "por", "se", "ja", "foi", "vai", "vou", "eu", "nos", "mais", "mas", "sem", "nao", "esse", "essa", "isso", "ao", "como"}


# ---------------------------------------------------------------- básico
def hoje():
    return datetime.now().astimezone().date().isoformat()


def sem_acento(t):
    return unicodedata.normalize("NFKD", str(t)).encode("ascii", "ignore").decode().lower()


def palavras(t):
    """Palavras significativas; sinônimos viram um conceito só (contam uma vez)."""
    ws = {w for w in re.split(r"\W+", sem_acento(t)) if len(w) > 2 and w not in VAZIAS}
    ws |= set(re.findall(r"\b[a-z]\d+-[a-z]\d+\b", sem_acento(t)))  # ids de anúncio (A1-G1)
    out = set()
    for w in ws:
        g = next((i for i, g in enumerate(SINONIMOS) if w in g), None)
        out.add(f"#{g}" if g is not None else w)
    for i, g in enumerate(SINONIMOS):
        if any(" " in x and x in sem_acento(t) for x in g):
            out.add(f"#{i}")
    return out


def pasta_apr(oid):
    return oferta.pasta(oid) / "14-aprendizado"


def arq_hist(oid):
    return pasta_apr(oid) / "historico.jsonl"


def e_exemplo(oid):
    return oid.startswith("_exemplo")


def info(oid):
    arq = oferta.pasta(oid) / "oferta.json"
    o = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {"id": oid}
    return {"id": oid, "nome": o.get("nome") or oid, "mercado": o.get("mercado", ""), "canal": o.get("canal", ""),
            "exemplo": e_exemplo(oid) or bool(o.get("exemplo"))}


def resolver(termo):
    if (oferta.pasta(termo)).is_dir():
        return termo
    achados, _ = oferta.encontrar(termo)
    if len(achados) == 1:
        return achados[0]["id"]
    if not achados:
        raise SystemExit(f"Nenhuma oferta encontrada para '{termo}'. Use o id (python ferramentas/oferta.py lista).")
    nomes = "\n".join(f"  {o['id']}\t{o.get('nome', '')}" for o in achados)
    raise SystemExit(f"Mais de uma oferta parece com '{termo}'. Qual?\n{nomes}")


def todas_ofertas(exemplos=False):
    base = oferta.pasta_ofertas()
    for p in sorted(base.iterdir()) if base.exists() else []:
        if not p.is_dir() or not (p / "14-aprendizado" / "historico.jsonl").exists():
            continue
        if p.name.startswith("_") and not (exemplos and e_exemplo(p.name)):
            continue
        yield p.name


def ler(oid):
    arq = arq_hist(oid)
    if not arq.exists():
        return []
    out = []
    for n, l in enumerate(arq.read_text(encoding="utf-8").splitlines(), 1):
        l = l.strip()
        if l:
            try:
                out.append(json.loads(l))
            except json.JSONDecodeError:
                print(f"aviso: linha {n} de {arq} inválida, ignorada", file=sys.stderr)
    return out


def proximo_id(regs):
    n = max([int(r["id"].split("-")[1]) for r in regs if str(r.get("id", "")).startswith("A-")] or [0])
    return f"A-{n + 1:04d}"


def gravar(oid, reg, regerar=True):
    regs = ler(oid)
    reg = {k: v for k, v in reg.items() if v not in (None, "", [], {})}
    reg["id"] = proximo_id(regs)
    reg.setdefault("oferta", oid)
    reg.setdefault("registrado", oferta.agora())
    if info(oid)["exemplo"]:
        reg["exemplo"] = True
    pasta_apr(oid).mkdir(parents=True, exist_ok=True)
    with arq_hist(oid).open("a", encoding="utf-8") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")
    if regerar:
        gerar_md(oid)
        atualizar_oferta(oid, reg)
    return reg["id"]


def atualizar_oferta(oid, reg):
    """Regrava o OFERTA.md (que tem a seção de aprendizado) e o histórico geral da oferta, quando a oferta existe."""
    if not (oferta.pasta(oid) / "oferta.json").exists():
        return
    try:
        o = oferta.carregar(oid)
        if reg.get("tipo") in ("componente", "veiculacao", "atualizacao", "releitura"):
            (oferta.pasta(oid) / "oferta.json").write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            oferta.escrever_indice_oferta(o)
            oferta.atualizar_indice_geral()
        else:
            oferta.salvar(o, f"aprendizado {reg['id']}: {ROTULO_TIPO.get(reg['tipo'], reg['tipo'])} · {reg.get('titulo', '')}"[:200])
            if not info(oid)["exemplo"]:
                oferta.evento(agente_do(reg), "info",
                              f"{ROTULO_TIPO.get(reg['tipo'], reg['tipo'])} registrado: {reg.get('titulo', '')}"[:200], oid)
    except SystemExit:
        pass


def agente_do(reg):
    return {"erro": "gestor-de-trafego", "leitura": "gestor-de-trafego", "decisao": "gestor-de-trafego",
            "aprendizado": "ceo"}.get(reg.get("tipo"), "gestor-de-trafego")


def kv(lista):
    out = {}
    for x in lista or []:
        if "=" not in x:
            raise SystemExit(f"Use chave=valor (veio '{x}').")
        k, v = x.split("=", 1)
        out[k.strip()] = v.strip()
    return out


# ---------------------------------------------------------------- estado consolidado
def consolidado(oid):
    """Registros principais com atualizações e releituras penduradas (nada é sobrescrito)."""
    regs = ler(oid)
    base = {r["id"]: dict(r, atualizacoes=[], releituras=[], decisoes=[]) for r in regs if r["tipo"] not in ("atualizacao", "releitura")}
    for r in regs:
        alvo = base.get(r.get("ref"))
        if not alvo:
            continue
        if r["tipo"] == "releitura":
            alvo["releituras"].append(r)
        elif r["tipo"] == "atualizacao":
            alvo["atualizacoes"].append(r)
            for k in ("causa", "causa_status", "correcao", "verificacao", "status", "reconhecer"):
                if r.get(k):
                    alvo[k + "_atual"] = r[k]
    for r in base.values():
        if r["tipo"] == "decisao" and r.get("ref") in base:
            base[r["ref"]]["decisoes"].append(r)
    return base


def status_erro(r):
    st = r.get("status_atual") or r.get("status")
    if st:
        return st
    if r.get("verificacao_atual") or r.get("verificacao"):
        return "verificado"
    if r.get("correcao_atual") or r.get("correcao"):
        return "corrigido (falta verificar)"
    return "aberto"


def data_de(r):
    return r.get("data") or (r.get("periodo") or {}).get("inicio") or (r.get("desde")) or r.get("registrado", "")[:10]


def componentes_no_ar(oid, quando=None, regs=None):
    quando = quando or hoje()
    regs = regs if regs is not None else _ler_aplicado(oid)
    ativos = {}
    for r in regs:
        if r["tipo"] != "componente":
            continue
        if r.get("desde", "") <= quando and (not r.get("ate") or r["ate"] >= quando):
            chave = (r["componente"], r["chave"], r.get("mercado", ""))
            if chave not in ativos or ativos[chave].get("desde", "") <= r.get("desde", ""):
                ativos[chave] = r
    return sorted(ativos.values(), key=lambda r: (COMPONENTES.index(r["componente"]) if r["componente"] in COMPONENTES else 99, r["chave"]))


def veiculacoes_no_ar(oid, quando=None, regs=None):
    quando = quando or hoje()
    regs = regs if regs is not None else _ler_aplicado(oid)
    ativos = {}
    for r in regs:
        if r["tipo"] == "veiculacao" and r.get("desde", "") <= quando and (not r.get("ate") or r["ate"] >= quando):
            ativos[(r["anuncio"], r["destino"])] = r
    return list(ativos.values())


def rotulo_comp(c):
    return f"{c['componente']}:{c['chave']}={c['versao']}" + (f" [{c['mercado']}]" if c.get("mercado") else "")


def contexto_atual(oid, quando=None):
    """Condições atuais da oferta pra comparar com as condições de um erro antigo."""
    i = info(oid)
    ctx = {"canal": {i["canal"]}, "mercado": {i["mercado"]}}
    add = lambda k, v: ctx.setdefault(k, set()).add(str(v))
    for c in componentes_no_ar(oid, quando):
        add(c["componente"], c["chave"])
        add(f"{c['componente']}.versao", c["versao"])
        for k, v in (c.get("elementos") or {}).items():
            add(f"{c['componente']}.{k}", v)
    for v in veiculacoes_no_ar(oid, quando):
        add("destino", v["destino"])
        for k, x in (v.get("criativo") or {}).items():
            add(f"veiculacao.{k}", x)
    return {k: {x for x in v if x} for k, v in ctx.items() if any(v)}


def simultaneas(oid, r, regs):
    """Outras mudanças e trocas de versão dentro do período do registro."""
    ini = (r.get("periodo") or {}).get("inicio") or data_de(r)
    fim = (r.get("periodo") or {}).get("fim")
    if not fim:
        if r["tipo"] in ("mudanca", "teste"):
            # vale até a próxima leitura de resultado (é ela que vai julgar a mudança)
            prox = sorted(data_de(x) for x in regs if x["tipo"] == "leitura" and data_de(x) >= ini)
            fim = prox[0] if prox else hoje()
        else:
            fim = data_de(r)
    out = []
    for x in regs:
        if x["id"] == r["id"] or x["id"] == r.get("ref") or x.get("ref") == r["id"]:
            continue
        if x["tipo"] in ("mudanca", "componente", "erro") and ini <= data_de(x) <= fim:
            if x["tipo"] == "componente":
                out.append(f"{data_de(x)} {x['id']} versão no ar: {rotulo_comp(x)}")
            else:
                out.append(f"{data_de(x)} {x['id']} {ROTULO_TIPO[x['tipo']].lower()}: {x.get('titulo', '')}")
    return out


# ---------------------------------------------------------------- comandos de registro
def cmd_componente(a):
    oid = resolver(a.oferta)
    regs = _ler_aplicado(oid)
    versao = a.versao
    if not versao and a.parte and (oferta.pasta(oid) / "oferta.json").exists():
        versao = f"v{oferta.carregar(oid)['partes'][a.parte].get('versao', 1)}"
    if not versao:
        raise SystemExit("Diga a versão (--versao v2) ou a parte da oferta (--parte pagina) pra usar a versão atual dela.")
    desde = a.desde or hoje()
    fechadas = [r for r in regs if r["tipo"] == "componente" and r["componente"] == a.tipo and r["chave"] == a.chave
                and r.get("mercado", "") == (a.mercado or "") and not r.get("ate") and r.get("desde", "") <= desde]
    reg = {"tipo": "componente", "componente": a.tipo, "chave": a.chave, "versao": versao, "desde": desde, "ate": a.ate,
           "mercado": a.mercado, "descricao": a.descricao, "arquivo": a.arquivo, "elementos": kv(a.elemento),
           "parte": a.parte, "motivo": a.motivo, "origem": a.origem, "data": desde, "titulo": f"{a.tipo} {a.chave} {versao} no ar",
           "substitui": [r["id"] for r in fechadas]}
    rid = gravar(oid, reg)
    print(f"{oid} {rid}: {a.tipo}:{a.chave}={versao} no ar desde {desde}"
          + (f" (substitui {', '.join(rotulo_comp(r) for r in fechadas)})" if fechadas else ""))
    return rid


def _aplicar_fechamentos(regs):
    """Aplica os 'saiu do ar em' das atualizações nos componentes, pra leitura de período."""
    por_id = {r["id"]: r for r in regs}
    for r in regs:
        if r["tipo"] in ("componente", "veiculacao"):
            for x in r.get("substitui") or []:
                if x in por_id and not por_id[x].get("ate"):
                    por_id[x]["ate"] = r["desde"]
    return regs


def _ler_aplicado(oid):
    return _aplicar_fechamentos(ler(oid))


def cmd_veiculacao(a):
    oid = resolver(a.oferta)
    regs = _ler_aplicado(oid)
    desde = a.desde or hoje()
    antigas = [r for r in regs if r["tipo"] == "veiculacao" and r["anuncio"] == a.anuncio and r["destino"] == a.destino
               and not r.get("ate") and r.get("desde", "") <= desde]
    criativo = {k: v for k, v in (("primeiro_frame", a.primeiro_frame), ("primeira_frase", a.primeira_frase),
                                  ("demonstracao_s", a.demonstracao_s), ("promessa", a.promessa), ("cta", a.cta)) if v not in (None, "")}
    reg = {"tipo": "veiculacao", "anuncio": a.anuncio, "anuncio_id": a.anuncio_id, "arquivo": a.arquivo, "copy": a.copy,
           "destino": a.destino, "destino_versao": a.destino_versao, "plano": a.plano, "desde": a.desde or hoje(), "ate": a.ate,
           "criativo": criativo, "mercado": a.mercado, "data": a.desde or hoje(), "substitui": [r["id"] for r in antigas],
           "titulo": f"{a.anuncio} → {a.destino}" + (f" ({a.destino_versao})" if a.destino_versao else "")}
    if a.arquivo and not (oferta.pasta(oid) / a.arquivo).exists():
        reg["aviso"] = "arquivo não encontrado na pasta da oferta no momento do registro"
    rid = gravar(oid, reg)
    outros = [r for r in ler(oid) if r["tipo"] == "veiculacao" and r.get("arquivo") == a.arquivo and r["destino"] != a.destino]
    print(f"{oid} {rid}: {reg['titulo']}" + (f" · o mesmo arquivo também vai pra {', '.join(sorted({r['destino'] for r in outros}))} "
                                              f"(cada combinação fica separada)" if outros else ""))


def cmd_registrar(a):
    oid = resolver(a.oferta)
    i = info(oid)
    data = a.data or a.inicio or hoje()
    canal = a.canal or (i["canal"] if i["canal"] in ("x1", "direct") else "")
    destino = a.destino or ("x1" if canal == "x1" else "")
    reg = {"tipo": a.tipo, "titulo": a.titulo, "data": data, "periodo": {"inicio": a.inicio or data, "fim": a.fim},
           "mercado": a.mercado or i["mercado"], "canal": canal, "destino": destino, "origem": a.origem,
           "motivo": a.motivo, "mudou": a.mudou, "comparavel": a.comparavel, "evidencia": a.evidencia,
           "metricas": json.loads(a.metricas) if a.metricas else None, "limitacoes": a.limitacao, "decisao": a.decisao,
           "categoria": a.categoria, "anuncios": a.anuncio, "refs": a.ref, "condicoes": kv(a.condicao),
           "sintoma": a.sintoma, "causa": a.causa, "causa_status": a.causa_status, "correcao": a.correcao,
           "verificacao": a.verificacao, "reconhecer": a.reconhecer, "reaproveitar": a.reaproveitar, "contexto": a.contexto,
           "origem_aprendizado": a.origem_aprendizado, "hipotese": a.hipotese, "observar": a.observar,
           "esforco": a.esforco, "verba": a.verba, "resultado": a.resultado}
    if a.tipo == "erro":
        reg["causa_status"] = a.causa_status or ("confirmada" if a.causa else "investigando")
        reg["status"] = "verificado" if a.verificacao else ("corrigido" if a.correcao else "aberto")
    regs = _ler_aplicado(oid)
    if a.tipo in ("mudanca", "rodada", "teste"):
        # o que estava no ar ANTES desta mudança (versões registradas no mesmo dia entram como mudanças simultâneas)
        regs_antes = [r for r in regs if r.get("desde", r.get("data", "")) < data or r["tipo"] not in ("componente", "veiculacao")]
        regs_antes = [dict(r, ate=None) if r.get("ate") == data else r for r in regs_antes]
    else:
        regs_antes = regs
    reg["no_ar"] = [rotulo_comp(c) for c in componentes_no_ar(oid, data, regs_antes)]
    reg["anuncios_no_ar"] = sorted({f"{v['anuncio']}→{v['destino']}" for v in veiculacoes_no_ar(oid, data, regs_antes)})
    novos = []
    for c in a.componente or []:
        m = re.match(r"^(\w+):([^=]+)=(.+)$", c)
        if not m:
            raise SystemExit(f"--componente no formato tipo:chave=versao (veio '{c}')")
        novos.append(m.groups())
    rid = gravar(oid, reg, regerar=not novos)
    print(f"{oid} {rid}: {ROTULO_TIPO[a.tipo]} · {a.titulo}")
    for tipo, chave, versao in novos:
        ns = argparse.Namespace(oferta=oid, tipo=tipo, chave=chave, versao=versao, desde=data, ate=None, mercado=a.mercado or "",
                                descricao=a.mudou or a.titulo, arquivo=None, elemento=[], parte=None, motivo=f"{rid}: {a.titulo}",
                                origem=a.origem)
        cmd_componente(ns)
    sim = simultaneas(oid, dict(reg, id=rid), _ler_aplicado(oid))
    if sim:
        print("no mesmo período também mudou:\n  " + "\n  ".join(sim))
    if a.tipo in ("mudanca", "teste", "rodada"):
        avisos = checar(oid, " ".join(filter(None, [a.titulo, a.mudou, a.motivo])), exemplos=i["exemplo"], ignorar={(oid, rid)})
        if avisos:
            print("atenção, já aconteceu algo parecido:")
            for x in avisos[:3]:
                print("  " + x)


def cmd_atualizar(a):
    oid = resolver(a.oferta)
    base = consolidado(oid)
    if a.rid not in base:
        raise SystemExit(f"{a.rid} não existe em {oid}")
    reg = {"tipo": "atualizacao", "ref": a.rid, "data": a.data or hoje(), "causa": a.causa, "causa_status": a.causa_status,
           "correcao": a.correcao, "verificacao": a.verificacao, "status": a.status, "reconhecer": a.reconhecer, "nota": a.nota}
    if a.verificacao and not a.status:
        reg["status"] = "verificado"
    elif a.correcao and not a.status:
        reg["status"] = "corrigido"
    rid = gravar(oid, reg)
    print(f"{oid} {rid}: atualização de {a.rid} ({reg.get('status') or 'nota'})")


def cmd_decidir(a):
    oid = resolver(a.oferta)
    base = consolidado(oid)
    if a.rid not in base:
        raise SystemExit(f"{a.rid} não existe em {oid}")
    r = base[a.rid]
    reg = {"tipo": "decisao", "ref": a.rid, "titulo": a.decisao, "decisao": a.decisao, "motivo": a.motivo, "data": a.data or hoje(),
           "canal": r.get("canal"), "destino": r.get("destino"), "mercado": r.get("mercado"), "evidencia": f"{a.rid}: {r.get('titulo', '')}",
           "limitacoes": a.limitacao, "anuncios": r.get("anuncios"), "condicoes": r.get("condicoes"), "resultado": a.resultado}
    rid = gravar(oid, reg)
    print(f"{oid} {rid}: decisão sobre {a.rid}: {a.decisao}")


def cmd_releitura(a):
    oid = resolver(a.oferta)
    base = consolidado(oid)
    if a.rid not in base:
        raise SystemExit(f"{a.rid} não existe em {oid}")
    if not a.por_que_parecia_razoavel:
        raise SystemExit("Explique por que a leitura ou decisão original parecia razoável na época (--por-que-parecia-razoavel).")
    reg = {"tipo": "releitura", "ref": a.rid, "data": a.data or hoje(), "leitura": a.leitura, "categoria": a.categoria,
           "por_que_parecia_razoavel": a.por_que_parecia_razoavel, "evidencia": a.evidencia, "refs": a.ref}
    rid = gravar(oid, reg)
    print(f"{oid} {rid}: nova leitura de {a.rid} ({CATEGORIAS.get(a.categoria, a.categoria or '')}); a original continua no histórico")


def registrar_leitura(arq_json, dados, saida):
    """Chamada pelo trafego.py --registrar: uma leitura por período, com indicadores e tipo de leitura por item."""
    arq_json = Path(arq_json).resolve()
    oid = arq_json.parent.parent.name
    try:
        rel = str(arq_json.relative_to(oferta.pasta(oid)))
    except ValueError:
        rel = str(arq_json)
    itens = []
    for x in saida:
        ind = x.get("indicadores") or {}
        itens.append({"item": x.get("nome") or x.get("id"), "nivel": x.get("nivel"), "decisao_sugerida": x.get("decisao"),
                      "motivo": x.get("motivo"), "categoria": x.get("leitura"), "categoria_motivo": x.get("leitura_motivo"),
                      **{k: ind.get(k) for k in ("entradas", "definicao_entrada", "compradores", "gasto", "receita", "margem",
                                                 "custo_entrada", "conversao", "custo_comprador", "receita_100", "margem_100",
                                                 "margem_por_comprador", "pendentes", "custos_ausentes")}})
    cats = [i["categoria"] for i in itens]
    gargalos = []
    for it in dados.get("itens", []):
        v = it.get("vsl") or {}
        if v.get("plays") and v.get("marcos", {}).get("primeira_demonstracao") is not None:
            seg = v["marcos"]["primeira_demonstracao"]
            pontos = sorted((int(k), n) for k, n in (v.get("alcance") or {}).items() if n is not None and int(k) <= seg)
            if pontos:
                gargalos.append({"item": it.get("nome") or it.get("id"), "tipo": "vsl-demonstracao", "segundo": seg,
                                 "chegaram": pontos[-1][1], "de": v["plays"], "denominador": "plays",
                                 "visitas": ((it.get("entradas") or {}).get("visitas") or (it.get("funil") or {}).get("visitas"))})
        sv = (it.get("funil") or {}).get("secao_vista") or {}
        vis = (it.get("funil") or {}).get("visitas")
        if sv.get("n") is not None and vis:
            gargalos.append({"item": it.get("nome") or it.get("id"), "tipo": "secao-pouco-vista", "secao": sv.get("secao"),
                             "chegaram": sv["n"], "de": vis, "denominador": "visitas"})
        for c in it.get("checkout_planos") or []:
            if c.get("abriu") and c.get("botao") and c["abriu"] != c["botao"]:
                gargalos.append({"item": it.get("nome") or it.get("id"), "tipo": "checkout-plano-errado", "botao": c["botao"],
                                 "abriu": c["abriu"]})
    reg = {"tipo": "leitura", "titulo": f"Leitura {dados['periodo']['inicio']} a {dados['periodo']['fim']}",
           "data": dados["periodo"]["fim"], "periodo": dados["periodo"], "canal": dados.get("canal"),
           "destino": dados.get("destino") or ("x1" if dados.get("canal") == "x1" else ""),
           "mercado": dados.get("mercado") or info(oid)["mercado"], "moeda": dados.get("moeda"),
           "janela_confirmacao_h": dados.get("janela_confirmacao_h"), "cobertura": dados.get("cobertura"),
           "vendas_sem_anuncio": dados.get("vendas_sem_anuncio"), "itens": itens, "gargalos": gargalos,
           "categoria": max(set(cats), key=cats.count) if cats else None, "refs": [rel, rel.replace(".json", ".md")],
           "anuncios": [i["item"] for i in itens if i["nivel"] in (None, "anuncio")]}
    regs = _ler_aplicado(oid)
    reg["no_ar"] = [rotulo_comp(c) for c in componentes_no_ar(oid, dados["periodo"]["inicio"], regs)]
    reg["anuncios_no_ar"] = sorted({f"{v['anuncio']}→{v['destino']}" for v in veiculacoes_no_ar(oid, dados["periodo"]["inicio"], regs)})
    return gravar(oid, reg)


# ---------------------------------------------------------------- leitura humana
def fmt_num(v, moeda=""):
    if v is None:
        return "sem dado"
    if isinstance(v, float):
        n = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        return f"{moeda} {n}".strip()
    return str(v)


def linhas_registro(r, regs, oid):
    t = r["tipo"]
    cab = f"### {r['id']} · {data_de(r)} · {ROTULO_TIPO.get(t, t)}: {r.get('titulo', '')}"
    out = [f'<a id="{r["id"].lower()}"></a>', cab, ""]
    meta = [x for x in [r.get("mercado"), r.get("canal"), r.get("destino") and r["destino"] != r.get("canal") and r["destino"],
                        r.get("origem") and f"origem: {r['origem']}"] if x]
    if meta:
        out.append("- " + " · ".join(meta))
    per = r.get("periodo") or {}
    if per.get("inicio") and (per.get("fim") or per["inicio"] != data_de(r)):
        out.append(f"- Período afetado: {per['inicio']} a {per.get('fim') or 'em aberto'}")
    campos = [("motivo", "Por quê"), ("mudou", "O que mudou"), ("comparavel", "O que ficou comparável"), ("hipotese", "Hipótese"),
              ("sintoma", "Sintoma"), ("evidencia", "Evidência na época"), ("decisao", "Decisão"), ("resultado", "Resultado"),
              ("reaproveitar", "O que reaproveitar"), ("contexto", "Em que contexto vale"), ("observar", "O que observar"),
              ("esforco", "Esforço"), ("verba", "Verba"), ("origem_aprendizado", "Veio de")]
    for k, rot in campos:
        if r.get(k):
            out.append(f"- {rot}: {r[k]}")
    if t == "erro":
        out.append(f"- Causa: {r.get('causa_atual') or r.get('causa') or 'em investigação'} "
                   f"({r.get('causa_status_atual') or r.get('causa_status') or 'investigando'})")
        out.append(f"- Correção: {r.get('correcao_atual') or r.get('correcao') or 'ainda não'}")
        out.append(f"- Verificação depois: {r.get('verificacao_atual') or r.get('verificacao') or 'ainda não'}")
        out.append(f"- Como reconhecer se voltar: {r.get('reconhecer_atual') or r.get('reconhecer') or 'a descrever'}")
        out.append(f"- Situação: **{status_erro(r)}**")
    if r.get("categoria"):
        out.append(f"- Tipo de leitura: {CATEGORIAS.get(r['categoria'], r['categoria'])}")
    if r.get("condicoes"):
        out.append("- Condições: " + ", ".join(f"{k}={v}" for k, v in r["condicoes"].items()))
    if r.get("limitacoes"):
        out.append("- Limitações: " + "; ".join(r["limitacoes"]))
    if r.get("metricas"):
        out.append("- Métricas: " + ", ".join(f"{k} {v}" for k, v in r["metricas"].items()))
    if t == "componente":
        out.append(f"- No ar: {r['desde']} a {r.get('ate') or 'hoje'}" + (f" · {r['descricao']}" if r.get("descricao") else ""))
        if r.get("elementos"):
            out.append("- Elementos: " + "; ".join(f"{k}: {v}" for k, v in r["elementos"].items()))
        if r.get("arquivo"):
            out.append(f"- Arquivo: `{r['arquivo']}`")
    if t == "veiculacao":
        out.append(f"- Anúncio {r['anuncio']}" + (f" (id {r['anuncio_id']})" if r.get("anuncio_id") else "")
                   + f" · arquivo `{r.get('arquivo', '')}` · copy {r.get('copy', '')} · destino {r['destino']}"
                   + (f" {r['destino_versao']}" if r.get("destino_versao") else "") + (f" · plano {r['plano']}" if r.get("plano") else ""))
        out.append(f"- No ar: {r['desde']} a {r.get('ate') or 'hoje'}")
        c = r.get("criativo") or {}
        if c:
            out.append("- No vídeo: " + "; ".join(f"{k.replace('_', ' ')}: {v}" for k, v in c.items()))
    if t == "leitura":
        moeda = r.get("moeda", "")
        out.append(f"- Moeda {moeda} · janela de confirmação {r.get('janela_confirmacao_h') or 'não informada'} h"
                   + (" · cobertura: " + ", ".join(f"{k} {v}" for k, v in r["cobertura"].items()) if r.get("cobertura") else ""))
        for i in r.get("itens", []):
            out.append(f"  - {i['item']}: {fmt_num(i.get('entradas'))} {i.get('definicao_entrada', '')}, "
                       f"{fmt_num(i.get('compradores'))} compradores, custo por comprador {fmt_num(i.get('custo_comprador'), moeda)}, "
                       f"margem por 100 {fmt_num(i.get('margem_100'), moeda)} → sugerido **{i.get('decisao_sugerida')}** "
                       f"({CATEGORIAS.get(i.get('categoria'), i.get('categoria'))}: {i.get('categoria_motivo')})")
        for g in r.get("gargalos", []):
            out.append(f"  - gargalo: {descrever_gargalo(g)}")
        if r.get("vendas_sem_anuncio"):
            s = r["vendas_sem_anuncio"]
            out.append(f"  - sem anúncio identificado: {s.get('compradores')} compradores ({s.get('origem', '')}), só no total da oferta")
    if r.get("no_ar") or r.get("anuncios_no_ar"):
        out.append(("- No ar antes da mudança: " if t in ("mudanca", "rodada", "teste") else "- No ar naquela data: ") + ", ".join((r.get("no_ar") or []) + (r.get("anuncios_no_ar") or [])))
    sim = simultaneas(oid, r, regs) if t in ("mudanca", "leitura", "teste", "erro", "decisao") else []
    if sim:
        out.append("- Outras mudanças no mesmo período: " + "; ".join(sim))
    if r.get("refs"):
        out.append("- Arquivos: " + ", ".join(f"`{x}`" for x in r["refs"]))
    if r.get("ref"):
        out.append(f"- Sobre: [{r['ref']}](#{r['ref'].lower()})")
    for d in r.get("decisoes", []):
        out.append(f"- Decisão {d['id']} ({data_de(d)}): {d['decisao']}" + (f" · motivo: {d['motivo']}" if d.get("motivo") else ""))
    for u in r.get("atualizacoes", []):
        txt = "; ".join(f"{k.replace('_', ' ')}: {u[k]}" for k in ("causa", "causa_status", "correcao", "verificacao", "status", "nota") if u.get(k))
        out.append(f"- Atualização {u['id']} ({u['data']}): {txt}")
    for rl in r.get("releituras", []):
        out.append(f"- **Nova leitura {rl['id']} ({rl['data']})**: {rl['leitura']}"
                   + (f" ({CATEGORIAS.get(rl.get('categoria'), rl.get('categoria'))})" if rl.get("categoria") else "")
                   + f". Por que a original parecia razoável: {rl['por_que_parecia_razoavel']}")
    return out + [""]


def descrever_gargalo(g):
    if g["tipo"] == "vsl-demonstracao":
        return (f"{g['item']}: {g['chegaram']} de {g['de']} {g['denominador']} chegaram à primeira demonstração "
                f"({round(100 * g['chegaram'] / g['de'])}%) em {g['segundo'] // 60}:{g['segundo'] % 60:02d}")
    if g["tipo"] == "secao-pouco-vista":
        return (f"{g['item']}: seção \"{g.get('secao')}\" vista por {g['chegaram']} de {g['de']} {g['denominador']} "
                f"({round(100 * g['chegaram'] / g['de'])}%)")
    if g["tipo"] == "checkout-plano-errado":
        return f"{g['item']}: botão {g['botao']} abre o checkout do {g['abriu']}"
    return json.dumps(g, ensure_ascii=False)


def gerar_md(oid):
    regs = _ler_aplicado(oid)
    base = consolidado(oid)
    for r in regs:
        if r["id"] in base and r.get("ate"):
            base[r["id"]]["ate"] = r["ate"]
    i = info(oid)
    linhas = [f"# Aprendizado: {i['nome']}", "",
              "> Gerado por `ferramentas/aprendizado.py` a partir de `historico.jsonl` (só acrescenta; nada é apagado). "
              "Método: `referencias/aprendizado.md`.", ""]
    if i["exemplo"]:
        linhas += ["> **EXEMPLO IDENTIFICADO.** Dados fictícios pra validar o fluxo. Não sustenta nenhuma conclusão comercial.", ""]
    erros = [r for r in base.values() if r["tipo"] == "erro" and not status_erro(r).startswith("verificado")]
    reap = [r for r in base.values() if r["tipo"] == "aprendizado"]
    lim = [r for r in base.values() if r["tipo"] == "limitacao"]
    dec = [r for r in base.values() if r["tipo"] == "decisao"][-5:]
    linhas += ["## Resumo", ""]
    linhas += [f"- Erro {status_erro(r)}: [{r['id']}](#{r['id'].lower()}) {r.get('titulo', '')}" for r in erros] or ["- Nenhum erro aberto"]
    linhas += [f"- Reaproveitar: [{r['id']}](#{r['id'].lower()}) {r.get('reaproveitar') or r.get('titulo', '')}"
               + (f" (vale em: {r['contexto']})" if r.get("contexto") else "") for r in reap]
    linhas += [f"- Limitação: [{r['id']}](#{r['id'].lower()}) {r.get('titulo', '')}" for r in lim]
    linhas += [f"- Decisão [{r['id']}](#{r['id'].lower()}) ({data_de(r)}): {r.get('decisao', '')}" for r in dec]
    linhas += ["", "## No ar agora", ""]
    comps = componentes_no_ar(oid, regs=regs)
    linhas += [f"- {rotulo_comp(c)} desde {c['desde']}" + (f" · {c['descricao']}" if c.get("descricao") else "") for c in comps] or \
              ["- nenhuma versão registrada (registre com `aprendizado.py componente`)"]
    linhas += [f"- anúncio {v['anuncio']} → {v['destino']}" + (f" {v['destino_versao']}" if v.get("destino_versao") else "")
               + f" (arquivo `{v.get('arquivo', '')}`)" for v in veiculacoes_no_ar(oid, regs=regs)]
    linhas += ["", "## Histórico (mais antigo primeiro)", ""]
    for r in sorted(base.values(), key=lambda r: (data_de(r), r["id"])):
        linhas += linhas_registro(r, regs, oid)
    pasta_apr(oid).mkdir(parents=True, exist_ok=True)
    (pasta_apr(oid) / "APRENDIZADO.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def resumo(oid):
    """Pro OFERTA.md e o escritório."""
    if not arq_hist(oid).exists():
        return None
    base = consolidado(oid)
    principais = [r for r in base.values() if r["tipo"] not in ("componente", "veiculacao")]
    erros = [r for r in base.values() if r["tipo"] == "erro" and not status_erro(r).startswith("verificado")]
    ult = sorted(principais, key=lambda r: (data_de(r), r["id"]))[-5:]
    return {"registros": len(principais), "erros_abertos": len(erros),
            "erros": [f"{r['id']} {r.get('titulo', '')} ({status_erro(r)})" for r in erros],
            "ultimos": [f"{data_de(r)} {r['id']} {ROTULO_TIPO.get(r['tipo'], r['tipo']).lower()}: {r.get('titulo', '')}" for r in ult],
            "no_ar": [rotulo_comp(c) for c in componentes_no_ar(oid, regs=_ler_aplicado(oid))],
            "reaproveitar": [r.get("reaproveitar") or r.get("titulo", "") for r in base.values() if r["tipo"] == "aprendizado"]}


def secao_oferta_md(oid):
    r = resumo(oid)
    out = ["## Aprendizado (testes, mudanças, erros e decisões)", ""]
    if not r:
        return out + ["- Nada registrado ainda. Mudou algo, deu erro ou leu resultado? `python ferramentas/aprendizado.py registrar "
                      f"{oid} --tipo mudanca|erro|... --titulo \"...\"` (ver `/aprendizado`).", ""]
    out.append(f"- {r['registros']} registros em `14-aprendizado/APRENDIZADO.md` · erros abertos: {r['erros_abertos']}")
    out += [f"- Erro: {e}" for e in r["erros"]]
    if r["no_ar"]:
        out.append("- No ar agora: " + ", ".join(r["no_ar"]))
    out += [f"- Reaproveitar: {x}" for x in r["reaproveitar"][-3:]]
    out += [f"- {x}" for x in r["ultimos"]]
    return out + [""]


# ---------------------------------------------------------------- consultas
def cmd_gerar(a):
    oid = resolver(a.oferta)
    gerar_md(oid)
    print(pasta_apr(oid) / "APRENDIZADO.md")


def cmd_historico(a):
    oid = resolver(a.oferta)
    regs = _ler_aplicado(oid)
    base = consolidado(oid)
    lista = sorted(base.values(), key=lambda r: (data_de(r), r["id"]))
    corte = None
    if a.desde_rodada:
        rod = [r for r in lista if r["tipo"] == "rodada"] or [r for r in lista if r["tipo"] == "leitura"]
        if rod:
            corte = rod[-1]
            print(f"Última rodada: {corte['id']} {data_de(corte)} {corte.get('titulo', '')}\n")
            lista = [r for r in lista if (data_de(r), r["id"]) > (data_de(corte), corte["id"])]
        else:
            print("Nenhuma rodada nem leitura registrada: mostrando tudo.\n")
    if a.tipo:
        lista = [r for r in lista if r["tipo"] == a.tipo]
    if a.anuncio:
        lista = [r for r in lista if a.anuncio in (r.get("anuncios") or []) or r.get("anuncio") == a.anuncio
                 or any(a.anuncio == i.get("item") for i in r.get("itens", []))]
    if not lista:
        print("nada registrado nesse recorte")
        return
    for r in lista:
        print("\n".join(l for l in linhas_registro(r, regs, oid) if not l.startswith("<a id")))


def cmd_ver(a):
    oid = resolver(a.oferta)
    base = consolidado(oid)
    if a.rid not in base:
        raise SystemExit(f"{a.rid} não existe em {oid}")
    print("\n".join(l for l in linhas_registro(base[a.rid], _ler_aplicado(oid), oid) if not l.startswith("<a id")))


def cmd_no_ar(a):
    oid = resolver(a.oferta)
    quando = a.data or hoje()
    regs = _ler_aplicado(oid)
    comps = componentes_no_ar(oid, quando, regs)
    veic = veiculacoes_no_ar(oid, quando, regs)
    print(f"No ar em {quando} ({oid}):")
    for c in comps:
        print(f"- {rotulo_comp(c)} (desde {c['desde']}{', até ' + c['ate'] if c.get('ate') else ''})"
              + (f": {c['descricao']}" if c.get("descricao") else ""))
        for k, v in (c.get("elementos") or {}).items():
            print(f"    {k}: {v}")
    for v in veic:
        print(f"- anúncio {v['anuncio']} → {v['destino']} {v.get('destino_versao') or ''} arquivo {v.get('arquivo', '')}".rstrip()
              + versao_real(v, comps))
    if not comps and not veic:
        print("- nada registrado pra essa data (registre as versões publicadas com `componente` e os anúncios com `veiculacao`)")
    perto = [r for r in regs if r["tipo"] in ("mudanca", "erro") and abs((date.fromisoformat(data_de(r)[:10]) - date.fromisoformat(quando)).days) <= 3]
    if perto:
        print("Mudanças e erros a até 3 dias dessa data:")
        for r in perto:
            print(f"- {data_de(r)} {r['id']} {ROTULO_TIPO[r['tipo']].lower()}: {r.get('titulo', '')}")


def cmd_explicar(a):
    """Por que mexemos (ou abandonamos) num anúncio, e se o problema estava nele ou depois do clique."""
    oid = resolver(a.oferta)
    base = consolidado(oid)
    regs = _ler_aplicado(oid)
    an = a.anuncio
    print(f"{an} em {oid}")
    try:
        import metricas
        if any(an.lower() in (l.get("anuncio_nome") or "").lower() or an == l.get("anuncio_id")
               for l in metricas.linhas_meta(oid)):
            print(f"  (dia a dia desde o primeiro dia: python ferramentas/metricas.py historia \"{an}\")")
    except Exception:
        pass
    for v in [r for r in regs if r["tipo"] == "veiculacao" and r["anuncio"] == an]:
        c = v.get("criativo") or {}
        print(f"- {v['desde']} a {v.get('ate') or 'hoje'}: → {v['destino']} {v.get('destino_versao') or ''}".rstrip()
              + (f" · promessa: {c['promessa']}" if c.get("promessa") else "") + (f" · primeira frase: \"{c['primeira_frase']}\"" if c.get("primeira_frase") else ""))
    for r in sorted([r for r in base.values() if r["tipo"] == "leitura"], key=lambda r: data_de(r)):
        itens = [i for i in r.get("itens", []) if i.get("custo_entrada") is not None]
        meu = next((i for i in r.get("itens", []) if i["item"].split(" ")[0] == an), None)
        if not meu:
            continue
        moeda = r.get("moeda", "")
        outros = [i for i in itens if i is not meu]
        print(f"\nLeitura {r['id']} ({r['periodo']['inicio']} a {r['periodo']['fim']}): {fmt_num(meu.get('entradas'))} {meu.get('definicao_entrada', '')}, "
              f"custo por entrada {fmt_num(meu.get('custo_entrada'), moeda)}, conversão {str(round(100 * meu['conversao'], 1)).replace('.', ',') + '%' if meu.get('conversao') is not None else 'sem dado'}, "
              f"custo por comprador {fmt_num(meu.get('custo_comprador'), moeda)} ({CATEGORIAS.get(meu.get('categoria'), meu.get('categoria'))})")
        if outros and meu.get("custo_entrada") is not None and meu.get("conversao") is not None:
            ce = sorted(i["custo_entrada"] for i in itens)[len(itens) // 2]
            cv = [i["conversao"] for i in outros if i.get("conversao") is not None]
            if meu["custo_entrada"] <= ce and cv and meu["conversao"] < 0.6 * min(cv):
                print("  → o anúncio trouxe entradas baratas e converteu menos que os outros: a perda está depois do clique "
                      "(flow, página, pagamento ou medição), não no gancho")
            elif meu["custo_entrada"] > ce:
                print("  → entrada mais cara que a dos outros: o problema começa no anúncio (gancho, público ou criativo)")
        for d in r.get("decisoes", []):
            print(f"  decisão {d['id']} ({data_de(d)}): {d['decisao']} · motivo: {d.get('motivo', '')}")
        for rl in r.get("releituras", []):
            print(f"  nova leitura {rl['id']} ({rl['data']}): {rl['leitura']} · por que a original parecia razoável: {rl['por_que_parecia_razoavel']}")
    errs = [r for r in base.values() if r["tipo"] == "erro" and (an in (r.get("anuncios") or []) or an in texto_reg(r))]
    for e in errs:
        print(f"\nErro {e['id']} ({data_de(e)}) {status_erro(e)}: {e.get('titulo')} · causa: {e.get('causa_atual') or e.get('causa') or 'em investigação'}")
    mud = [r for r in base.values() if r["tipo"] in ("mudanca", "aprendizado") and an in texto_reg(r) + " ".join(r.get("anuncios") or [])]
    for m in sorted(mud, key=data_de):
        print(f"{'Mudança' if m['tipo'] == 'mudanca' else 'Aprendizado'} {m['id']} ({data_de(m)}): {m.get('titulo')}"
              + (f" · {m['reaproveitar']}" if m.get("reaproveitar") else ""))


def versao_real(v, comps):
    """O anúncio foi registrado apontando pra uma versão; diz se naquela data a versão no ar era outra."""
    m = re.match(r"^(\w+)\s+([^=]+)=(\S+)$", v.get("destino_versao") or "")
    if not m:
        return ""
    tipo, chave, ver = m.groups()
    atual = next((c for c in comps if c["componente"] == tipo and c["chave"] == chave), None)
    if atual and atual["versao"] != ver:
        return f" (registrado com {ver}; naquela data a {tipo} {chave} no ar era a {atual['versao']})"
    return ""


def texto_reg(r):
    campos = ["titulo", "mudou", "motivo", "sintoma", "causa", "causa_atual", "correcao", "correcao_atual", "reconhecer",
              "reconhecer_atual", "decisao", "reaproveitar", "contexto", "hipotese", "evidencia"]
    return " ".join(str(r.get(k, "")) for k in campos) + " " + " ".join(r.get("limitacoes") or [])


def pontuar(consulta, r):
    q = palavras(consulta)
    t = palavras(texto_reg(r))
    comum = q & t
    return len(comum), comum


def cmd_buscar(a):
    achou = 0
    for oid in todas_ofertas(a.exemplos):
        base = consolidado(oid)
        for r in sorted(base.values(), key=lambda r: data_de(r)):
            if r["tipo"] in ("componente", "veiculacao"):
                continue
            if a.tipo and r["tipo"] != a.tipo:
                continue
            if a.canal and r.get("canal") != a.canal:
                continue
            p, comum = pontuar(a.consulta, r)
            if p >= max(1, min(2, len(palavras(a.consulta)) // 2)):
                achou += 1
                extra = f" [{status_erro(r)}]" if r["tipo"] == "erro" else ""
                print(f"- {oid} {r['id']} {data_de(r)} {ROTULO_TIPO.get(r['tipo'], r['tipo'])}{extra}: {r.get('titulo', '')}"
                      + (" (EXEMPLO)" if r.get("exemplo") else ""))
                for k in ("sintoma", "causa", "correcao", "verificacao", "reconhecer", "decisao", "reaproveitar", "contexto"):
                    v = r.get(k + "_atual") or r.get(k)
                    if v:
                        print(f"    {k}: {v}")
                if r.get("condicoes"):
                    print("    condições: " + ", ".join(f"{k}={v}" for k, v in r["condicoes"].items()))
                print(f"    registro: ofertas/{oid}/14-aprendizado/APRENDIZADO.md#{r['id'].lower()}")
    if not achou:
        print("nada parecido no histórico das ofertas" + ("" if a.exemplos else " (exemplos fora; --exemplos inclui)"))


def checar(oid, plano, exemplos=False, ignorar=frozenset()):
    """Erros e decisões negativas parecidos com o plano, com as condições comparadas com a oferta de agora."""
    ctx = contexto_atual(oid)
    avisos = []
    for outra in todas_ofertas(exemplos or info(oid)["exemplo"]):
        if info(outra)["exemplo"] and not (exemplos or info(oid)["exemplo"]):
            continue
        for r in consolidado(outra).values():
            if (outra, r["id"]) in ignorar:
                continue
            negativo = r["tipo"] in ("erro", "limitacao") or (r["tipo"] in ("decisao", "mudanca", "teste")
                                                               and sem_acento(r.get("resultado", "")) in ("pior", "negativo", "abandonado"))
            if not negativo:
                continue
            p, comum = pontuar(plano, r)
            if p < (2 if (r["tipo"] in ("erro", "limitacao") or outra == oid) else 3):
                continue
            c_r = (r.get("condicoes") or {}).get("canal") or r.get("canal")
            if c_r and ctx.get("canal") and c_r not in ctx["canal"]:
                continue  # erro de outro canal: não é o mesmo risco
            conds = []
            for k, v in (r.get("condicoes") or {}).items():
                atual = ctx.get(k)
                estado = ("não sei hoje" if not atual else "vale de novo" if sem_acento(v) in {sem_acento(x) for x in atual}
                          else f"hoje é {', '.join(sorted(atual))}")
                conds.append(f"{k}={v} ({estado})")
            txt = (f"{outra} {r['id']} ({data_de(r)}) {ROTULO_TIPO.get(r['tipo'], r['tipo']).lower()}"
                   + (f" [{status_erro(r)}]" if r["tipo"] == "erro" else "") + f": {r.get('titulo', '')}")
            if r.get("causa_atual") or r.get("causa"):
                txt += f" · causa: {r.get('causa_atual') or r.get('causa')}"
            if r.get("correcao_atual") or r.get("correcao"):
                txt += f" · como resolvemos: {r.get('correcao_atual') or r.get('correcao')}"
            txt += " · condições: " + ("; ".join(conds) if conds else "não registradas (confira à mão)")
            txt += f" · ofertas/{outra}/14-aprendizado/APRENDIZADO.md#{r['id'].lower()}"
            avisos.append((p, txt))
    return [t for _p, t in sorted(avisos, key=lambda x: -x[0])]


def cmd_checar(a):
    oid = resolver(a.oferta)
    avisos = checar(oid, a.plano, a.exemplos)
    if not avisos:
        print("nada parecido deu errado antes no histórico" + ("" if a.exemplos else " (exemplos fora)"))
        return
    print(f"Antes de fazer \"{a.plano}\" em {oid}, já aconteceu:")
    for x in avisos[:5]:
        print("- " + x)


def cmd_vsl(a):
    oid = resolver(a.oferta)
    quando = a.data or hoje()
    regs = _ler_aplicado(oid)
    vsls = [c for c in componentes_no_ar(oid, quando, regs) if c["componente"] == "vsl"]
    if not vsls:
        print(f"nenhuma VSL registrada no ar em {quando} (registre com `componente --tipo vsl --elemento primeira_demonstracao=74 ...`)")
        return
    leituras = [r for r in regs if r["tipo"] == "leitura" and any(g["tipo"] == "vsl-demonstracao" for g in r.get("gargalos", []))]
    for c in vsls:
        el = c.get("elementos") or {}
        print(f"VSL {c['chave']} {c['versao']} (no ar de {c['desde']} a {c.get('ate') or 'hoje'}):")
        for k in ("abertura", "primeira_demonstracao", "oferta", "preco", "cta"):
            if el.get(k) not in (None, ""):
                seg = int(float(el[k]))
                print(f"  {k.replace('_', ' ')}: {seg // 60}:{seg % 60:02d}")
        if el.get("o_que_aparece"):
            print(f"  o que aparece na demonstração: {el['o_que_aparece']}")
        if el.get("abertura_fala"):
            print(f"  primeira fala da VSL: \"{el['abertura_fala']}\"")
        dessa = [r for r in leituras if c["desde"] <= r["periodo"]["inicio"] and (not c.get("ate") or r["periodo"]["fim"] < c["ate"])]
        if not dessa:
            print("  nenhuma leitura com dados do player nesta versão: não dá pra dizer quantos chegaram")
        for r in dessa:
            for g in r["gargalos"]:
                if g["tipo"] == "vsl-demonstracao":
                    print(f"  leitura {r['id']} ({r['periodo']['inicio']} a {r['periodo']['fim']}): " + descrever_gargalo(g)
                          + (f"; {g['visitas']} visitas, então {round(100 * g['chegaram'] / g['visitas'])}% das visitas" if g.get("visitas") else "")
                          + ". O denominador principal é quem deu play, não as visitas.")
        anuncios = [v for v in veiculacoes_no_ar(oid, quando, regs) if v["destino"] == "vsl"]
        for v in anuncios:
            cr = v.get("criativo") or {}
            print(f"  anúncio {v['anuncio']}: primeira frase \"{cr.get('primeira_frase', '?')}\" · promessa: {cr.get('promessa', '?')}"
                  + (f" · continuidade com a abertura da VSL: confira se \"{el['abertura_fala']}\" segue a mesma ideia" if el.get("abertura_fala") else ""))


def cmd_objecoes(a):
    oid = resolver(a.oferta)
    arq = oferta.pasta(oid) / "04-gps" / "objecoes.jsonl"
    if not arq.exists():
        print(f"sem {arq.relative_to(oferta.pasta_ofertas().parent)}: o GPS registra as dúvidas por conversa ali (ver agente gps-da-oferta)")
        return
    import gps_contagem
    linhas = [json.loads(l) for l in arq.read_text(encoding="utf-8").splitlines() if l.strip()]
    sys.stdout.write(gps_contagem.relatorio_objecoes(gps_contagem.contar_objecoes(linhas, etapa=a.etapa)))


def cmd_transferir(a):
    ctx = {"x1": "X1 (WhatsApp: conversa, prévia ou envia antes, Pix/SPEI/OXXO manual)",
           "direct": "Direct (página TSL ou VSL, checkout, cartão/Pix automático)"}
    print(f"Aprendizados do {ctx[a.de]} que merecem ser considerados no {ctx[a.para]}:\n")
    achou = False
    for oid in todas_ofertas(a.exemplos):
        for r in consolidado(oid).values():
            if r["tipo"] != "aprendizado" or r.get("canal") != a.de:
                continue
            achou = True
            print(f"- {oid} {r['id']}: {r.get('reaproveitar') or r.get('titulo')}" + (" (EXEMPLO)" if r.get("exemplo") else ""))
            if r.get("contexto"):
                print(f"    valeu em: {r['contexto']}")
            usado = [f"{o2} {x['id']}" for o2 in todas_ofertas(a.exemplos) for x in consolidado(o2).values()
                     if x.get("origem_aprendizado") == f"{oid}#{r['id']}"]
            print("    já levado para: " + (", ".join(usado) if usado else "ainda não testado em outro contexto"))
            print(f"    registro: ofertas/{oid}/14-aprendizado/APRENDIZADO.md#{r['id'].lower()}")
    if not achou:
        print("- nenhum aprendizado registrado nesse canal ainda" + ("" if a.exemplos else " (exemplos fora; --exemplos inclui)"))
    print("\nO que muda entre os contextos (ver referencias/aprendizado.md > Transferir entre canais):")
    for linha in DIFERENCAS:
        print(f"- {linha}")


DIFERENCAS = [
    "Unidade de entrada: conversa no X1, visita no Direct. Taxas por 100 não se comparam entre canais; custo por comprador e margem após mídia por comprador sim.",
    "Prova: no X1 a prévia ou o envio antes acontece na conversa; no Direct a amostra precisa estar visível na página (no celular) ou na VSL.",
    "Objeção: no X1 a dúvida aparece escrita na conversa; no Direct quase sempre só vemos a etapa onde a pessoa parou, que é hipótese, não objeção.",
    "Pagamento: no X1 instrução, comprovante e confirmação são etapas separadas (OXXO demora); no Direct checkout carregado, pagamento iniciado e compra aprovada.",
    "Preço: contribuição variável e negociação existem no X1; no Direct os planos e o checkout de cada botão são fixos.",
]


def leituras_do_ultimo_periodo(oid):
    ls = [r for r in ler(oid) if r["tipo"] == "leitura"]
    if not ls:
        return []
    ult = max(r["periodo"]["fim"] for r in ls)
    return [r for r in ls if r["periodo"]["fim"] == ult]


def cmd_comparar(a):
    ofertas_ = [resolver(x) for x in a.ofertas]
    print("| Oferta | Canal/destino | Período | Moeda | Compradores atribuídos | Gasto | Custo por comprador | Margem após mídia por comprador | Entrada (só diagnóstico do canal) | Cobertura |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    vistos = set()
    for oid, r in [(o, r) for o in ofertas_ for r in (leituras_do_ultimo_periodo(o) or [None])]:
        if not r:
            print(f"| {oid} | sem leitura registrada | | | | | | | | |")
            continue
        comp = sum(i.get("compradores") or 0 for i in r["itens"])
        gasto = sum(i.get("gasto") or 0 for i in r["itens"])
        margens = [i.get("margem") for i in r["itens"]]
        marg = sum(margens) if all(m is not None for m in margens) else None
        ent = sum(i.get("entradas") or 0 for i in r["itens"])
        defs = {i.get("definicao_entrada") for i in r["itens"]}
        sem = (r.get("vendas_sem_anuncio") or {}).get("compradores") or 0
        cob = f"{round(100 * comp / (comp + sem))}% atribuídos" if comp + sem else "sem compradores"
        moeda = r.get("moeda", "")
        vistos.add((moeda, r.get("mercado"), json.dumps(r.get("periodo")), r.get("janela_confirmacao_h")))
        print(f"| {oid}{' (EXEMPLO)' if info(oid)['exemplo'] else ''} | {r.get('canal')}/{r.get('destino')} | "
              f"{r['periodo']['inicio']} a {r['periodo']['fim']} | {moeda} | {comp} | {fmt_num(gasto, moeda)} | "
              f"{fmt_num(gasto / comp, moeda) if comp else 'sem base'} | {fmt_num(marg / comp, moeda) if (marg is not None and comp) else 'incompleta'} | "
              f"{ent} {' / '.join(sorted(d for d in defs if d))} | {cob} |")
    if len({v[0] for v in vistos}) > 1 or len({v[1] for v in vistos}) > 1:
        print("\nAtenção: moedas ou mercados diferentes. Não compare os valores diretamente.")
    if len({v[2] for v in vistos}) > 1 or len({v[3] for v in vistos}) > 1:
        print("\nAtenção: períodos ou janelas de confirmação diferentes. Compare com cuidado (ou leia o mesmo período).")
    print("\nCompare X1 e Direct por custo por comprador e margem após mídia por comprador, com volume e cobertura. "
          "\"Por 100 conversas\" e \"por 100 visitas\" medem etapas diferentes da jornada: servem pra diagnosticar cada canal.")


# ---------------------------------------------------------------- próximos passos (CEO)
def candidatos(oid):
    base = consolidado(oid)
    out = []
    link = lambda r: f"ofertas/{oid}/14-aprendizado/APRENDIZADO.md#{r['id'].lower()}"
    for r in base.values():
        canal = f"{r.get('canal') or ''}{'/' + r['destino'] if r.get('destino') and r.get('destino') != r.get('canal') else ''}"
        if r["tipo"] == "erro" and not status_erro(r).startswith("verificado"):
            confirmada = (r.get("causa_status_atual") or r.get("causa_status")) == "confirmada"
            if status_erro(r).startswith("corrigido"):
                acao = f"verificar a correção ({r.get('correcao_atual') or r.get('correcao')}) no caminho real, no celular"
                prio = 2
            elif confirmada:
                corr = r.get("correcao_atual") or r.get("correcao")
                acao = f"corrigir: {corr}" if corr else f"corrigir a causa antes de seguir: {r.get('causa_atual') or r.get('causa')}"
                prio = 1
            else:
                acao = "recuperar a informação que falta pra confirmar a causa antes de mexer em criativo ou copy"
                prio = 2
            out.append({"prio": prio, "tipo": "corrigir um erro" if confirmada else "recuperar uma informação",
                        "oferta": oid, "canal": canal, "evidencia": f"{r['id']} {r.get('titulo', '')}", "link": link(r),
                        "acao": acao, "observar": r.get("reconhecer_atual") or r.get("reconhecer") or "o sintoma sumir na próxima leitura",
                        "esforco": r.get("esforco") or "baixo (ajuste de configuração)", "verba": r.get("verba") or "nenhuma",
                        "busca": r.get("titulo", ""), "data": data_de(r)})
    leituras = sorted([r for r in base.values() if r["tipo"] == "leitura"], key=lambda r: data_de(r))
    if leituras:
        r = leituras[-1]
        canal = f"{r.get('canal')}/{r.get('destino')}" if r.get("destino") and r.get("destino") != r.get("canal") else r.get("canal", "")
        med = [i for i in r.get("itens", []) if i.get("categoria") in ("medicao", "pagamento-pendente")]
        if med:
            out.append({"prio": 1, "tipo": "corrigir a medição", "oferta": oid, "canal": canal,
                        "evidencia": f"{r['id']}: " + "; ".join(f"{i['item']} ({i['categoria_motivo']})" for i in med[:3]), "link": link(r),
                        "acao": "fechar o vínculo entre anúncio e pagamento (UTM, etiqueta na Leona, janela do OXXO) antes de concluir que o criativo trouxe público ruim",
                        "observar": "compradores com anúncio identificado na próxima leitura", "esforco": "baixo", "verba": "nenhuma",
                        "busca": "atribuição pagamento", "data": data_de(r)})
        for g in r.get("gargalos", []):
            if g["tipo"] == "checkout-plano-errado":
                continue
            frac = g["chegaram"] / g["de"] if g.get("de") else 1
            if frac >= 0.4:
                continue
            if g["tipo"] == "vsl-demonstracao":
                acao = (f"recuperar o trecho até {g['segundo'] // 60}:{g['segundo'] % 60:02d}, a promessa do anúncio e o histórico de edições "
                        "e conferir o que aparece e o que é dito ali; testar adiantar a demonstração antes de regravar a VSL inteira")
                busca = "demonstração cedo vsl"
            else:
                acao = (f"a seção \"{g.get('secao')}\" é vista por poucos: hipótese de visibilidade. Testar a amostra real mais cedo "
                        "na página (primeira tela no celular), mantendo copy e preço iguais")
                busca = "amostra do produto na página"
            out.append({"prio": 3, "tipo": "testar uma hipótese", "oferta": oid, "canal": canal,
                        "evidencia": f"{r['id']}: " + descrever_gargalo(g), "link": link(r), "acao": acao,
                        "observar": f"a fração que chega lá ({g['denominador']}) e a conversão em comprador por {('visita' if g['denominador'] == 'visitas' else 'play')}",
                        "esforco": "médio (edição/página)", "verba": "a do teste padrão (nº de variações × ticket × 3 dias)",
                        "busca": busca, "data": data_de(r)})
    try:  # métricas diárias: dado atrasado ou sincronização falhando vira "recuperar uma informação"
        import metricas
        st = metricas.resumo_status(oid)
        if st and (st.get("falha") or st.get("dias_pendentes", 0) > 1):
            out.append({"prio": 2, "tipo": "recuperar uma informação", "oferta": oid, "canal": info(oid)["canal"],
                        "evidencia": f"métricas diárias: {st['dias_pendentes']} dia(s) sem dado"
                        + (f"; última tentativa falhou: {st['falha'][:80]}" if st.get("falha") else ""),
                        "link": "python ferramentas/metricas.py status --oferta " + oid,
                        "acao": "sincronizar a Meta (token ou exportação CSV em entrada/meta/) e as vendas antes de decidir verba",
                        "observar": "status sem dias pendentes", "esforco": "baixo", "verba": "nenhuma", "busca": "", "data": hoje()})
    except Exception:
        pass
    for r in base.values():
        if r["tipo"] == "aprendizado" and r.get("reaproveitar"):
            canal = f"{r.get('canal') or ''}{'/' + r['destino'] if r.get('destino') and r.get('destino') != r.get('canal') else ''}"
            out.append({"prio": 4, "tipo": "repetir o que funcionou", "oferta": oid, "canal": canal,
                        "evidencia": f"{r['id']} {r.get('titulo', '')}", "link": link(r),
                        "acao": f"levar para a próxima rodada: {r['reaproveitar']}" + (f" (vale em: {r['contexto']})" if r.get("contexto") else ""),
                        "observar": r.get("observar") or "se o resultado se repete no novo contexto",
                        "esforco": r.get("esforco") or "baixo", "verba": r.get("verba") or "a do teste padrão",
                        "busca": r.get("titulo", ""), "data": data_de(r)})
        if r["tipo"] == "teste" and not r.get("decisoes") and r.get("hipotese"):
            out.append({"prio": 5, "tipo": "testar uma hipótese", "oferta": oid, "canal": r.get("canal", ""),
                        "evidencia": f"{r['id']} {r.get('titulo', '')}", "link": link(r), "acao": f"testar: {r['hipotese']}",
                        "observar": r.get("observar") or "a decisão que o teste destrava", "esforco": r.get("esforco") or "sem base pra estimar",
                        "verba": r.get("verba") or "sem base pra estimar", "busca": r.get("hipotese", ""), "data": data_de(r)})
    return out


def referencia_externa(busca):
    try:
        import pesquisa
        res = pesquisa.buscar(busca, None, 1)
        if res:
            _p, _c, _ar, p, meta = res[0]
            return f"{meta.get('titulo')} → {p.relative_to(pesquisa.RAIZ)} (hipótese externa, não regra)"
    except Exception:
        return ""
    return ""


def cmd_proximos(a):
    alvo = [resolver(a.oferta)] if a.oferta else list(todas_ofertas(a.exemplos))
    cands = [c for oid in alvo for c in candidatos(oid)]
    vistos, escolhidos = set(), []
    for c in sorted(cands, key=lambda c: (c["prio"], -int(re.sub(r"\D", "", c["data"] or "")[:8] or 0))):
        k = (c["oferta"], c["acao"][:60])
        if k in vistos:
            continue
        vistos.add(k)
        escolhidos.append(c)
        if len(escolhidos) == 3:
            break
    if not escolhidos:
        print("Sem base no histórico pra recomendar um próximo passo. Registre a leitura do período (trafego.py --registrar) "
              "e o que mudou (aprendizado.py registrar) primeiro." + ("" if a.exemplos else " (exemplos fora)"))
        return
    for n, c in enumerate(escolhidos, 1):
        ex = " (EXEMPLO: valida o fluxo, não é decisão comercial)" if info(c["oferta"])["exemplo"] else ""
        print(f"{n}. {c['tipo'].capitalize()} · {c['oferta']} · {c['canal'] or 'canal não informado'}{ex}")
        print(f"   Evidência: {c['evidencia']} ({c['link']})")
        print(f"   Ação: {c['acao']}")
        print(f"   Observar depois: {c['observar']}")
        print(f"   Esforço: {c['esforco']} · verba: {c['verba']}")
        ref = referencia_externa(c["busca"])
        if ref:
            print(f"   Referência externa: {ref}")


# ---------------------------------------------------------------- linha de comando
def main(argv=None):
    try:
        sys.stdout.reconfigure(errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("componente"); s.add_argument("oferta"); s.add_argument("--tipo", required=True, choices=COMPONENTES)
    s.add_argument("--chave", required=True); s.add_argument("--versao"); s.add_argument("--desde"); s.add_argument("--ate")
    s.add_argument("--mercado", default=""); s.add_argument("--descricao"); s.add_argument("--arquivo")
    s.add_argument("--elemento", action="append"); s.add_argument("--parte", choices=oferta.ORDEM); s.add_argument("--motivo")
    s.add_argument("--origem"); s.set_defaults(f=cmd_componente)

    s = sp.add_parser("veiculacao"); s.add_argument("oferta"); s.add_argument("--anuncio", required=True); s.add_argument("--anuncio-id")
    s.add_argument("--arquivo"); s.add_argument("--copy"); s.add_argument("--destino", required=True, choices=["x1", "tsl", "vsl"])
    s.add_argument("--destino-versao"); s.add_argument("--plano"); s.add_argument("--desde"); s.add_argument("--ate")
    s.add_argument("--mercado"); s.add_argument("--primeiro-frame"); s.add_argument("--primeira-frase")
    s.add_argument("--demonstracao-s", type=float); s.add_argument("--promessa"); s.add_argument("--cta"); s.set_defaults(f=cmd_veiculacao)

    s = sp.add_parser("registrar"); s.add_argument("oferta")
    s.add_argument("--tipo", required=True, choices=["mudanca", "erro", "teste", "decisao", "aprendizado", "limitacao", "rodada"])
    s.add_argument("--titulo", required=True)
    for x in ("canal", "destino", "mercado", "data", "inicio", "fim", "motivo", "mudou", "comparavel", "evidencia", "metricas",
              "decisao", "sintoma", "causa", "correcao", "verificacao", "reconhecer", "reaproveitar", "contexto",
              "origem-aprendizado", "hipotese", "observar", "esforco", "verba", "resultado"):
        s.add_argument(f"--{x}")
    s.add_argument("--origem", choices=["rafael", "agencia"]); s.add_argument("--categoria", choices=list(CATEGORIAS))
    s.add_argument("--causa-status", choices=["confirmada", "investigando"])
    for x in ("limitacao", "anuncio", "ref", "condicao", "componente"):
        s.add_argument(f"--{x}", action="append")
    s.set_defaults(f=cmd_registrar)

    s = sp.add_parser("atualizar"); s.add_argument("oferta"); s.add_argument("rid")
    for x in ("causa", "correcao", "verificacao", "reconhecer", "nota", "data"):
        s.add_argument(f"--{x}")
    s.add_argument("--causa-status", choices=["confirmada", "investigando"])
    s.add_argument("--status", choices=["aberto", "corrigido", "verificado"]); s.set_defaults(f=cmd_atualizar)

    s = sp.add_parser("decidir"); s.add_argument("oferta"); s.add_argument("rid"); s.add_argument("--decisao", required=True)
    s.add_argument("--motivo", required=True); s.add_argument("--data"); s.add_argument("--limitacao", action="append")
    s.add_argument("--resultado"); s.set_defaults(f=cmd_decidir)

    s = sp.add_parser("releitura"); s.add_argument("oferta"); s.add_argument("rid"); s.add_argument("--leitura", required=True)
    s.add_argument("--categoria", choices=list(CATEGORIAS)); s.add_argument("--por-que-parecia-razoavel")
    s.add_argument("--evidencia"); s.add_argument("--data"); s.add_argument("--ref", action="append"); s.set_defaults(f=cmd_releitura)

    s = sp.add_parser("historico"); s.add_argument("oferta"); s.add_argument("--desde-rodada", action="store_true")
    s.add_argument("--tipo", choices=TIPOS); s.add_argument("--anuncio"); s.set_defaults(f=cmd_historico)
    s = sp.add_parser("explicar"); s.add_argument("oferta"); s.add_argument("--anuncio", required=True); s.set_defaults(f=cmd_explicar)
    s = sp.add_parser("ver"); s.add_argument("oferta"); s.add_argument("rid"); s.set_defaults(f=cmd_ver)
    s = sp.add_parser("no-ar"); s.add_argument("oferta"); s.add_argument("--data"); s.set_defaults(f=cmd_no_ar)
    s = sp.add_parser("buscar"); s.add_argument("consulta"); s.add_argument("--tipo", choices=TIPOS); s.add_argument("--canal")
    s.add_argument("--exemplos", action="store_true"); s.set_defaults(f=cmd_buscar)
    s = sp.add_parser("checar"); s.add_argument("oferta"); s.add_argument("plano"); s.add_argument("--exemplos", action="store_true")
    s.set_defaults(f=cmd_checar)
    s = sp.add_parser("vsl"); s.add_argument("oferta"); s.add_argument("--data"); s.set_defaults(f=cmd_vsl)
    s = sp.add_parser("objecoes"); s.add_argument("oferta"); s.add_argument("--etapa"); s.set_defaults(f=cmd_objecoes)
    s = sp.add_parser("transferir"); s.add_argument("--de", required=True, choices=["x1", "direct"])
    s.add_argument("--para", required=True, choices=["x1", "direct"]); s.add_argument("--exemplos", action="store_true")
    s.set_defaults(f=cmd_transferir)
    s = sp.add_parser("comparar"); s.add_argument("ofertas", nargs="+"); s.set_defaults(f=cmd_comparar)
    s = sp.add_parser("proximos"); s.add_argument("--oferta"); s.add_argument("--exemplos", action="store_true")
    s.set_defaults(f=cmd_proximos)
    s = sp.add_parser("gerar"); s.add_argument("oferta"); s.set_defaults(f=cmd_gerar)

    a = ap.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
