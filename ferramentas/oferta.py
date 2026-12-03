#!/usr/bin/env python3
"""Estado de cada oferta da agência: um id estável, um índice legível e versões por parte.

Tudo roda na raiz do repositório. Exemplos:

  python ferramentas/oferta.py nova atlas-fisio-mx --nome "Atlas de Fisioterapia" --entrada nicho "atlas fisioterapia" --mercado MX --canal os-dois
  python ferramentas/oferta.py encontrar atlas                 # acha a oferta por nome, id, referência ou alias
  python ferramentas/oferta.py estado atlas-fisio-mx           # resumo + de onde continuar
  python ferramentas/oferta.py fase atlas-fisio-mx raio-x em_andamento --agente analista-de-oferta
  python ferramentas/oferta.py fase atlas-fisio-mx raio-x concluida --nota "raio-x salvo"
  python ferramentas/oferta.py escolha atlas-fisio-mx referencia "https://..." --titulo "Atlas X (anunciante Y)"
  python ferramentas/oferta.py escolha atlas-fisio-mx modelagem 4 --cor amarela --titulo "Guia de ..."
  python ferramentas/oferta.py versao atlas-fisio-mx pagina --motivo "trocar a imagem do topo"
  python ferramentas/oferta.py aprovar atlas-fisio-mx ficha
  python ferramentas/oferta.py preco atlas-fisio-mx --plano completo --valor "R$ 24,90"
  python ferramentas/oferta.py recurso atlas-fisio-mx --tipo produto --plataforma wiapy --id 123 --nome "Atlas" --link https://...
  python ferramentas/oferta.py link atlas-fisio-mx --nome pagina --url https://... --status ativo
  python ferramentas/oferta.py entrega atlas-fisio-mx amostra --nota "3 fichas prontas"
  python ferramentas/oferta.py entrega atlas-fisio-mx final --nota "100 de 100 fichas conferidas"
  python ferramentas/oferta.py entrega atlas-fisio-mx verificada --link https://drive... --acesso-testado
  python ferramentas/oferta.py pendencia atlas-fisio-mx "Conta de anúncio a definir"
  python ferramentas/oferta.py caminho atlas-fisio-mx gps     # onde ficam os arquivos daquela parte
  python ferramentas/oferta.py atual [id]                    # mostra ou marca a oferta atual (escritório)
  python ferramentas/oferta.py lista
  python ferramentas/oferta.py migrar ofertas/<pasta-antiga> # cria oferta.json pra oferta no formato antigo
  python ferramentas/oferta.py indice                         # regera OFERTA.md de todas e o _indice.json
  python ferramentas/oferta.py decisao atlas-fisio-mx --tema cta --valor "Quero minhas fichas" --motivo "pedido do Rafael"
  python ferramentas/oferta.py decisoes atlas-fisio-mx        # decisões que valem só nesta oferta
  python ferramentas/oferta.py flows                          # todos os flows da Leona registrados nas ofertas
  python ferramentas/oferta.py exportar atlas-fisio-mx        # zip da pasta inteira (histórico e versões) pra levar a outra conta
  python ferramentas/oferta.py importar privado/exportacoes/atlas-fisio-mx-2026-12-03.zip
"""
import argparse
import json
import re
import shutil
import sys
import unicodedata
import zipfile
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "escritorio"))
try:
    from evento import registrar as _registrar_evento  # noqa: E402
except Exception:  # pragma: no cover
    _registrar_evento = None


def pasta_ofertas():
    return RAIZ / "ofertas"


# ---------------------------------------------------------------- partes da oferta
# ordem do fluxo, onde fica, quem é o dono e de quem depende
PARTES = {
    "referencia":          {"nome": "Referência escolhida", "caminhos": ["01-referencia/"], "agente": "minerador", "deps": []},
    "raio-x":              {"nome": "Raio-X da original", "caminhos": ["02-raio-x/raio-x.md"], "agente": "analista-de-oferta", "deps": ["referencia"]},
    "modelagens":          {"nome": "10 modelagens", "caminhos": ["03-modelagens/modelagens.md"], "agente": "gerador-de-ideias", "deps": ["raio-x"]},
    "modelagem-escolhida": {"nome": "Modelagem escolhida", "caminhos": ["03-modelagens/escolhida.md"], "agente": "gerador-de-ideias", "deps": ["modelagens"], "decisao": True},
    "gps":                 {"nome": "GPS do público", "caminhos": ["04-gps/"], "agente": "gps-da-oferta", "deps": ["modelagem-escolhida"]},
    "ficha":               {"nome": "Ficha comercial", "caminhos": ["05-ficha/ficha.md"], "agente": "estrategista-de-oferta", "deps": ["gps"], "decisao": True},
    "produto":             {"nome": "Produto", "caminhos": ["06-produto/"], "agente": "produtor-do-material", "deps": ["ficha"]},
    "checkout":            {"nome": "Cadastro e checkout", "caminhos": ["08-checkout/checkout.md"], "agente": "cadastro-de-produto", "deps": ["ficha"]},
    "pagina":              {"nome": "Página de vendas", "caminhos": ["07-pagina/"], "agente": "construtor-de-pagina", "deps": ["ficha", "gps", "produto", "checkout"]},
    "x1":                  {"nome": "Flow X1", "caminhos": ["09-x1/"], "agente": "montador-x1", "deps": ["ficha", "gps", "produto"]},
    "copy-anuncios":       {"nome": "Copy dos anúncios", "caminhos": ["10-anuncios/copy-anuncios.md"], "agente": "copywriter-anuncio", "deps": ["ficha", "gps"]},
    "organico":            {"nome": "Referências orgânicas", "caminhos": ["10-anuncios/organico.md"], "agente": "pesquisador-organico", "deps": ["ficha"]},
    "criativos":           {"nome": "Criativos", "caminhos": ["10-anuncios/criativos/"], "agente": "criativos", "deps": ["copy-anuncios", "produto"]},
    "plano-de-midia":      {"nome": "Plano de mídia", "caminhos": ["11-campanha/plano-de-midia.md"], "agente": "gestor-de-trafego", "deps": ["ficha"]},
    "campanha":            {"nome": "Campanha pausada", "caminhos": ["11-campanha/campanha.md"], "agente": "gestor-de-campanha", "deps": ["plano-de-midia", "criativos", "pagina", "x1"]},
    "revisao":             {"nome": "Revisão", "caminhos": ["12-revisao/revisao.md"], "agente": "revisor", "deps": ["campanha"]},
    "resultados":          {"nome": "Resultados e decisões", "caminhos": ["13-resultados/"], "agente": "gestor-de-trafego", "deps": ["campanha"]},
}
ORDEM = list(PARTES)

# formato antigo (até nov/2026): arquivos soltos na raiz da pasta da oferta
LEGADO = {
    "raio-x": ["raio-x.md"], "modelagens": ["ideias.md", "modelagem.md"], "gps": ["publico.md"],
    "ficha": ["ficha.md"], "produto": ["produto/"], "pagina": ["pagina-copy.md", "pagina/"],
    "x1": ["x1-mensagens.md"], "copy-anuncios": ["copy-anuncios.md"], "organico": ["organico.md"],
    "criativos": ["criativos/", "criativos.md"], "campanha": ["campanha.md"], "revisao": ["revisao.md"],
}

ESTADOS = ["pendente", "em_andamento", "aguardando_rafael", "concluida", "aprovada", "desatualizada",
           "bloqueada", "nao_se_aplica"]
FEITO = {"concluida", "aprovada", "nao_se_aplica"}
ROTULO = {"pendente": "pendente", "em_andamento": "em andamento", "aguardando_rafael": "esperando o Rafael",
          "concluida": "concluída", "aprovada": "aprovada", "desatualizada": "revisar (algo antes mudou)",
          "bloqueada": "bloqueada", "nao_se_aplica": "não se aplica"}
EVENTO_POR_ESTADO = {"em_andamento": "inicio", "concluida": "fim", "aprovada": "fim", "aguardando_rafael": "parada",
                     "bloqueada": "erro"}


def agora():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def slugify(txt):
    t = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:60] or "oferta"


def sem_acento(txt):
    return unicodedata.normalize("NFKD", str(txt)).encode("ascii", "ignore").decode().lower()


# ---------------------------------------------------------------- leitura e gravação
def pasta(oid):
    return pasta_ofertas() / oid


def carregar(oid):
    arq = pasta(oid) / "oferta.json"
    if not arq.exists():
        raise SystemExit(f"Oferta '{oid}' não encontrada (sem {arq.relative_to(RAIZ)}). Use 'encontrar' ou 'migrar'.")
    return json.loads(arq.read_text(encoding="utf-8"))


def salvar(o, msg_hist=None):
    o["atualizada"] = agora()
    if msg_hist:
        o.setdefault("historico", []).append({"quando": o["atualizada"], "o_que": msg_hist})
        with (pasta(o["id"]) / "historico.md").open("a", encoding="utf-8") as f:
            f.write(f"- {o['atualizada'][:16].replace('T', ' ')} · {msg_hist}\n")
    (pasta(o["id"]) / "oferta.json").write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    escrever_indice_oferta(o)
    atualizar_indice_geral()


def evento(agente, tipo, msg, oid, para=""):
    if _registrar_evento:
        try:
            _registrar_evento(agente, tipo, msg, para=para, oferta=oid)
        except Exception:
            pass


def caminhos_da_parte(o, parte):
    return o["partes"][parte].get("caminhos") or PARTES[parte]["caminhos"]


def aplicavel(o, parte):
    return o["partes"][parte]["estado"] != "nao_se_aplica"


def dependentes(parte):
    """Todas as partes que dependem (direta ou indiretamente) desta."""
    saida, fila = [], [parte]
    while fila:
        p = fila.pop(0)
        for nome, info in PARTES.items():
            if p in info["deps"] and nome not in saida:
                saida.append(nome)
                fila.append(nome)
    return [p for p in ORDEM if p in saida]


def proxima(o):
    """De onde continuar: primeiro o que espera o Rafael, depois o primeiro bloqueio, depois a primeira parte aberta."""
    for estado in ("aguardando_rafael", "bloqueada", "em_andamento", "desatualizada"):
        for p in ORDEM:
            if o["partes"][p]["estado"] == estado:
                return p
    for p in ORDEM:
        info = o["partes"][p]
        if info["estado"] in FEITO:
            continue
        if all(o["partes"][d]["estado"] in FEITO for d in PARTES[p]["deps"]):
            return p
    return None


# ---------------------------------------------------------------- índice legível
def _link_md(txt, url):
    return f"[{txt}]({url})" if url else txt


def escrever_indice_oferta(o):
    p = proxima(o)
    linhas = [f"# {o.get('nome') or o['id']}", "",
              f"> Índice da oferta. Gerado por `ferramentas/oferta.py` a partir de `oferta.json`: não edite à mão.",
              "",
              "| | |", "|---|---|",
              f"| Id | `{o['id']}` |",
              f"| Mercado / idioma | {o.get('mercado') or 'a definir'} / {o.get('idioma') or 'a definir'} |",
              f"| Canal | {o.get('canal') or 'a definir'} |",
              f"| Começou com | {o.get('entrada', {}).get('tipo', '')}: {o.get('entrada', {}).get('valor', '')} |",
              f"| Criada / atualizada | {o.get('criada', '')[:16].replace('T', ' ')} / {o.get('atualizada', '')[:16].replace('T', ' ')} |",
              ""]
    linhas += ["## De onde continuar", ""]
    if p:
        info = o["partes"][p]
        motivo = info.get("bloqueio") or info.get("nota") or ""
        linhas.append(f"**{PARTES[p]['nome']}** ({ROTULO[info['estado']]}, dono: `{info.get('agente') or PARTES[p]['agente']}`)"
                      + (f": {motivo}" if motivo else ""))
    else:
        linhas.append("Tudo feito. Próximo passo: acompanhar resultados com o gestor de tráfego.")
    linhas.append("")

    d = o.get("decisoes", {})
    linhas += ["## Decisões do Rafael", ""]
    r = d.get("referencia")
    linhas.append("- Oferta original (referência): " + (
        f"{_link_md(r.get('titulo') or r['valor'], r.get('link'))}" + (f" · delegada, motivo: {r['motivo']}" if r.get("delegada") else "")
        if r else "ainda não escolhida"))
    m = d.get("modelagem")
    linhas.append("- Modelagem escolhida: " + (
        f"#{m['numero']} {m.get('cor', '')} {m.get('titulo', '')}".strip() + (f" · delegada, motivo: {m['motivo']}" if m.get("delegada") else "")
        if m else "ainda não escolhida"))
    linhas.append("")

    dec = [x for x in o.get("decisoes_oferta", []) if not x.get("substituida")]
    linhas += ["## Decisões desta oferta (valem só aqui; não viram padrão)", ""]
    linhas += [f"- **{x['tema']}**: {x['valor']}" + (f" · motivo: {x['motivo']}" if x.get("motivo") else "") + f" ({x['quando'][:10]})"
               for x in dec] or ["- nenhuma (vale o padrão de referencias/padroes-da-agencia.md e a ficha)"]
    linhas.append("")

    linhas += ["## Partes", "", "| Parte | Situação | Versão ativa | Aprovada | Arquivos | Dono | Obs. |", "|---|---|---|---|---|---|---|"]
    for nome in ORDEM:
        info = o["partes"][nome]
        arquivos = " ".join(f"`{c}`" for c in caminhos_da_parte(o, nome))
        obs = info.get("bloqueio") or info.get("nota") or ""
        apr = f"v{info['aprovada']}" if info.get("aprovada") else ""
        linhas.append(f"| {PARTES[nome]['nome']} | {ROTULO[info['estado']]} | v{info.get('versao', 1)} | {apr} | {arquivos} | "
                      f"{info.get('agente') or PARTES[nome]['agente']} | {obs.replace('|', '/')} |")
    linhas.append("")

    planos = o.get("planos") or {}
    if planos:
        linhas += ["## Planos e preços (valem os da ficha aprovada)", ""]
        for k, v in planos.items():
            linhas.append(f"- {v.get('nome') or k}: {v.get('preco', 'a definir')}")
        linhas.append("")

    ent = o.get("entrega") or {}
    linhas += ["## Produto e entrega", ""]
    for chave, rot in (("amostra_pronta", "Amostra pronta"), ("produto_final_pronto", "Produto final pronto"),
                       ("entrega_verificada", "Entrega verificada")):
        e = ent.get(chave)
        linhas.append(f"- [{'x' if e else ' '}] {rot}" + (f": {e.get('nota', '')} ({e['quando'][:10]})" if e else ""))
    linhas.append(f"- **Liberada pra vender:** {'sim' if ent.get('entrega_verificada') else 'não (falta verificar o material completo, o link de entrega e o acesso do comprador)'}")
    linhas.append("")

    ativos = [l for l in o.get("links", []) if l.get("status") == "ativo"]
    linhas += ["## Links ativos", ""]
    linhas += [f"- {l['nome']}: {l['url']}" for l in ativos] or ["- nenhum ainda"]
    linhas.append("")

    linhas += ["## Recursos criados (ids pra reaproveitar numa retomada)", ""]
    rec = o.get("recursos", [])
    if rec:
        linhas += ["| Tipo | Plataforma | Id | Nome | Link | Parte |", "|---|---|---|---|---|---|"]
        linhas += [f"| {x.get('tipo', '')} | {x.get('plataforma', '')} | `{x.get('id', '')}` | {x.get('nome', '')} | {x.get('link', '')} | {x.get('parte', '')} |" for x in rec]
    else:
        linhas.append("- nenhum ainda")
    linhas.append("")

    pend = [x for x in o.get("pendencias", []) if not x.get("resolvida")]
    linhas += ["## Pendências", ""]
    linhas += [f"- {x['texto']}" + (f" ({x['origem']})" if x.get("origem") else "") for x in pend] or ["- nenhuma"]
    linhas.append("")

    linhas += ["## Histórico recente (completo em `historico.md`)", ""]
    linhas += [f"- {h['quando'][:16].replace('T', ' ')} · {h['o_que']}" for h in o.get("historico", [])[-12:]] or ["- vazio"]
    (pasta(o["id"]) / "OFERTA.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def resumo_para_indice(o):
    p = proxima(o)
    info = o["partes"].get(p, {}) if p else {}
    return {"id": o["id"], "nome": o.get("nome") or o["id"], "mercado": o.get("mercado", ""), "canal": o.get("canal", ""),
            "fase": PARTES[p]["nome"] if p else "concluída", "parte": p or "",
            "estado": info.get("estado", "concluida"), "agente": info.get("agente") or (PARTES[p]["agente"] if p else ""),
            "bloqueio": info.get("bloqueio", "") if info.get("estado") in ("bloqueada", "aguardando_rafael") else "",
            "atualizada": o.get("atualizada", ""),
            "feitas": sum(1 for x in o["partes"].values() if x["estado"] in FEITO),
            "total": len(o["partes"])}


def atualizar_indice_geral(atual=None):
    base = pasta_ofertas()
    arq = base / "_indice.json"
    antigo = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
    ofertas = []
    for oj in sorted(base.glob("*/oferta.json")):
        if oj.parent.name.startswith("_"):
            continue
        try:
            ofertas.append(resumo_para_indice(json.loads(oj.read_text(encoding="utf-8"))))
        except Exception:
            continue
    ofertas.sort(key=lambda x: x["atualizada"], reverse=True)
    dados = {"atual": atual if atual is not None else antigo.get("atual", ""), "atualizado": agora(), "ofertas": ofertas}
    if dados["atual"] and not (base / dados["atual"] / "oferta.json").exists():
        dados["atual"] = ""
    arq.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return dados


# ---------------------------------------------------------------- comandos
IDIOMA_POR_MERCADO = {"BR": "pt-BR", "MX": "es-MX", "LATAM": "es", "US": "es", "EUA": "es", "AR": "es-AR", "CO": "es", "CL": "es", "PE": "es"}


def nova_estrutura(oid, nome, entrada_tipo, entrada_valor, mercado, canal, idioma):
    idioma = idioma or IDIOMA_POR_MERCADO.get((mercado or "").upper(), "")
    p = pasta(oid)
    if (p / "oferta.json").exists():
        raise SystemExit(f"Já existe a oferta '{oid}'. Use 'estado {oid}' pra retomar.")
    modelo = pasta_ofertas() / "_modelo"
    if modelo.exists():
        shutil.copytree(modelo, p, dirs_exist_ok=True)
    for info in PARTES.values():
        for c in info["caminhos"]:
            alvo = (p / c) if c.endswith("/") else (p / c).parent
            alvo.mkdir(parents=True, exist_ok=True)
    o = {"id": oid, "nome": nome or oid, "aliases": [], "criada": agora(), "atualizada": agora(),
         "mercado": mercado, "idioma": idioma, "canal": canal,
         "entrada": {"tipo": entrada_tipo, "valor": entrada_valor},
         "decisoes": {}, "planos": {}, "links": [], "recursos": [], "entrega": {}, "pendencias": [], "historico": [],
         "partes": {k: {"estado": "pendente", "versao": 1, "aprovada": None, "agente": v["agente"], "versoes": []}
                    for k, v in PARTES.items()}}
    aplicar_canal(o)
    if entrada_tipo in ("link", "material"):
        o["decisoes"]["referencia"] = {"valor": entrada_valor, "link": entrada_valor if entrada_valor.startswith("http") else "",
                                      "quando": agora(), "delegada": False, "origem": "enviada pelo Rafael"}
        o["partes"]["referencia"]["estado"] = "concluida"
    return o


def aplicar_canal(o):
    c = (o.get("canal") or "").lower()
    if c == "direct":
        o["partes"]["x1"]["estado"] = "nao_se_aplica"
    elif c == "x1":
        o["partes"]["pagina"]["estado"] = "nao_se_aplica"


def cmd_nova(a):
    oid = slugify(a.id)
    o = nova_estrutura(oid, a.nome, a.entrada[0], a.entrada[1], a.mercado, a.canal, a.idioma)
    (pasta(oid) / "historico.md").write_text(f"# Histórico: {oid}\n\n", encoding="utf-8")
    salvar(o, f"oferta criada a partir de {a.entrada[0]}: {a.entrada[1]}")
    anterior = json.loads((pasta_ofertas() / "_indice.json").read_text(encoding="utf-8")).get("atual", "") if (pasta_ofertas() / "_indice.json").exists() else ""
    if a.nao_marcar_atual:
        atualizar_indice_geral(atual=anterior or oid)
    else:
        atualizar_indice_geral(atual=oid)
        if anterior and anterior != oid:
            print(f"(oferta atual do escritório trocada de {anterior} pra {oid}; use --nao-marcar-atual pra manter)", file=sys.stderr)
    evento("ceo", "inicio", f"Nova oferta {oid}: {a.entrada[0]} {a.entrada[1]}"[:200], oid)
    print(oid)


def todas():
    for oj in sorted(pasta_ofertas().glob("*/oferta.json")):
        if not oj.parent.name.startswith("_"):
            yield json.loads(oj.read_text(encoding="utf-8"))


def encontrar(termo):
    t = sem_acento(termo)
    palavras = [w for w in re.split(r"\W+", t) if len(w) > 2 and w not in ("oferta", "minha", "abre", "continua", "do", "da")]
    achados = []
    for o in todas():
        campos = [o["id"], o.get("nome", ""), *o.get("aliases", []), o.get("entrada", {}).get("valor", "")]
        for dec in o.get("decisoes", {}).values():
            campos += [str(dec.get("titulo", "")), str(dec.get("valor", ""))]
        texto = sem_acento(" ".join(campos))
        pontos = (10 if t == o["id"] else 0) + sum(1 for w in palavras or [t] if w in texto)
        if pontos:
            achados.append((pontos, o.get("atualizada", ""), o))
    achados.sort(key=lambda x: (x[0], x[1]), reverse=True)
    # pastas no formato antigo ainda sem oferta.json
    antigas = [p.name for p in pasta_ofertas().iterdir() if p.is_dir() and not p.name.startswith("_")
               and not (p / "oferta.json").exists() and any(w in sem_acento(p.name) for w in palavras or [t])]
    legado = RAIZ / "privado" / "legado" / "ofertas-antigas.md"
    if legado.exists():
        for bloco in legado.read_text(encoding="utf-8").split("\n## ")[1:]:
            titulo = bloco.splitlines()[0]
            if any(w in sem_acento(bloco) for w in palavras or [t]):
                antigas.append(f"legado: {titulo} (privado/legado/ofertas-antigas.md)")
    return [x[2] for x in achados], antigas


def cmd_encontrar(a):
    achados, antigas = encontrar(a.termo)
    for o in achados:
        r = resumo_para_indice(o)
        print(f"{o['id']}\t{o.get('nome', '')}\tfase: {r['fase']} ({ROTULO.get(r['estado'], r['estado'])})\tatualizada {o.get('atualizada', '')[:10]}")
    for n in antigas:
        if n.startswith("legado: "):
            print(f"{n}\t(oferta de antes do repositório: crie com 'nova' e use o legado como referência da oferta)")
        else:
            print(f"{n}\t(formato antigo: rode 'migrar ofertas/{n}')")
    if not achados and not antigas:
        print("nada encontrado")
        sys.exit(1)


def cmd_estado(a):
    o = carregar(a.id)
    escrever_indice_oferta(o)
    print((pasta(o["id"]) / "OFERTA.md").read_text(encoding="utf-8"))


def cmd_fase(a):
    o = carregar(a.id)
    if a.parte not in PARTES:
        raise SystemExit(f"Parte desconhecida: {a.parte}. Partes: {', '.join(ORDEM)}")
    info = o["partes"][a.parte]
    info["estado"] = a.estado
    if a.agente:
        info["agente"] = a.agente
    if a.nota is not None:
        info["nota"] = a.nota
    info["bloqueio"] = a.bloqueio or ""
    info["atualizada"] = agora()
    if a.estado == "aprovada":
        info["aprovada"] = info.get("versao", 1)
    if a.estado in ("concluida", "aprovada") and a.parte in ("pagina", "x1", "criativos") and not (o.get("entrega") or {}).get("amostra_pronta"):
        aviso = f"{PARTES[a.parte]['nome']} concluída sem amostra do produto registrada (regra 12: confira as prévias reais antes de publicar)"
        o.setdefault("pendencias", []).append({"texto": aviso, "origem": "fase", "quando": agora()})
        print("aviso: " + aviso, file=sys.stderr)
    salvar(o, f"{PARTES[a.parte]['nome']}: {ROTULO[a.estado]}" + (f" ({a.nota or a.bloqueio})" if (a.nota or a.bloqueio) else ""))
    if not a.sem_evento and a.estado in EVENTO_POR_ESTADO:
        msg = a.bloqueio or a.nota or f"{PARTES[a.parte]['nome']}: {ROTULO[a.estado]}"
        evento(info.get("agente") or PARTES[a.parte]["agente"], EVENTO_POR_ESTADO[a.estado], msg, o["id"])
    print(f"{o['id']} · {a.parte} → {a.estado}")


def cmd_aprovar(a):
    a.estado, a.agente, a.bloqueio, a.sem_evento = "aprovada", None, "", False
    a.nota = a.nota if a.nota is not None else f"aprovada pelo Rafael (v{carregar(a.id)['partes'][a.parte].get('versao', 1)})"
    cmd_fase(a)


def cmd_escolha(a):
    o = carregar(a.id)
    reg = {"valor": a.valor, "titulo": a.titulo or "", "quando": agora(), "delegada": a.delegada, "motivo": a.motivo or ""}
    if a.delegada and not a.motivo:
        raise SystemExit("Escolha delegada precisa de --motivo (o motivo fica registrado).")
    if a.tipo == "referencia":
        reg["link"] = a.link or (a.valor if a.valor.startswith("http") else "")
        anterior = o["decisoes"].get("referencia")
        o["decisoes"]["referencia"] = reg
        o["partes"]["referencia"].update(estado="concluida", nota=reg["titulo"] or reg["valor"], bloqueio="", atualizada=agora())
        if anterior and anterior.get("valor") != a.valor:
            marcar_dependentes(o, "referencia", "a referência mudou")
        txt = f"Oferta original escolhida: {reg['titulo'] or reg['valor']}"
    else:
        reg["numero"] = int(a.valor)
        reg["cor"] = a.cor or ""
        anterior = o["decisoes"].get("modelagem")
        if anterior and anterior.get("numero") != reg["numero"]:
            o.setdefault("decisoes_anteriores", []).append(anterior)
            arquivar(o, "modelagem-escolhida", f"troca da modelagem #{anterior.get('numero')} pela #{reg['numero']}")
            marcar_dependentes(o, "modelagem-escolhida", f"modelagem trocada pra #{reg['numero']}")
        o["decisoes"]["modelagem"] = reg
        o["partes"]["modelagem-escolhida"].update(estado="aprovada", aprovada=o["partes"]["modelagem-escolhida"].get("versao", 1), bloqueio="",
                                                  nota=f"#{reg['numero']} {reg['cor']} {reg['titulo']}".strip(), atualizada=agora())
        o["partes"]["modelagens"]["estado"] = "concluida" if o["partes"]["modelagens"]["estado"] != "aprovada" else "aprovada"
        if reg["titulo"] and (not o.get("nome") or o["nome"] == o["id"]):
            o["nome"] = reg["titulo"]
        txt = f"Modelagem escolhida: #{reg['numero']} {reg['titulo']}".strip()
    if a.delegada:
        txt += f" (delegada ao Claude: {a.motivo})"
    salvar(o, txt)
    evento("ceo", "info", txt[:200], o["id"])
    print(txt)


def arquivar(o, parte, motivo):
    """Copia os arquivos atuais da parte pra _versoes/<parte>/v<n>/ e abre a versão n+1."""
    info = o["partes"][parte]
    v = info.get("versao", 1)
    destino = pasta(o["id"]) / "_versoes" / parte / f"v{v}"
    copiados = []
    for c in caminhos_da_parte(o, parte):
        origem = pasta(o["id"]) / c
        if not origem.exists():
            continue
        alvo = destino / c
        if origem.is_dir():
            if any(origem.iterdir()):
                shutil.copytree(origem, alvo, dirs_exist_ok=True)
                copiados.append(c)
        else:
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(origem, alvo)
            copiados.append(c)
    info.setdefault("versoes", []).append({"v": v, "fechada": agora(), "motivo_da_troca": motivo,
                                           "arquivada_em": str(destino.relative_to(pasta(o["id"]))) if copiados else "",
                                           "status": "aprovada" if info.get("aprovada") == v else "substituida"})
    info["versao"] = v + 1
    return copiados


def marcar_dependentes(o, parte, motivo):
    afetadas = []
    for d in dependentes(parte):
        info = o["partes"][d]
        if info["estado"] in ("concluida", "aprovada", "em_andamento", "aguardando_rafael"):
            info["estado"] = "desatualizada"
            info["nota"] = f"revisar: {motivo}"
            afetadas.append(d)
    return afetadas


def cmd_versao(a):
    o = carregar(a.id)
    if a.parte not in PARTES:
        raise SystemExit(f"Parte desconhecida: {a.parte}")
    copiados = arquivar(o, a.parte, a.motivo)
    info = o["partes"][a.parte]
    info.update(estado="em_andamento", nota=f"v{info['versao']}: {a.motivo}", atualizada=agora())
    afetadas = [] if a.sem_cascata else marcar_dependentes(o, a.parte, f"{PARTES[a.parte]['nome']} foi pra v{info['versao']} ({a.motivo})")
    salvar(o, f"{PARTES[a.parte]['nome']}: nova versão v{info['versao']} ({a.motivo})")
    evento(PARTES[a.parte]["agente"], "info", f"Abrindo v{info['versao']} de {PARTES[a.parte]['nome']}: {a.motivo}"[:200], o["id"])
    print(f"{PARTES[a.parte]['nome']} agora na v{info['versao']}. Versão anterior guardada: {', '.join(copiados) or 'sem arquivos ainda'}.")
    if afetadas:
        print("Marcadas pra revisar: " + ", ".join(PARTES[x]["nome"] for x in afetadas))
    print("Continua igual (não refazer): " + ", ".join(PARTES[x]["nome"] for x in ORDEM
                                                       if x != a.parte and x not in afetadas and o["partes"][x]["estado"] in FEITO))


def _padroes_preco(valor):
    num = re.search(r"\d[\d.,]*", valor or "")
    if not num:
        return []
    n = num.group(0).rstrip(".,")
    pats = [re.escape(n)] if ("," in n or "." in n) else [r"(?:R\$|MX\$|US\$|\$)\s?" + re.escape(n) + r"\b"]
    return [re.compile(p) for p in pats]


def cmd_preco(a):
    o = carregar(a.id)
    planos = o.setdefault("planos", {})
    plano = planos.setdefault(a.plano, {"nome": a.plano})
    antigo = plano.get("preco")
    plano["preco"] = a.valor
    if a.nome:
        plano["nome"] = a.nome
    msg = f"preço do plano {plano.get('nome', a.plano)}: {antigo or 'sem preço'} → {a.valor}"
    if antigo and antigo != a.valor and o["partes"]["ficha"]["estado"] in FEITO | {"desatualizada"}:
        arquivar(o, "ficha", msg)
        o["partes"]["ficha"].update(estado="aguardando_rafael", nota=f"confirmar {msg}", atualizada=agora())
    achados = []
    if antigo and antigo != a.valor:
        pats = _padroes_preco(antigo)
        for arq in sorted(pasta(o["id"]).rglob("*")):
            rel = arq.relative_to(pasta(o["id"]))
            if not arq.is_file() or rel.parts[0] in ("_versoes",) or arq.name in ("oferta.json", "OFERTA.md", "historico.md") \
                    or arq.suffix.lower() not in (".md", ".html", ".json", ".txt", ".csv"):
                continue
            for i, linha in enumerate(arq.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if any(p.search(linha) for p in pats):
                    achados.append(f"{rel}:{i}")
        for x in achados:
            o["pendencias"].append({"texto": f"preço antigo ({antigo}) ainda aparece em {x}", "origem": "troca de preço", "quando": agora()})
        for r in o.get("recursos", []):
            if r.get("tipo") in ("produto", "oferta", "checkout", "upsell", "order_bump", "flow", "link_pagamento"):
                o["pendencias"].append({"texto": f"conferir preço em {r.get('plataforma', '')} {r['tipo']} {r.get('id', '')} ({r.get('nome', '')})",
                                        "origem": "troca de preço", "quando": agora()})
        for parte in ("pagina", "checkout", "x1", "copy-anuncios", "criativos"):
            if o["partes"][parte]["estado"] in ("concluida", "aprovada"):
                o["partes"][parte].update(estado="desatualizada", nota=f"revisar: {msg}")
    salvar(o, msg)
    print(msg)
    if achados:
        print("Ainda com o valor antigo:")
        print("\n".join("  " + x for x in achados))
    if any(r.get("plataforma") for r in o.get("recursos", [])):
        print("Conferir também nas plataformas (checkout, flow, mensagens): veja Pendências em OFERTA.md.")


def cmd_recurso(a):
    o = carregar(a.id)
    for r in o["recursos"]:
        if r.get("plataforma") == a.plataforma and r.get("tipo") == a.tipo and str(r.get("id")) == str(a.rid):
            r.update({k: v for k, v in (("nome", a.nome), ("link", a.link), ("parte", a.parte)) if v})
            r["atualizado"] = agora()
            salvar(o, f"recurso atualizado: {a.plataforma} {a.tipo} {a.rid}")
            print("atualizado (já existia, reaproveite este id)")
            return
    o["recursos"].append({"tipo": a.tipo, "plataforma": a.plataforma, "id": a.rid, "nome": a.nome or "", "link": a.link or "",
                          "parte": a.parte or "", "quando": agora()})
    salvar(o, f"recurso criado: {a.plataforma} {a.tipo} {a.rid} {a.nome or ''}".strip())
    print("registrado")


def cmd_recursos(a):
    o = carregar(a.id)
    for r in o.get("recursos", []):
        if (not a.tipo or r.get("tipo") == a.tipo) and (not a.plataforma or r.get("plataforma") == a.plataforma):
            print(json.dumps(r, ensure_ascii=False))


def cmd_link(a):
    o = carregar(a.id)
    for l in o["links"]:
        if l["nome"] == a.nome:
            l.update(url=a.url or l["url"], status=a.status, quando=agora())
            break
    else:
        o["links"].append({"nome": a.nome, "url": a.url, "status": a.status, "quando": agora()})
    salvar(o, f"link {a.nome}: {a.status} {a.url or ''}".strip())
    print("ok")


def cmd_entrega(a):
    o = carregar(a.id)
    ent = o.setdefault("entrega", {})
    if a.etapa == "amostra":
        ent["amostra_pronta"] = {"quando": agora(), "nota": a.nota or ""}
        txt = "amostra pronta (já dá pra trabalhar página, X1 e criativos)"
    elif a.etapa == "final":
        if not ent.get("amostra_pronta"):
            ent["amostra_pronta"] = {"quando": agora(), "nota": "implícita no produto final"}
        ent["produto_final_pronto"] = {"quando": agora(), "nota": a.nota or ""}
        txt = "produto final pronto"
    else:
        if not ent.get("produto_final_pronto"):
            raise SystemExit("Antes da entrega verificada, marque 'entrega <id> final' com o material completo conferido.")
        if not a.link or not a.acesso_testado:
            raise SystemExit("Entrega verificada precisa de --link (link de entrega) e --acesso-testado (acesso do comprador conferido).")
        ent["entrega_verificada"] = {"quando": agora(), "nota": a.nota or "", "link": a.link}
        o["links"] = [l for l in o["links"] if l["nome"] != "entrega"] + [{"nome": "entrega", "url": a.link, "status": "ativo", "quando": agora()}]
        txt = "entrega verificada: oferta liberada pra vender"
    salvar(o, txt + (f" ({a.nota})" if a.nota else ""))
    print(txt)


def cmd_pendencia(a):
    o = carregar(a.id)
    if a.resolver:
        for x in o["pendencias"]:
            if a.texto.lower() in x["texto"].lower() and not x.get("resolvida"):
                x["resolvida"] = agora()
        salvar(o, f"pendência resolvida: {a.texto}")
    else:
        o["pendencias"].append({"texto": a.texto, "origem": a.origem or "", "quando": agora()})
        salvar(o, f"pendência: {a.texto}")
    print("ok")


def cmd_caminho(a):
    o = carregar(a.id)
    for c in caminhos_da_parte(o, a.parte):
        print(str((pasta(o["id"]) / c).relative_to(RAIZ)))


def cmd_atual(a):
    if a.id:
        carregar(a.id)
        d = atualizar_indice_geral(atual=a.id)
    else:
        d = atualizar_indice_geral()
    print(d["atual"] or "nenhuma")


def cmd_lista(a):
    d = atualizar_indice_geral()
    for x in d["ofertas"]:
        marca = "*" if x["id"] == d["atual"] else " "
        print(f"{marca} {x['id']}\t{x['nome']}\t{x['fase']} ({ROTULO.get(x['estado'], x['estado'])})\t{x['feitas']}/{x['total']}\t{x['atualizada'][:16]}")


def cmd_indice(a):
    for o in todas():
        escrever_indice_oferta(o)
    d = atualizar_indice_geral()
    print(f"{len(d['ofertas'])} oferta(s) indexada(s)")


def cmd_migrar(a):
    p = Path(a.pasta)
    p = p if p.is_absolute() else RAIZ / p
    oid = p.name
    if (p / "oferta.json").exists():
        print("já está no formato novo")
        return
    o = {"id": oid, "nome": oid, "aliases": [], "criada": agora(), "atualizada": agora(), "mercado": "", "idioma": "", "canal": "",
         "entrada": {"tipo": "migrada", "valor": "formato antigo"}, "decisoes": {}, "planos": {}, "links": [], "recursos": [],
         "entrega": {}, "pendencias": [], "historico": [], "legado": True,
         "partes": {k: {"estado": "pendente", "versao": 1, "aprovada": None, "agente": v["agente"], "versoes": []} for k, v in PARTES.items()}}
    for parte, arqs in LEGADO.items():
        existentes = [c for c in arqs if (p / c.rstrip("/")).exists()]
        if existentes:
            o["partes"][parte]["caminhos"] = existentes
            o["partes"][parte]["estado"] = "concluida"
    ficha = p / "ficha.md"
    if ficha.exists():
        t = ficha.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"^- Nome:\s*(.+)$", t, re.M)
        if m and m.group(1).strip():
            o["nome"] = m.group(1).strip()
        m = re.search(r"^- Referência \(link\):\s*(\S+)", t, re.M)
        if m:
            o["decisoes"]["referencia"] = {"valor": m.group(1), "link": m.group(1), "quando": "", "delegada": False}
            o["partes"]["referencia"]["estado"] = "concluida"
        if re.search(r"Status:\s*aprovada", t, re.I):
            o["partes"]["ficha"]["estado"] = "aprovada"
            o["partes"]["ficha"]["aprovada"] = 1
    status = p / "status.md"
    if status.exists():
        mapa = {"Mineração": "referencia", "Raio-x": "raio-x", "Ideias": "modelagens", "Público": "gps", "Ficha": "ficha",
                "Produto": "produto", "Copy anúncio": "copy-anuncios", "Copy página": "pagina", "Cadastro": "checkout",
                "Página": "pagina", "Flow X1": "x1", "Criativos": "criativos", "Campanha": "campanha", "Revisão": "revisao"}
        for fase, _ag, sit in re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", status.read_text(encoding="utf-8", errors="ignore"), re.M):
            parte = mapa.get(fase)
            if parte and re.search(r"feito|ok|pronto|conclu", sit, re.I):
                o["partes"][parte]["estado"] = "concluida" if o["partes"][parte]["estado"] != "aprovada" else "aprovada"
    (p / "historico.md").write_text(f"# Histórico: {oid}\n\n", encoding="utf-8") if not (p / "historico.md").exists() else None
    salvar(o, "migrada do formato antigo (arquivos continuam onde estavam)")
    print(f"{oid} migrada. Arquivos antigos continuam nos mesmos caminhos.")


def cmd_decisao(a):
    o = carregar(a.id)
    lista = o.setdefault("decisoes_oferta", [])
    tema = a.tema.strip().lower()
    for x in lista:
        if x["tema"] == tema and not x.get("substituida"):
            x["substituida"] = agora()
    lista.append({"tema": tema, "valor": a.valor, "motivo": a.motivo or "", "quando": agora()})
    salvar(o, f"decisão da oferta: {tema} = {a.valor}")
    print(f"{o['id']}: {tema} = {a.valor} (só nesta oferta)")


def cmd_decisoes(a):
    o = carregar(a.id)
    ativas = [x for x in o.get("decisoes_oferta", []) if not x.get("substituida")]
    for x in ativas:
        print(f"{x['tema']}\t{x['valor']}\t{x.get('motivo', '')}\t{x['quando'][:10]}")
    if not ativas:
        print("nenhuma decisão específica: vale o padrão da agência e a ficha")


def cmd_flows(a):
    achou = False
    for o in todas():
        for r in o.get("recursos", []):
            if r.get("tipo") == "flow":
                achou = True
                doc = pasta(o["id"]) / "09-x1" / "flow.md"
                print(f"{r.get('id')}\t{r.get('nome', '')}\toferta {o['id']}\t{doc.relative_to(RAIZ) if doc.exists() else 'sem 09-x1/flow.md'}")
    legado = RAIZ / "privado" / "legado" / "flows-leona.md"
    if legado.exists():
        print(f"(flows de antes do repositório: {legado.relative_to(RAIZ)})")
    if not achou and not legado.exists():
        print("nenhum flow registrado")


def cmd_exportar(a):
    o = carregar(a.id)
    destino_dir = RAIZ / "privado" / "exportacoes"
    destino_dir.mkdir(parents=True, exist_ok=True)
    arq = Path(a.saida) if a.saida else destino_dir / f"{o['id']}-{agora()[:10]}.zip"
    base = pasta(o["id"])
    with zipfile.ZipFile(arq, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(base.rglob("*")):
            if f.is_file() and "prints" not in f.parts:
                z.write(f, Path(o["id"]) / f.relative_to(base))
    print(arq)


def cmd_importar(a):
    arq = Path(a.zip)
    with zipfile.ZipFile(arq) as z:
        nomes = z.namelist()
        raiz_zip = {n.split("/")[0] for n in nomes}
        if len(raiz_zip) != 1:
            raise SystemExit("zip inválido: esperava uma pasta de oferta só")
        oid = raiz_zip.pop()
        if f"{oid}/oferta.json" not in nomes:
            raise SystemExit("zip sem oferta.json")
        if pasta(oid).exists() and not a.substituir:
            raise SystemExit(f"ofertas/{oid} já existe. Use --substituir pra trocar pela versão do zip.")
        for n in nomes:
            if n.startswith("/") or ".." in Path(n).parts:
                raise SystemExit(f"caminho inseguro no zip: {n}")
        z.extractall(pasta_ofertas())
    o = carregar(oid)
    salvar(o, f"oferta importada de {arq.name}")
    print(f"{oid} importada. Continue com: python ferramentas/oferta.py estado {oid}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("nova"); s.add_argument("id"); s.add_argument("--nome", default="")
    s.add_argument("--entrada", nargs=2, metavar=("TIPO", "VALOR"), default=["nicho", ""],
                   help="nicho | link | material | continuacao")
    s.add_argument("--mercado", default=""); s.add_argument("--canal", default="", help="x1 | direct | os-dois")
    s.add_argument("--idioma", default="", help="padrão pelo mercado: BR pt-BR, MX es-MX, LATAM es")
    s.add_argument("--nao-marcar-atual", action="store_true"); s.set_defaults(f=cmd_nova)

    s = sp.add_parser("encontrar"); s.add_argument("termo"); s.set_defaults(f=cmd_encontrar)
    s = sp.add_parser("estado"); s.add_argument("id"); s.set_defaults(f=cmd_estado)

    s = sp.add_parser("fase"); s.add_argument("id"); s.add_argument("parte"); s.add_argument("estado", choices=ESTADOS)
    s.add_argument("--agente"); s.add_argument("--nota"); s.add_argument("--bloqueio", default="")
    s.add_argument("--sem-evento", action="store_true"); s.set_defaults(f=cmd_fase)

    s = sp.add_parser("aprovar"); s.add_argument("id"); s.add_argument("parte"); s.add_argument("--nota"); s.set_defaults(f=cmd_aprovar)

    s = sp.add_parser("escolha"); s.add_argument("id"); s.add_argument("tipo", choices=["referencia", "modelagem"]); s.add_argument("valor")
    s.add_argument("--titulo"); s.add_argument("--link"); s.add_argument("--cor")
    s.add_argument("--delegada", action="store_true"); s.add_argument("--motivo"); s.set_defaults(f=cmd_escolha)

    s = sp.add_parser("versao"); s.add_argument("id"); s.add_argument("parte"); s.add_argument("--motivo", required=True)
    s.add_argument("--sem-cascata", action="store_true"); s.set_defaults(f=cmd_versao)

    s = sp.add_parser("preco"); s.add_argument("id"); s.add_argument("--plano", required=True); s.add_argument("--valor", required=True)
    s.add_argument("--nome"); s.set_defaults(f=cmd_preco)

    s = sp.add_parser("recurso"); s.add_argument("id"); s.add_argument("--tipo", required=True); s.add_argument("--plataforma", required=True)
    s.add_argument("--id", dest="rid", required=True); s.add_argument("--nome"); s.add_argument("--link"); s.add_argument("--parte")
    s.set_defaults(f=cmd_recurso)
    s = sp.add_parser("recursos"); s.add_argument("id"); s.add_argument("--tipo"); s.add_argument("--plataforma"); s.set_defaults(f=cmd_recursos)

    s = sp.add_parser("link"); s.add_argument("id"); s.add_argument("--nome", required=True); s.add_argument("--url", default="")
    s.add_argument("--status", default="ativo", choices=["ativo", "inativo", "rascunho"]); s.set_defaults(f=cmd_link)

    s = sp.add_parser("entrega"); s.add_argument("id"); s.add_argument("etapa", choices=["amostra", "final", "verificada"])
    s.add_argument("--nota"); s.add_argument("--link"); s.add_argument("--acesso-testado", action="store_true"); s.set_defaults(f=cmd_entrega)

    s = sp.add_parser("pendencia"); s.add_argument("id"); s.add_argument("texto"); s.add_argument("--origem")
    s.add_argument("--resolver", action="store_true"); s.set_defaults(f=cmd_pendencia)

    s = sp.add_parser("caminho"); s.add_argument("id"); s.add_argument("parte", choices=ORDEM); s.set_defaults(f=cmd_caminho)
    s = sp.add_parser("atual"); s.add_argument("id", nargs="?"); s.set_defaults(f=cmd_atual)
    s = sp.add_parser("lista"); s.set_defaults(f=cmd_lista)
    s = sp.add_parser("indice"); s.set_defaults(f=cmd_indice)
    s = sp.add_parser("migrar"); s.add_argument("pasta"); s.set_defaults(f=cmd_migrar)
    s = sp.add_parser("decisao"); s.add_argument("id"); s.add_argument("--tema", required=True); s.add_argument("--valor", required=True)
    s.add_argument("--motivo"); s.set_defaults(f=cmd_decisao)
    s = sp.add_parser("decisoes"); s.add_argument("id"); s.set_defaults(f=cmd_decisoes)
    s = sp.add_parser("flows"); s.set_defaults(f=cmd_flows)
    s = sp.add_parser("exportar"); s.add_argument("id"); s.add_argument("--saida"); s.set_defaults(f=cmd_exportar)
    s = sp.add_parser("importar"); s.add_argument("zip"); s.add_argument("--substituir", action="store_true"); s.set_defaults(f=cmd_importar)

    a = ap.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
