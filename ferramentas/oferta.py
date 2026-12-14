#!/usr/bin/env python3
"""Estado de cada oferta da agência: um id estável, um índice legível e versões por parte.

Tudo roda na raiz do repositório. Exemplos:

  python ferramentas/oferta.py nova atlas-fisio-mx --nome "Atlas de Fisioterapia" --entrada nicho "atlas fisioterapia" --mercado MX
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
  python ferramentas/oferta.py material atlas-fisio-mx --tipo capa --arquivo ~/Downloads/capa.png
  python ferramentas/oferta.py material atlas-fisio-mx --tipo amostra --arquivo p1.png --arquivo p2.png --arquivo p3.png
  python ferramentas/oferta.py material atlas-fisio-mx --tipo produto --link https://drive... --nota "o produto está pronto"
  python ferramentas/oferta.py material atlas-fisio-mx                  # o que o operador já mandou e o que falta
  python ferramentas/oferta.py campanha atlas-fisio-mx --id 1202... --nome "[ATLAS] [MX] [TSL] - TESTE"  # vincula a campanha que o operador criou
  python ferramentas/oferta.py entrega atlas-fisio-mx amostra --nota "3 páginas reais enviadas pelo operador"
  python ferramentas/oferta.py entrega atlas-fisio-mx final --nota "produto pronto, informado pelo operador"
  python ferramentas/oferta.py entrega atlas-fisio-mx verificada --link https://drive... --acesso-testado
  python ferramentas/oferta.py pendencia atlas-fisio-mx "Conta de anúncio a definir"
  python ferramentas/oferta.py caminho atlas-fisio-mx gps     # onde ficam os arquivos daquela parte
  python ferramentas/oferta.py atual [id]                    # mostra ou marca a oferta atual (oferta atual)
  python ferramentas/oferta.py lista
  python ferramentas/oferta.py migrar ofertas/<pasta-antiga> # cria oferta.json pra oferta no formato antigo
  python ferramentas/oferta.py indice                         # regera OFERTA.md de todas e o _indice.json
  python ferramentas/oferta.py decisao atlas-fisio-mx --tema cta --valor "Quero minhas fichas" --motivo "pedido do operador"
  python ferramentas/oferta.py decisoes atlas-fisio-mx        # decisões que valem só nesta oferta
  python ferramentas/oferta.py dados atlas-fisio-mx --mercado MX   # acerta dados de oferta migrada
  python ferramentas/oferta.py exportar atlas-fisio-mx        # zip da pasta inteira (histórico e versões) pra levar a outra conta
  python ferramentas/oferta.py importar privado/exportacoes/atlas-fisio-mx-2026-12-03.zip
"""
import argparse
import hashlib
import ntpath
import json
import re
import shutil
import sys
import unicodedata
import zipfile
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))


import dados as armazenamento
import uuid

def area():
    # Exemplos e testes podem injetar uma raiz isolada.
    return armazenamento.raiz() if RAIZ == armazenamento.RAIZ else RAIZ

def pasta_ofertas():
    base = area() / "ofertas"
    if not base.resolve().is_relative_to(area().resolve()):
        raise SystemExit("Diretório de ofertas fora da área privada.")
    base.mkdir(parents=True, exist_ok=True)
    return base


# ---------------------------------------------------------------- partes da oferta
# ordem do fluxo, onde fica, quem é o dono e de quem depende.
# "manual": parte feita pelo operador fora da agência (o entregável). Anda em paralelo e nunca trava a esteira:
# a agência não espera por ela em "De onde continuar"; o que falta aparece em "Material (produção sua)".
OPERADOR = "operador"
PARTES = {
    "referencia":          {"nome": "Referência escolhida", "caminhos": ["01-referencia/"], "agente": "minerador", "deps": []},
    "raio-x":              {"nome": "Raio-X da original", "caminhos": ["02-raio-x/raio-x.md"], "agente": "analista-de-oferta", "deps": ["referencia"]},
    "modelagens":          {"nome": "10 modelagens", "caminhos": ["03-modelagens/modelagens.md"], "agente": "gerador-de-ideias", "deps": ["raio-x"]},
    "modelagem-escolhida": {"nome": "Modelagem escolhida", "caminhos": ["03-modelagens/escolhida.md"], "agente": "gerador-de-ideias", "deps": ["modelagens"], "decisao": True},
    "gps":                 {"nome": "GPS do público", "caminhos": ["04-gps/"], "agente": "gps-da-oferta", "deps": ["modelagem-escolhida"]},
    "ficha":               {"nome": "Ficha comercial", "caminhos": ["05-ficha/ficha.md"], "agente": "estrategista-de-oferta", "deps": ["gps"], "decisao": True},
    "plano-de-midia":      {"nome": "Plano de mídia", "caminhos": ["11-campanha/plano-de-midia.md"], "agente": "gestor-de-trafego", "deps": ["ficha"]},
    "produto":             {"nome": "Material (produção do operador)", "caminhos": ["06-produto/"], "agente": OPERADOR, "deps": ["ficha"], "manual": True},
    "checkout":            {"nome": "Cadastro e checkout", "caminhos": ["08-checkout/checkout.md"], "agente": "cadastro-de-produto", "deps": ["ficha"]},
    "pagina":              {"nome": "Página de vendas", "caminhos": ["07-pagina/"], "agente": "construtor-de-pagina", "deps": ["ficha", "gps", "checkout"]},
    "organico":            {"nome": "Pesquisa de ganchos", "caminhos": ["10-anuncios/organico.md", "10-anuncios/organico.json"], "agente": "pesquisador-organico", "deps": ["ficha"]},
    "copy-anuncios":       {"nome": "Copy dos anúncios", "caminhos": ["10-anuncios/copy-anuncios.md", "10-anuncios/roteiros.json"], "agente": "copywriter-anuncio", "deps": ["ficha", "gps", "organico", "plano-de-midia"]},
    "fundos-tiktok":       {"nome": "Fundos orgânicos do TikTok", "caminhos": ["10-anuncios/fundos-tiktok.json"], "agente": "criativos", "deps": ["copy-anuncios"]},
    "broll":               {"nome": "Montagem das cenas e apoios", "caminhos": ["10-anuncios/broll/"], "agente": "diretor-de-brolls", "deps": ["copy-anuncios", "fundos-tiktok"]},
    "criativos":           {"nome": "Criativos", "caminhos": ["10-anuncios/criativos/"], "agente": "criativos", "deps": ["copy-anuncios", "fundos-tiktok", "broll"]},
    "revisao":             {"nome": "Revisão", "caminhos": ["12-revisao/revisao.md"], "agente": "revisor", "deps": ["checkout", "pagina", "copy-anuncios", "criativos", "plano-de-midia"]},
    "montagem":            {"nome": "Pacote de montagem manual (Meta)", "caminhos": ["11-campanha/anuncios.json", "11-campanha/montagem-manual.md"],
                            "agente": "gestor-de-trafego", "deps": ["plano-de-midia", "revisao"]},
    "resultados":          {"nome": "Resultados e decisões", "caminhos": ["13-resultados/"], "agente": "gestor-de-trafego", "deps": ["montagem"]},
}
ORDEM = list(PARTES)
MANUAIS = [p for p, i in PARTES.items() if i.get("manual")]

# partes que deixaram de existir no fluxo (ficam só no histórico das ofertas antigas, nunca são recriadas)
PARTES_ANTIGAS = {"campanha": "Campanha montada pela agência (fluxo antigo)"}

# material que o operador manda: tipo -> subpasta em 06-produto/ e partes da agência que usam aquele material
MATERIAL = {
    "capa":    {"pasta": "capa", "rotulo": "Capa", "usam": ["pagina", "criativos", "checkout"],
                "sem_ele": "mockups (página, criativos e checkout) ficam pendentes"},
    "amostra": {"pasta": "amostras", "rotulo": "Páginas de amostra reais", "usam": ["pagina", "criativos"],
                "sem_ele": "galeria \"por dentro\" e demonstrações nos criativos ficam pendentes"},
    "produto": {"pasta": "final", "rotulo": "Produto final (arquivo ou link)", "usam": ["checkout"],
                "sem_ele": "entregável do checkout fica pendente; a oferta não pode vender"},
    "bonus":   {"pasta": "bonus", "rotulo": "Bônus (arquivos ou capas)", "usam": ["pagina", "criativos", "checkout"],
                "sem_ele": "capas dos bônus e mockup do kit ficam pendentes"},
    "outro":   {"pasta": "outros", "rotulo": "Outros (prints, vídeos do material)", "usam": ["criativos"], "sem_ele": ""},
}

# formato antigo (até nov/2026): arquivos soltos na raiz da pasta da oferta
LEGADO = {
    "raio-x": ["raio-x.md"], "modelagens": ["ideias.md", "modelagem.md"], "gps": ["publico.md"],
    "ficha": ["ficha.md"], "produto": ["produto/"], "pagina": ["pagina-copy.md", "pagina/"],
    "copy-anuncios": ["copy-anuncios.md"], "organico": ["organico.md"],
    "broll": ["10-anuncios/broll/plano.md"], "criativos": ["criativos/", "criativos.md"], "revisao": ["revisao.md"],
}
LEGADO_ANTIGAS = {"campanha": ["campanha.md"]}

ESTADOS = ["pendente", "em_andamento", "aguardando_operador", "concluida", "aprovada", "desatualizada",
           "bloqueada", "nao_se_aplica"]
FEITO = {"concluida", "aprovada", "nao_se_aplica"}
ROTULO = {"pendente": "pendente", "em_andamento": "em andamento", "aguardando_operador": "esperando o operador",
          "concluida": "concluída", "aprovada": "aprovada", "desatualizada": "revisar (algo antes mudou)",
          "bloqueada": "bloqueada", "nao_se_aplica": "não se aplica"}


def agora():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def slugify(txt):
    t = unicodedata.normalize("NFKD", txt).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:60] or "oferta"


def sem_acento(txt):
    return unicodedata.normalize("NFKD", str(txt)).encode("ascii", "ignore").decode().lower()


# ---------------------------------------------------------------- leitura e gravação
def identificador_reservado(oid):
    # A pasta precisa ser portátil mesmo quando criada fora do Windows.
    if hasattr(ntpath, "isreserved"):
        return ntpath.isreserved(oid)
    from pathlib import PureWindowsPath
    return PureWindowsPath(oid).is_reserved()


def pasta(oid):
    if not re.fullmatch(r"(?:_exemplo-)?[A-Za-z0-9][A-Za-z0-9_.-]*", oid) or oid.endswith(".") or identificador_reservado(oid):
        raise SystemExit("Identificador de oferta inválido.")
    base = pasta_ofertas()
    p = base / oid
    if p.resolve().parent != base.resolve() or p.is_symlink():
        raise SystemExit("Pasta inválida.")
    return p


def carregar(oid):
    arq = pasta(oid) / "oferta.json"
    if not arq.exists():
        raise SystemExit(f"Oferta '{oid}' não encontrada (sem {arq}). Use 'encontrar' ou 'migrar'.")
    return normalizar(json.loads(arq.read_text(encoding="utf-8")))


def assinatura_texto(arquivo):
    """Não invalida o aceite por troca de CRLF/LF ou de BOM entre computadores."""
    if not arquivo.is_file():
        return None
    texto = arquivo.read_text("utf-8-sig").strip()
    return hashlib.sha256(texto.encode("utf8")).hexdigest() if texto else None


def normalizar(o):
    """Põe uma oferta de qualquer época no fluxo atual sem apagar nada do que ela já tem.

    - parte nova que a oferta não tinha (ex.: pacote de montagem) entra como pendente;
    - a parte antiga "campanha" (montada pela agência) fica guardada em partes_antigas, com o estado e os
      caminhos que tinha; se ela existiu, o pacote de montagem manual vira "não se aplica";
    - o material pendente passa a ser do operador (o produtor do material saiu da agência).
    """
    partes = o.setdefault("partes", {})
    antigas = o.setdefault("partes_antigas", {})
    for nome in list(partes):
        if nome in PARTES_ANTIGAS:
            antigas[nome] = partes.pop(nome)
    sem_fundos = "fundos-tiktok" not in partes
    legado_sem_broll = "broll" not in partes
    for nome, info in PARTES.items():
        if nome not in partes:
            partes[nome] = {"estado": "pendente", "versao": 1, "aprovada": None, "agente": info["agente"], "versoes": []}
    if sem_fundos and (partes["broll"]["estado"] in FEITO or partes["criativos"]["estado"] != "pendente"):
        partes["fundos-tiktok"].update(estado="nao_se_aplica", nota="Lote anterior à pesquisa separada de fundos.")
    if legado_sem_broll and partes["criativos"]["estado"] != "pendente":
        partes["broll"].update(estado="nao_se_aplica", nota="Criação iniciada antes da etapa de B-roll.")
    if partes["montagem"]["estado"] == "pendente" and antigas.get("campanha", {}).get("estado") not in (None, "pendente"):
        partes["montagem"].update(estado="nao_se_aplica",
                                  nota="campanha desta oferta foi montada pela agência no fluxo antigo (ver 11-campanha/campanha.md)")
    prod = partes.get("produto", {})
    if prod.get("estado") not in FEITO and prod.get("agente") != OPERADOR:
        prod["agente"] = OPERADOR
    o.setdefault("material", [])
    ficha = partes["ficha"]
    if ficha["estado"] == "aprovada" and ficha.get("assinatura_aprovada"):
        atual = assinatura_texto(pasta(o["id"]) / "05-ficha/ficha.md")
        if atual != ficha["assinatura_aprovada"]:
            ficha.update(estado="desatualizada", nota="Ficha alterada após o aceite. Solicite nova aprovação.")
            marcar_dependentes(o, "ficha", "ficha alterada após o aceite")
    return o


def campanhas_vinculadas(o):
    return [r for r in o.get("recursos", []) if r.get("plataforma") == "meta" and r.get("tipo") == "campanha"]


def material_faltando(o):
    """O que o operador ainda não mandou, com o que fica pendente na agência por causa disso."""
    tem = {m.get("tipo") for m in o.get("material", [])}
    ent = o.get("entrega") or {}
    falta = []
    for tipo in ("capa", "amostra", "produto", "bonus"):
        if tipo in tem or (tipo == "amostra" and ent.get("amostra_pronta")) or (tipo == "produto" and ent.get("produto_final_pronto")):
            continue
        falta.append((tipo, MATERIAL[tipo]["rotulo"], MATERIAL[tipo]["sem_ele"]))
    return falta


def salvar(o, msg_hist=None):
    o["atualizada"] = agora()
    if msg_hist:
        o.setdefault("historico", []).append({"quando": o["atualizada"], "o_que": msg_hist})
        with (pasta(o["id"]) / "historico.md").open("a", encoding="utf-8") as f:
            f.write(f"- {o['atualizada'][:16].replace('T', ' ')} · {msg_hist}\n")
    armazenamento.gravar((pasta(o["id"]) / "oferta.json"), json.dumps(o, ensure_ascii=False, indent=2) + "\n")
    escrever_indice_oferta(o)
    atualizar_indice_geral()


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
    """Priorize tarefas liberadas. Exiba o bloqueio quando esgotar o trabalho independente."""
    espera = []
    prontas = []
    prioridade = ("em_andamento", "desatualizada", "pendente")
    for p in ORDEM:
        estado = o["partes"][p]["estado"]
        if p in MANUAIS or estado in FEITO:
            continue
        if estado in ("aguardando_operador", "bloqueada"):
            espera.append(p)
        elif all(o["partes"][d]["estado"] in FEITO for d in PARTES[p]["deps"]):
            prontas.append(p)
    if prontas:
        return min(prontas, key=lambda p: prioridade.index(o["partes"][p]["estado"]))
    return next((p for p in espera if o["partes"][p]["estado"] == "aguardando_operador"),
                espera[0] if espera else None)


MAPA_LOCAL = "00-gestao/mercado.md"
COMPARACAO = "01-referencia/arbitragem.md"


def invalidar_mercado(o):
    """Preserve os arquivos para consulta, mas não aceite o conteúdo anterior como nova análise."""
    o["mercado_anterior"] = {rel: assinatura_texto(pasta(o["id"]) / rel)
                            for rel in (MAPA_LOCAL, COMPARACAO)}


def passagem_mercado(o):
    """Orientação entre o raio-X e as modelagens. País estrangeiro por si só não é gatilho."""
    if o["partes"]["raio-x"]["estado"] not in FEITO or o["partes"]["modelagens"]["estado"] in FEITO:
        return None
    def atualizado(rel):
        assinatura = assinatura_texto(pasta(o["id"]) / rel)
        return assinatura and assinatura != o.get("mercado_anterior", {}).get(rel)

    origem = (o.get("origem") or "").strip().upper()
    destino = (o.get("mercado") or "").strip().upper()
    if not destino:
        if o.get("comparar_destinos"):
            if not atualizado(COMPARACAO):
                return ("cacador-de-oportunidades-internacionais", "Comparar destinos em 01-referencia/arbitragem.md")
            return (OPERADOR, "Definir o destino da comparação e registrar com dados --mercado")
        if o.get("localizar"):
            return (OPERADOR, "Definir o destino da adaptação com dados --mercado")
    elif o.get("localizar") or (origem and origem != destino):
        if not atualizado(MAPA_LOCAL):
            return ("expansao-internacional", f"Adaptar para {destino} em 00-gestao/mercado.md")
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
              f"| Venda / mídia / recebimento | {o.get('moeda') or '?'} / {o.get('moeda_midia') or '?'} / {o.get('moeda_recebimento') or '?'} |",
              f"| Fuso da conta | {o.get('fuso') or 'a confirmar'} |",
              f"| Canal | {o.get('canal') or 'a definir'} |",
              f"| Começou com | {o.get('entrada', {}).get('tipo', '')}: {o.get('entrada', {}).get('valor', '')} |",
              f"| Criada / atualizada | {o.get('criada', '')[:16].replace('T', ' ')} / {o.get('atualizada', '')[:16].replace('T', ' ')} |",
              ""]
    linhas += ["## De onde continuar", ""]
    passagem = passagem_mercado(o) if p == "modelagens" else None
    if passagem:
        linhas.append(f"**{passagem[1]}** (antes das modelagens, dono: `{passagem[0]}`)")
    elif p == "resultados" and not campanhas_vinculadas(o) and o["partes"]["resultados"]["estado"] == "pendente":
        linhas.append("**Pacote pronto. Próximo passo é seu:** criar a campanha no Gerenciador de Anúncios com "
                      "`11-campanha/montagem-manual.md` e mandar o ID (\"já subi a campanha, esse é o ID\"). "
                      "Aí o `gestor-de-trafego` vincula e lê os resultados.")
    elif p:
        info = o["partes"][p]
        motivo = info.get("bloqueio") or info.get("nota") or ""
        linhas.append(f"**{PARTES[p]['nome']}** ({ROTULO[info['estado']]}, dono: `{info.get('agente') or PARTES[p]['agente']}`)"
                      + (f": {motivo}" if motivo else ""))
    else:
        linhas.append("Tudo feito. Próximo passo: acompanhar resultados com o gestor de tráfego.")
    linhas.append("")

    d = o.get("decisoes", {})
    if o.get("origem"):
        linhas.append(f"Mercado de origem da referência: {o['origem']}")
    linhas += ["## Decisões do operador", ""]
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
    for nome, info in (o.get("partes_antigas") or {}).items():
        arquivos = " ".join(f"`{c}`" for c in info.get("caminhos") or LEGADO_ANTIGAS.get(nome, []) or ["11-campanha/campanha.md"])
        linhas.append(f"| {PARTES_ANTIGAS.get(nome, nome)} | {ROTULO.get(info.get('estado'), info.get('estado', ''))} (histórico) | "
                      f"v{info.get('versao', 1)} | | {arquivos} | {info.get('agente', '')} | {(info.get('nota') or '').replace('|', '/')} |")
    linhas.append("")

    linhas += ["## Material (produção sua, em paralelo)", "",
               "Coloque os arquivos em `06-produto/` (`capa/`, `amostras/`, `final/`, `bonus/`) ou mande o link, "
               "e registre com `python ferramentas/oferta.py material <id> --tipo ...`. A agência usa o que você mandou "
               "pra mockups, galeria, demonstrações e criativos, e atualiza as peças que dependem disso.", ""]
    for m in o.get("material", []):
        onde = m.get("arquivo") or m.get("link") or ""
        linhas.append(f"- [x] {MATERIAL.get(m.get('tipo'), {}).get('rotulo', m.get('tipo'))}: `{onde}`"
                      + (f" · {m['nota']}" if m.get("nota") else "") + f" ({m.get('quando', '')[:10]})")
    for _tipo, rot, sem in material_faltando(o):
        linhas.append(f"- [ ] {rot}: ainda não recebido" + (f" ({sem})" if sem else ""))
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

    linhas += ["## Campanha na Meta (criada por você)", ""]
    pacote = pasta(o["id"]) / "11-campanha" / "montagem-manual.md"
    linhas.append("- Pacote pra montar: " + ("`11-campanha/montagem-manual.md`" if pacote.exists() else "ainda não gerado")
                  + f" ({ROTULO[o['partes']['montagem']['estado']]})")
    camps = campanhas_vinculadas(o)
    linhas += [f"- Campanha vinculada pra análise: `{c['id']}` {c.get('nome', '')}".rstrip() for c in camps] or \
              ["- Nenhuma campanha vinculada ainda (depois de criar, mande o ID)"]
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

    try:
        import aprendizado
        linhas += aprendizado.secao_oferta_md(o["id"])
    except Exception as e:  # pragma: no cover
        linhas += ["## Aprendizado", "", f"- não consegui ler o histórico de aprendizado: {e}", ""]

    try:
        import jornada
        linhas += jornada.secao_oferta_md(o)
    except Exception as e:  # pragma: no cover
        linhas += ["## Escada comercial", "", f"- não consegui ler a escada: {e}", ""]

    try:
        import metricas
        st = metricas.resumo_status(o["id"])
        if st:
            linhas += ["## Métricas diárias (dados no armazenamento privado)", "",
                       f"- Última sincronização boa da Meta: {st['ultima_sync'] or 'nunca'}"
                       + (f" · cobre {st['cobre'][0]} a {st['cobre'][1]}" if st.get("cobre") else ""),
                       f"- Dias pendentes: {st['dias_pendentes']} · dias a reconsultar (janela de atribuição e confirmação): {st['reconsultar']}"
                       + (f" · última tentativa falhou: {st['falha'][:120]}" if st.get("falha") else ""),
                       f"- Perguntas: `python ferramentas/metricas.py ranking --oferta {o['id']}`, `historia <anúncio>`, `diario <anúncio>`", ""]
    except Exception as e:  # pragma: no cover
        linhas += ["## Métricas diárias", "", f"- não consegui ler as métricas: {e}", ""]

    linhas += ["## Histórico recente (completo em `historico.md`)", ""]
    linhas += [f"- {h['quando'][:16].replace('T', ' ')} · {h['o_que']}" for h in o.get("historico", [])[-12:]] or ["- vazio"]
    (pasta(o["id"]) / "OFERTA.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")


def resumo_para_indice(o):
    o = normalizar(o)
    p = proxima(o)
    info = o["partes"].get(p, {}) if p else {}
    r = {"id": o["id"], "nome": o.get("nome") or o["id"], "mercado": o.get("mercado", ""), "canal": o.get("canal", ""),
         "fase": PARTES[p]["nome"] if p else "concluída", "parte": p or "",
         "estado": info.get("estado", "concluida"), "agente": info.get("agente") or (PARTES[p]["agente"] if p else ""),
         "bloqueio": info.get("bloqueio", "") if info.get("estado") in ("bloqueada", "aguardando_operador") else "",
         "atualizada": o.get("atualizada", ""),
         "feitas": sum(1 for k in ORDEM if k not in MANUAIS and o["partes"][k]["estado"] in FEITO),
         "total": sum(1 for k in ORDEM if k not in MANUAIS),
         "material_falta": [rot for _t, rot, _s in material_faltando(o)],
         "campanhas": [c["id"] for c in campanhas_vinculadas(o)]}
    if p == "modelagens" and (passagem := passagem_mercado(o)):
        r["agente"], r["fase"] = passagem
        if r["agente"] == OPERADOR:
            r["estado"] = "aguardando_operador"
    try:
        import aprendizado
        ap = aprendizado.resumo(o["id"])
        if ap:
            r["aprendizado"] = {"registros": ap["registros"], "erros_abertos": ap["erros_abertos"], "erros": ap["erros"][:3],
                                "ultimo": ap["ultimos"][-1] if ap["ultimos"] else "", "no_ar": ap["no_ar"][:6]}
    except Exception:
        pass
    try:
        import metricas
        st = metricas.resumo_status(o["id"])
        if st:
            r["metricas"] = st
    except Exception:
        pass
    pend = [x for x in (o.get("escada") or {}).get("sugestoes", []) if x.get("estado") == "pendente"]
    if pend:
        r["escada_pendente"] = [f"{x['id']} {x['texto']}"[:120] for x in pend]
    if p == "resultados" and not r["campanhas"] and info.get("estado") == "pendente":
        r.update(fase="Pacote pronto: subir a campanha", estado="aguardando_operador", agente=OPERADOR,
                 bloqueio="criar a campanha no Gerenciador com 11-campanha/montagem-manual.md e mandar o ID")
    return r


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
    armazenamento.gravar(arq, json.dumps(dados, ensure_ascii=False, indent=2) + "\n")
    return dados


# ---------------------------------------------------------------- comandos
IDIOMA_POR_MERCADO = {"BR": "pt-BR", "MX": "es-MX", "LATAM": "es", "US": "es", "EUA": "es", "AR": "es-AR", "CO": "es", "CL": "es", "PE": "es"}


def nova_estrutura(oid, nome, entrada_tipo, entrada_valor, mercado, idioma):
    idioma = idioma or IDIOMA_POR_MERCADO.get((mercado or "").upper(), "")
    p = pasta(oid)
    if (p / "oferta.json").exists():
        raise SystemExit(f"Já existe a oferta '{oid}'. Use 'estado {oid}' pra retomar.")
    modelo = RAIZ / "ferramentas" / "modelos" / "oferta"
    if modelo.exists():
        shutil.copytree(modelo, p, dirs_exist_ok=True)
    for info in PARTES.values():
        for c in info["caminhos"]:
            alvo = (p / c) if c.endswith("/") else (p / c).parent
            alvo.mkdir(parents=True, exist_ok=True)
    for m in MATERIAL.values():
        (p / "06-produto" / m["pasta"]).mkdir(parents=True, exist_ok=True)
    o = {"id": oid, "nome": nome or oid, "aliases": [], "criada": agora(), "atualizada": agora(),
         "mercado": mercado, "idioma": idioma, "canal": "direct",
         "entrada": {"tipo": entrada_tipo, "valor": entrada_valor},
         "decisoes": {}, "planos": {}, "links": [], "recursos": [], "entrega": {}, "material": [], "pendencias": [], "historico": [],
         "partes": {k: {"estado": "pendente", "versao": 1, "aprovada": None, "agente": v["agente"], "versoes": []}
                    for k, v in PARTES.items()}}
    if entrada_tipo in ("link", "material"):
        o["decisoes"]["referencia"] = {"valor": entrada_valor, "link": entrada_valor if entrada_valor.startswith("http") else "",
                                      "quando": agora(), "delegada": False, "origem": "enviada pelo operador"}
        o["partes"]["referencia"]["estado"] = "concluida"
    return o


def cmd_nova(a):
    oid = slugify(a.id)
    moedas = {c: getattr(a,c).strip().upper() for c in ("moeda","moeda_midia","moeda_recebimento")}
    if any(v and not re.fullmatch("[A-Z]{3}",v) for v in moedas.values()):
        raise SystemExit("Use códigos de moeda de três letras.")
    if a.entrada[0] in ("link", "material") and not a.entrada[1].strip():
        raise SystemExit("Informe a referência recebida.")
    if a.fuso:
        from zoneinfo import ZoneInfo
        try:
            ZoneInfo(a.fuso)
        except (ValueError, KeyError):
            raise SystemExit("Fuso IANA inválido ou tzdata ausente.")
    if a.comparar_destinos and (not a.origem or a.mercado):
        raise SystemExit("Para comparar destinos, indique --origem e deixe --mercado para a escolha.")
    o = nova_estrutura(oid, a.nome, a.entrada[0], a.entrada[1], a.mercado, a.idioma)
    o.update(moedas, fuso=a.fuso, canal=a.canal, origem=a.origem,
             comparar_destinos=a.comparar_destinos, localizar=a.localizar)
    if a.canal == "whatsapp":
        o["partes"]["pagina"].update(estado="nao_se_aplica", nota="WhatsApp direto")
        o["partes"]["checkout"].update(caminhos=["09-whatsapp/fluxo.md"], agente="especialista-x1")
    for sub in ("00-gestao", "09-whatsapp", "10-anuncios/validados", "10-anuncios/variacoes",
                "13-resultados/fontes", "13-resultados/analises", "14-aprendizado"):
        (pasta(oid) / sub).mkdir(exist_ok=True,parents=True)
    (pasta(oid) / "historico.md").write_text(f"# Histórico: {oid}\n\n", encoding="utf-8")
    salvar(o, f"oferta criada a partir de {a.entrada[0]}: {a.entrada[1]}")
    anterior = json.loads((pasta_ofertas() / "_indice.json").read_text(encoding="utf-8")).get("atual", "") if (pasta_ofertas() / "_indice.json").exists() else ""
    if a.nao_marcar_atual:
        atualizar_indice_geral(atual=anterior or oid)
    else:
        atualizar_indice_geral(atual=oid)
        if anterior and anterior != oid:
            print(f"(oferta atual trocada de {anterior} pra {oid}; use --nao-marcar-atual pra manter)", file=sys.stderr)
    print(oid)


def todas():
    for oj in sorted(pasta_ofertas().glob("*/oferta.json")):
        if not oj.parent.name.startswith("_"):
            yield normalizar(json.loads(oj.read_text(encoding="utf-8")))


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
    legado = area() / "privado" / "legado" / "ofertas-antigas.md"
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
    # grava a oferta já no formato atual (partes novas, campanha antiga no histórico), sem mexer em "atualizada"
    armazenamento.gravar((pasta(o["id"]) / "oferta.json"), json.dumps(o, ensure_ascii=False, indent=2) + "\n")
    escrever_indice_oferta(o)
    print((pasta(o["id"]) / "OFERTA.md").read_text(encoding="utf-8"))
    if o["partes"]["ficha"]["estado"] == "aprovada":
        _aviso_prompt(o["id"], retomada=True)


def _aviso_prompt(oid, retomada=False):
    alvo = pasta(oid) / "06-produto" / "prompt-codex.md"
    try:
        existe = alvo.is_file() and bool(alvo.read_text(encoding="utf-8-sig").strip())
    except (OSError, UnicodeError):
        print(f"Não consegui ler {alvo}. Confira o arquivo antes de substituir.", file=sys.stderr)
        return
    if retomada and existe:
        return
    acao = "Revise" if existe else "Gere"
    print(f"{acao} {alvo} conforme referencias/entregavel-codex.md. "
          "Confira a sequência diária e as notificações no arquivo antes de entregar.", file=sys.stderr)


def conferir_saida(o, parte):
    if o.get("legado"):
        return
    caminhos = {
        "raio-x": "02-raio-x/raio-x.md", "modelagens": "03-modelagens/modelagens.md",
        "gps": "04-gps/gps.md", "ficha": "05-ficha/ficha.md",
        "checkout": "09-whatsapp/fluxo.md" if o.get("canal") == "whatsapp" else "08-checkout/checkout.md",
        "pagina": "07-pagina/site/index.html", "organico": "10-anuncios/organico.md",
        "broll": "10-anuncios/broll/plano.md",
        "copy-anuncios": "10-anuncios/copy-anuncios.md", "criativos": "10-anuncios/criativos/criativos.md",
        "plano-de-midia": "11-campanha/plano-de-midia.md", "revisao": "12-revisao/revisao.md",
        "montagem": "11-campanha/montagem-manual.md",
    }
    rel = caminhos.get(parte)
    if not rel:
        return
    arq = pasta(o["id"]) / rel
    modelo = RAIZ / "ferramentas/modelos/oferta" / rel
    if not arq.is_file() or not arq.read_text("utf8").strip() or (
            modelo.is_file() and arq.read_text("utf8").strip() == modelo.read_text("utf8").strip()):
        raise SystemExit(f"Falta preencher {rel} antes de concluir {parte}.")


def exigir_dependencias(o, parte, *, inicio=False):
    deps = PARTES[parte]["deps"]
    if inicio and parte in ("pagina", "copy-anuncios"):
        # A prévia e a pesquisa da copy avançam antes do checkout e do ranking.
        deps = ["ficha"]
    faltam = []
    for d in deps:
        estado = o["partes"][d]["estado"]
        if (estado not in FEITO or (d in ("ficha", "modelagem-escolhida") and estado != "aprovada")
                or (d == "referencia" and not o["decisoes"].get("referencia") and not o.get("legado"))):
            faltam.append(d)
    if faltam:
        raise SystemExit("Dependências pendentes: " + ", ".join(faltam))
    if parte == "modelagens" and (passagem := passagem_mercado(o)):
        raise SystemExit(f"{passagem[0]}: {passagem[1]} antes das modelagens.")
    if parte == "gps" and not o.get("legado"):
        escolhida = pasta(o["id"]) / "03-modelagens/escolhida.md"
        assinatura = assinatura_texto(escolhida)
        if not assinatura or assinatura == o["decisoes"].get("modelagem", {}).get("substitui_assinatura"):
            raise SystemExit("Falta copiar a modelagem para 03-modelagens/escolhida.md.")
    if parte == "resultados" and not campanhas_vinculadas(o):
        raise SystemExit("Vincule a campanha do operador antes de registrar resultados.")


def cmd_fase(a):
    o = carregar(a.id)
    if a.parte in PARTES_ANTIGAS:
        raise SystemExit("A parte 'campanha' saiu do fluxo: a agência não cria campanha na Meta. Use 'montagem' (pacote pra você "
                         "montar no Gerenciador) ou 'campanha <id> --id <id>' pra vincular a campanha que você criou.")
    if a.parte not in PARTES:
        raise SystemExit(f"Parte desconhecida: {a.parte}. Partes: {', '.join(ORDEM)}")
    info = o["partes"][a.parte]
    x1 = a.parte == "pagina" and o.get("canal") == "whatsapp"
    if x1 and a.estado != "nao_se_aplica":
        raise SystemExit("Para X1, registre o fluxo em checkout.")
    canais = getattr(a, "canais_mineracao", None)
    if canais:
        if a.parte != "referencia" or a.estado != "em_andamento":
            raise SystemExit("Indique os canais ao iniciar a mineração da referência.")
        info["canais_mineracao"] = list(dict.fromkeys(canais))
        info.pop("ofertas_por_canal", None)
    if (a.parte == "referencia" and a.estado == "aguardando_operador"
            and not o["decisoes"].get("referencia")):
        import mineracao
        arquivo = pasta(o["id"]) / "01-referencia" / "mineracao.json"
        try:
            info["ofertas_por_canal"] = mineracao.exigir(arquivo, info.get("canais_mineracao"))
        except (OSError, ValueError) as e:
            raise SystemExit(f"Confira 01-referencia/mineracao.json. {e}") from e
    if a.estado == "bloqueada" and not a.bloqueio.strip():
        raise SystemExit("Informe o motivo exato com --bloqueio.")
    if a.estado == "nao_se_aplica" and not x1:
        if a.parte not in ("organico", "broll") or not (a.nota or "").strip():
            raise SystemExit("Só dispense pesquisa orgânica ou B-roll com --nota e o motivo.")
    if a.estado in ("concluida", "aprovada"):
        if a.parte == "modelagem-escolhida" or (
                a.parte == "referencia" and not o["decisoes"].get("referencia")):
            raise SystemExit("Registre a decisão com escolha referencia ou escolha modelagem.")
        if a.parte == "ficha" and a.cmd != "aprovar":
            raise SystemExit("Use aprovar <id> ficha após o aceite do operador.")
        exigir_dependencias(o, a.parte)
        conferir_saida(o, a.parte)
        if a.parte in ("copy-anuncios", "fundos-tiktok", "criativos"):
            import criativos
            import fundos
            import roteiros
            import video_hd
            base = pasta(o["id"])
            try:
                if a.parte == "copy-anuncios":
                    roteiros.lote(base, o)
                    info["exige_estrategia"] = True
                elif a.parte == "fundos-tiktok":
                    resumo = fundos.ler(base)
                    if resumo["faltam"]:
                        a.estado = "em_andamento"
                        a.bloqueio = ""
                        a.nota = (f"TikTok: {resumo['aprovados']}/{resumo['meta']} aprovados. "
                                  f"Agente 12, continue a busca. Faltam {resumo['faltam']}. "
                                  f"{resumo['proxima_busca']}")
                        print(a.nota)
                    else:
                        a.nota = f"TikTok: {resumo['aprovados']} fundos aprovados em 1080p ou superior. {a.nota or ''}".strip()
                else:
                    if o["partes"]["fundos-tiktok"]["estado"] != "nao_se_aplica":
                        fundos.exigir_banco(base)
                        legado = not o["partes"]["copy-anuncios"].get("exige_estrategia")
                        textos = roteiros.lote(base, o, aceitar_legado=legado)
                    else:
                        textos = []  # Lote legado já iniciado.
                    cortes = criativos.executar("conferir", o["id"])["cortes"]
                    finais = video_hd.entregas(base)
                    sem_fontes = set(finais) - {c["peca"] for c in cortes}
                    sem_render = {r["peca"] for r in textos} - set(finais)
                    if sem_fontes or sem_render:
                        raise ValueError(f"Sem fontes: {sorted(sem_fontes)}. Sem exportação: {sorted(sem_render)}.")
            except (OSError, ValueError) as erro:
                raise SystemExit(f"{a.parte}: {erro}") from None
    elif a.estado in ("em_andamento", "aguardando_operador") and not PARTES[a.parte].get("manual"):
        exigir_dependencias(o, a.parte, inicio=True)
    if info["estado"] in FEITO and a.estado not in FEITO:
        marcar_dependentes(o, a.parte, f"{a.parte} reaberta")
    if a.estado in ("concluida", "aprovada") and (info.get("nota") or "").startswith("revisar:"):
        info["nota"] = ""
    info["estado"] = a.estado
    if a.agente:
        info["agente"] = a.agente
    if a.nota is not None:
        info["nota"] = a.nota
    info["bloqueio"] = a.bloqueio or ""
    info["atualizada"] = agora()
    if a.estado == "aprovada":
        info["aprovada"] = info.get("versao", 1)
        if a.parte == "ficha" and not o.get("legado"):
            info["assinatura_aprovada"] = assinatura_texto(pasta(o["id"]) / "05-ficha/ficha.md")
    if a.estado in ("concluida", "aprovada") and a.parte in ("pagina", "criativos") and not (o.get("entrega") or {}).get("amostra_pronta"):
        aviso = (f"{PARTES[a.parte]['nome']} sem amostra real do operador: galeria, demonstração e mockup ficam pendentes "
                 f"até ele mandar (nunca usar página interna inventada como amostra)")
        pendencias = o.setdefault("pendencias", [])
        if not any(x["texto"] == aviso and not x.get("resolvida") for x in pendencias):
            pendencias.append({"texto": aviso, "origem": "fase", "parte": a.parte, "quando": agora()})
        print("aviso: " + aviso, file=sys.stderr)
    elif a.estado in ("concluida", "aprovada") and a.parte in ("pagina", "criativos"):
        for x in o.get("pendencias", []):
            if (x.get("origem") == "fase" and x.get("parte") == a.parte and not x.get("resolvida")
                    and "sem amostra real do operador" in x["texto"]):
                x["resolvida"] = agora()
    if a.parte == "ficha" and a.estado == "aprovada" and o.get("escada") and not o.get("legado"):
        import jornada
        jornada.confirmar_ficha(o)
        jornada.escrever_md(o)
    salvar(o, f"{PARTES[a.parte]['nome']}: {ROTULO[a.estado]}" + (f" ({a.nota or a.bloqueio})" if (a.nota or a.bloqueio) else ""))
    print(f"{o['id']} · {a.parte} → {a.estado}")
    if a.parte == "ficha" and a.estado == "aprovada":
        _aviso_prompt(o["id"])


def cmd_aprovar(a):
    if a.parte not in PARTES:
        raise SystemExit(f"Parte desconhecida: {a.parte}")
    a.estado, a.agente, a.bloqueio = "aprovada", None, ""
    a.nota = a.nota if a.nota is not None else f"aprovada pelo operador (v{carregar(a.id)['partes'][a.parte].get('versao', 1)})"
    cmd_fase(a)


def cmd_escolha(a):
    o = carregar(a.id)
    reg = {"valor": a.valor, "titulo": a.titulo or "", "quando": agora(), "delegada": a.delegada, "motivo": a.motivo or ""}
    if not a.valor.strip():
        raise SystemExit("Informe uma escolha.")
    if a.delegada and not (a.motivo or "").strip():
        raise SystemExit("Escolha delegada precisa de --motivo (o motivo fica registrado).")
    if a.tipo == "referencia":
        reg["link"] = a.link or (a.valor if a.valor.startswith("http") else "")
        anterior = o["decisoes"].get("referencia")
        o["decisoes"]["referencia"] = reg
        o["partes"]["referencia"].update(estado="concluida", nota=reg["titulo"] or reg["valor"], bloqueio="", atualizada=agora())
        if anterior and anterior.get("valor") != a.valor:
            o.setdefault("decisoes_anteriores", []).append(anterior)
            arquivar(o, "referencia", "a referência mudou")
            marcar_dependentes(o, "referencia", "a referência mudou")
        txt = f"Oferta original escolhida: {reg['titulo'] or reg['valor']}"
    else:
        if not re.fullmatch(r"[1-9]|10", a.valor.strip()):
            raise SystemExit("Escolha uma modelagem de 1 a 10.")
        exigir_dependencias(o, "modelagem-escolhida")
        reg["numero"] = int(a.valor)
        reg["cor"] = a.cor or ""
        anterior = o["decisoes"].get("modelagem")
        if anterior and anterior.get("numero") != reg["numero"]:
            reg["substitui_assinatura"] = assinatura_texto(pasta(o["id"]) / "03-modelagens/escolhida.md")
            o.setdefault("decisoes_anteriores", []).append(anterior)
            arquivar(o, "modelagem-escolhida", f"troca da modelagem #{anterior.get('numero')} pela #{reg['numero']}")
            marcar_dependentes(o, "modelagem-escolhida", f"modelagem trocada pra #{reg['numero']}")
        elif anterior and anterior.get("substitui_assinatura"):
            reg["substitui_assinatura"] = anterior["substitui_assinatura"]
        o["decisoes"]["modelagem"] = reg
        o["partes"]["modelagem-escolhida"].update(estado="aprovada", aprovada=o["partes"]["modelagem-escolhida"].get("versao", 1), bloqueio="",
                                                  nota=f"#{reg['numero']} {reg['cor']} {reg['titulo']}".strip(), atualizada=agora())
        if reg["titulo"] and (not o.get("nome") or o["nome"] == o["id"]):
            o["nome"] = reg["titulo"]
        txt = f"Modelagem escolhida: #{reg['numero']} {reg['titulo']}".strip()
    if a.delegada:
        txt += f" (delegada ao agente: {a.motivo})"
    salvar(o, txt)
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
    if parte in ("referencia", "raio-x") and (o.get("origem") or o.get("localizar")):
        invalidar_mercado(o)
    afetadas = []
    for d in dependentes(parte):
        info = o["partes"][d]
        if d == "fundos-tiktok" and info["estado"] == "nao_se_aplica":
            info.update(estado="pendente", nota="Nova produção após lote anterior.")
        if info["estado"] in ("concluida", "aprovada", "em_andamento", "aguardando_operador"):
            info["estado"] = "desatualizada"
            info["nota"] = f"revisar: {motivo}"
            afetadas.append(d)
    return afetadas


def cmd_versao(a):
    o = carregar(a.id)
    if a.parte not in PARTES:
        raise SystemExit(f"Parte desconhecida: {a.parte}")
    if not a.motivo.strip():
        raise SystemExit("Informe o motivo da nova versão.")
    if a.parte == "pagina" and o.get("canal") == "whatsapp":
        raise SystemExit("Para X1, registre o fluxo em checkout.")
    exigir_dependencias(o, a.parte, inicio=True)
    copiados = arquivar(o, a.parte, a.motivo)
    info = o["partes"][a.parte]
    info.update(estado="em_andamento", bloqueio="", nota=f"v{info['versao']}: {a.motivo}", atualizada=agora())
    afetadas = [] if a.sem_cascata else marcar_dependentes(o, a.parte, f"{PARTES[a.parte]['nome']} foi pra v{info['versao']} ({a.motivo})")
    salvar(o, f"{PARTES[a.parte]['nome']}: nova versão v{info['versao']} ({a.motivo})")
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
    if not a.valor.strip() or not a.plano.strip():
        raise SystemExit("Informe plano e valor.")
    planos = o.setdefault("planos", {})
    plano = planos.setdefault(a.plano, {"nome": a.plano})
    antigo = plano.get("preco")
    plano["preco"] = a.valor
    if a.nome:
        plano["nome"] = a.nome
    msg = f"preço do plano {plano.get('nome', a.plano)}: {antigo or 'sem preço'} → {a.valor}"
    if antigo != a.valor and o["partes"]["ficha"]["estado"] in FEITO | {"desatualizada"}:
        arquivar(o, "ficha", msg)
        o["partes"]["ficha"].update(estado="aguardando_operador", nota=f"confirmar {msg}", atualizada=agora())
        if not antigo:
            marcar_dependentes(o, "ficha", msg)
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
                    achados.append(f"{rel.as_posix()}:{i}")
        for x in achados:
            o["pendencias"].append({"texto": f"preço antigo ({antigo}) ainda aparece em {x}", "origem": "troca de preço", "quando": agora()})
        for r in o.get("recursos", []):
            if r.get("tipo") in ("produto", "oferta", "checkout", "upsell", "order_bump", "link_pagamento"):
                o["pendencias"].append({"texto": f"conferir preço em {r.get('plataforma', '')} {r['tipo']} {r.get('id', '')} ({r.get('nome', '')})",
                                        "origem": "troca de preço", "quando": agora()})
        for parte in ("pagina", "checkout", "copy-anuncios", "fundos-tiktok", "broll", "criativos", "revisao", "montagem", "plano-de-midia"):
            if o["partes"][parte]["estado"] in ("concluida", "aprovada"):
                o["partes"][parte].update(estado="desatualizada", nota=f"revisar: {msg}")
    salvar(o, msg)
    print(msg)
    if achados:
        print("Ainda com o valor antigo:")
        print("\n".join("  " + x for x in achados))
    if any(r.get("plataforma") for r in o.get("recursos", [])):
        print("Conferir também nas plataformas (checkout, página): veja Pendências em OFERTA.md.")


def cmd_recurso(a):
    o = carregar(a.id)
    if a.plataforma == "meta" and a.tipo in ("campanha", "conjunto", "anuncio", "rascunho"):
        raise SystemExit("Campanha da Meta não entra como recurso (a /subir-campanha grava em 11-campanha/rascunho-meta.json). "
                         f"Pra ligar uma campanha que ele já criou à oferta: python ferramentas/oferta.py campanha {a.id} --id <id da campanha>")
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


def invalidar_entrega(o):
    if o.get("entrega", {}).pop("entrega_verificada", None):
        for link in o["links"]:
            if link["nome"] == "entrega":
                link["status"] = "inativo"
        for parte in ("revisao", "montagem"):
            info = o["partes"][parte]
            if info["estado"] in ("concluida", "aprovada"):
                info.update(estado="desatualizada", nota="Verificar novamente o acesso do comprador.")


def cmd_link(a):
    o = carregar(a.id)
    anterior = next((l for l in o["links"] if l["nome"] == a.nome), None)
    if anterior and (a.status != anterior["status"] or (a.url and a.url != anterior["url"])):
        if a.nome in ("produto", "entrega"):
            invalidar_entrega(o)
        elif a.nome.startswith("checkout-"):
            marcar_dependentes(o, "checkout", "link de checkout alterado")
        elif a.nome == "pagina":
            marcar_dependentes(o, "pagina", "destino alterado")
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
        txt = "amostra pronta (já dá pra trabalhar página e criativos)"
    elif a.etapa == "final":
        invalidar_entrega(o)
        if not ent.get("amostra_pronta"):
            ent["amostra_pronta"] = {"quando": agora(), "nota": "implícita no produto final"}
        ent["produto_final_pronto"] = {"quando": agora(), "nota": a.nota or ""}
        txt = "produto final pronto"
    else:
        if not ent.get("produto_final_pronto"):
            raise SystemExit("Antes da entrega verificada, marque 'entrega <id> final' com o material completo conferido.")
        from urllib.parse import urlsplit
        try:
            url = urlsplit(a.link or "")
            valido = url.scheme in ("https", "http") and url.hostname and not url.username and not re.search(r"\s", a.link)
        except ValueError:
            valido = False
        if not valido or not a.acesso_testado:
            raise SystemExit("Entrega verificada precisa de --link (link de entrega) e --acesso-testado (acesso do comprador conferido).")
        ent["entrega_verificada"] = {"quando": agora(), "nota": a.nota or "", "link": a.link}
        o["links"] = [l for l in o["links"] if l["nome"] != "entrega"] + [{"nome": "entrega", "url": a.link, "status": "ativo", "quando": agora()}]
        txt = "entrega verificada: oferta liberada pra vender"
    salvar(o, txt + (f" ({a.nota})" if a.nota else ""))
    print(txt)


def _copiar_pra_oferta(o, arquivo, subpasta):
    origem = Path(arquivo).expanduser()
    if not origem.is_absolute():
        dentro = pasta(o["id"]) / origem
        origem = dentro if dentro.exists() else (Path.cwd() / origem)
    if not origem.exists():
        raise SystemExit(f"Não achei o arquivo {arquivo}. Coloque em ofertas/{o['id']}/06-produto/{subpasta}/ ou passe o caminho certo.")
    origem = origem.resolve()
    base = pasta(o["id"]).resolve()
    if base in origem.parents:
        return str(origem.relative_to(base))
    destino = pasta(o["id"]) / "06-produto" / subpasta / origem.name
    destino.parent.mkdir(parents=True, exist_ok=True)
    if origem.is_dir():
        shutil.copytree(origem, destino, dirs_exist_ok=True)
    else:
        shutil.copy2(origem, destino)
    return str(destino.relative_to(pasta(o["id"])))


def cmd_material(a):
    """Registra o material que o operador produziu (arquivo ou link) e marca pra atualizar o que depende dele."""
    o = carregar(a.id)
    if not a.tipo:
        for m in o.get("material", []):
            print(f"{m['tipo']}\t{m.get('arquivo') or m.get('link')}\t{m.get('nota', '')}\t{m.get('quando', '')[:10]}")
        for _t, rot, sem in material_faltando(o):
            print(f"falta\t{rot}\t{sem}")
        if not o.get("material") and not material_faltando(o):
            print("nada registrado")
        return
    if not a.arquivo and not (a.link or "").strip():
        raise SystemExit("Passe --arquivo <caminho> (pode repetir) ou --link <url>.")
    info = MATERIAL[a.tipo]
    itens = [{"tipo": a.tipo, "arquivo": _copiar_pra_oferta(o, arq, info["pasta"]), "link": "", "nota": a.nota or "", "quando": agora()}
             for arq in (a.arquivo or [])]
    if a.link:
        itens.append({"tipo": a.tipo, "arquivo": "", "link": a.link, "nota": a.nota or "", "quando": agora()})
    lista = o.setdefault("material", [])
    for it in itens:
        if not any(x["tipo"] == it["tipo"] and x.get("arquivo") == it["arquivo"] and x.get("link") == it["link"] for x in lista):
            lista.append(it)

    ent = o.setdefault("entrega", {})
    if a.tipo == "amostra" and not ent.get("amostra_pronta"):
        n = sum(1 for x in lista if x["tipo"] == "amostra")
        ent["amostra_pronta"] = {"quando": agora(), "nota": f"{n} amostra(s) real(is) enviada(s) pelo operador"}
    if a.tipo == "produto":
        invalidar_entrega(o)
        ent.setdefault("amostra_pronta", {"quando": agora(), "nota": "implícita no produto final"})
        ent["produto_final_pronto"] = {"quando": agora(), "nota": a.nota or "produto pronto, informado pelo operador"}
        if a.link:
            o["links"] = [l for l in o["links"] if l["nome"] != "produto"] + [{"nome": "produto", "url": a.link, "status": "ativo", "quando": agora()}]

    prod = o["partes"]["produto"]
    prod.update(agente=OPERADOR, atualizada=agora(),
                estado="concluida" if ent.get("produto_final_pronto") else "em_andamento",
                nota="recebido: " + ", ".join(sorted({MATERIAL[x['tipo']]['rotulo'].lower() for x in lista})))

    # o que já foi feito sem esse material volta pra revisar (ajustar, não refazer do zero)
    motivo = f"material novo do operador ({info['rotulo'].lower()})"
    afetadas = []
    for parte in info["usam"]:
        pi = o["partes"][parte]
        if pi["estado"] in ("concluida", "aprovada", "em_andamento", "aguardando_operador"):
            pi.update(estado="desatualizada", nota=f"revisar: usar {motivo}")
            afetadas.append(parte)
        elif pi["estado"] == "desatualizada" and (pi.get("nota") or "").startswith("revisar: usar material novo do operador (") \
                and info["rotulo"].lower() not in pi["nota"]:
            pi["nota"] = pi["nota"][:-1] + f", {info['rotulo'].lower()})"
            afetadas.append(parte)
    if afetadas:
        # a revisão e seu pacote dependem das peças e do destino atualizados
        cascata = ["revisao", "montagem"]
        for parte in cascata:
            if o["partes"][parte]["estado"] in ("concluida", "aprovada"):
                o["partes"][parte].update(estado="desatualizada", nota=f"revisar: {motivo}")
                afetadas.append(parte)
    onde = ", ".join(x["arquivo"] or x["link"] for x in itens)
    salvar(o, f"material do operador recebido: {info['rotulo'].lower()} ({onde})" + (f" · {a.nota}" if a.nota else ""))
    print(f"registrado: {info['rotulo']} → {onde}")
    if afetadas:
        print("Atualizar com o material novo: " + ", ".join(PARTES[x]["nome"] for x in afetadas))
    falta = material_faltando(o)
    if falta:
        print("Ainda falta: " + "; ".join(f"{rot} ({sem})" for _t, rot, sem in falta))


def cmd_campanha(a):
    """Vincula à oferta uma campanha que o operador criou no Gerenciador (só leitura daqui pra frente)."""
    o = carregar(a.id)
    if not a.cid.strip():
        raise SystemExit("Informe o ID da campanha.")
    if a.rascunho:
        o.setdefault("rascunhos", {})[a.cid] = {"conta": a.conta, "nome": a.nome, "estado":"DRAFT"}
        salvar(o, "Rascunho sem veiculação " + a.cid)
        return
    o.get("rascunhos", {}).pop(a.cid, None)
    for r in o["recursos"]:
        if r.get("plataforma") == "meta" and r.get("tipo") == "campanha" and str(r.get("id")) == str(a.cid):
            r.update({k: v for k, v in (("nome", a.nome), ("conta", a.conta), ("link", a.link)) if v})
            salvar(o, f"campanha {a.cid} conferida")
            print(f"já vinculada: {a.cid}. Leitura: /trafego {o['id']} <período>")
            return
    o["recursos"].append({"tipo": "campanha", "plataforma": "meta", "id": a.cid, "nome": a.nome or "", "conta": a.conta or "",
                          "link": a.link or "", "parte": "resultados", "origem": "criada pelo operador no Gerenciador", "quando": agora()})
    res = o["partes"]["resultados"]
    if res["estado"] in ("pendente", "nao_se_aplica"):
        res.update(estado="em_andamento", agente="gestor-de-trafego", nota=f"campanha {a.cid} vinculada: ler resultados", atualizada=agora())
    salvar(o, f"campanha criada pelo operador vinculada: {a.cid} {a.nome or ''}".strip())
    print(f"vinculada: {a.cid}. Próximo: o gestor-de-trafego lê o período pedido (padrão: últimos 3 dias completos).")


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
        print(str((pasta(o["id"]) / c)))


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
    p = (p if p.is_absolute() else area() / p).resolve()
    if not p.is_dir() or p != pasta(p.name).resolve():
        raise SystemExit("Migre uma pasta existente da área privada de ofertas.")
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
    for parte, arqs in LEGADO_ANTIGAS.items():
        existentes = [c for c in arqs if (p / c).exists()]
        if existentes:
            o.setdefault("partes_antigas", {})[parte] = {"estado": "concluida", "versao": 1, "caminhos": existentes,
                                                        "agente": "gestor-de-campanha"}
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
                "Página": "pagina", "Criativos": "criativos", "Revisão": "revisao"}
        for fase, _ag, sit in re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", status.read_text(encoding="utf-8", errors="ignore"), re.M):
            parte = mapa.get(fase)
            if fase == "Campanha" and re.search(r"feito|ok|pronto|conclu", sit, re.I):
                o.setdefault("partes_antigas", {}).setdefault("campanha", {"estado": "concluida", "versao": 1, "agente": "gestor-de-campanha"})
                continue
            if parte and re.search(r"feito|ok|pronto|conclu", sit, re.I):
                o["partes"][parte]["estado"] = "concluida" if o["partes"][parte]["estado"] != "aprovada" else "aprovada"
    (p / "historico.md").write_text(f"# Histórico: {oid}\n\n", encoding="utf-8") if not (p / "historico.md").exists() else None
    if o["partes"]["broll"]["estado"] == "pendente":
        o["partes"].pop("broll")
    o["partes"].pop("fundos-tiktok", None)
    normalizar(o)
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


def cmd_dados(a):
    """Acerta nome, mercado ou idioma (útil em oferta migrada do formato antigo, que vem sem eles)."""
    o = carregar(a.id)
    mud = {k: v for k, v in (("nome", a.nome), ("mercado", a.mercado), ("idioma", a.idioma)) if v}
    if a.origem:
        mud["origem"] = a.origem
    if a.localizar:
        mud["localizar"] = True
    if a.comparar_destinos:
        origem = a.origem or o.get("origem")
        if a.mercado or not origem:
            raise SystemExit("Para comparar, indique --origem e deixe --mercado para a escolha.")
        if o.get("mercado") and o["mercado"].casefold() != origem.casefold():
            raise SystemExit("Destino de venda já escolhido. Faça uma comparação avulsa para outros países.")
        mud.update(comparar_destinos=True, mercado="", idioma="")
    if not mud:
        print(f"nome: {o.get('nome')}\tmercado: {o.get('mercado')}\tidioma: {o.get('idioma')}")
        return
    mudou_pais = a.mercado and (o.get("mercado") or "").casefold() != a.mercado.casefold()
    if a.mercado and not a.idioma and (not o.get("idioma") or (mudou_pais and o.get("mercado"))):
        mud["idioma"] = IDIOMA_POR_MERCADO.get(a.mercado.upper(), "")
    mudou_rota = any(k != "nome" and str(o.get(k) or "").casefold() != str(v).casefold()
                     for k, v in mud.items())
    o.update(mud)
    if mudou_rota and (o.get("origem") or o.get("localizar")):
        if o["partes"]["ficha"]["estado"] == "aprovada":
            raise SystemExit("Preserve a ficha aprovada. Use outro ID para a nova versão de mercado.")
        marcar_dependentes(o, "raio-x", "mercado ou idioma alterado")
    salvar(o, "dados da oferta: " + ", ".join(f"{k} {v}" for k, v in mud.items()))
    print(f"{o['id']}: " + ", ".join(f"{k} = {v}" for k, v in mud.items()))


def cmd_decisoes(a):
    o = carregar(a.id)
    ativas = [x for x in o.get("decisoes_oferta", []) if not x.get("substituida")]
    for x in ativas:
        print(f"{x['tema']}\t{x['valor']}\t{x.get('motivo', '')}\t{x['quando'][:10]}")
    if not ativas:
        print("nenhuma decisão específica: vale o padrão da agência e a ficha")


def cmd_exportar(a):
    o = carregar(a.id)
    destino_dir = area() / "privado" / "exportacoes"
    destino_dir.mkdir(parents=True, exist_ok=True)
    arq = Path(a.saida) if a.saida else destino_dir / f"{o['id']}-{agora()[:10]}.zip"
    base = pasta(o["id"])
    if arq.resolve().is_relative_to(RAIZ.resolve()) and RAIZ == armazenamento.RAIZ:
        raise SystemExit("Exporte fora do repositório.")
    if arq.resolve().is_relative_to(base.resolve()) or arq.exists():
        raise SystemExit("Escolha um arquivo novo fora da oferta.")
    with zipfile.ZipFile(arq, "x", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(base.rglob("*")):
            if f.is_file() and f.resolve().is_relative_to(base.resolve()) and "prints" not in f.parts:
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
        if any("\\" in n or ":" in n or n.split("/")[0] != oid for n in nomes):
            raise SystemExit("Caminhos inválidos no pacote.")
        obj = json.loads(z.read(f"{oid}/oferta.json"))
        if obj.get("id") != oid or not isinstance(obj.get("partes"),dict):
            raise SystemExit("Identidade da oferta não confere.")
        stage = area() / "_importacao" / uuid.uuid4().hex
        z.extractall(stage)
        alvo = pasta(oid)
        if alvo.exists():
            bk = area() / "_backup" / uuid.uuid4().hex / oid
            bk.parent.mkdir(parents=True)
            alvo.rename(bk)
            print("Versão anterior:", bk)
        try:
            (stage / oid).rename(alvo)
        except OSError:
            if not alvo.exists() and "bk" in locals():
                bk.rename(alvo)
            raise
    o = carregar(oid)
    salvar(o, f"oferta importada de {arq.name}")
    print(f"{oid} importada. Continue com: python ferramentas/oferta.py estado {oid}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    def parametros_mercado(parser):
        parser.add_argument("--origem", default="", type=str.strip, help="Mercado da referência no mesmo padrão do destino")
        parser.add_argument("--comparar-destinos", action="store_true", help="Comparação solicitada após o raio-X")
        parser.add_argument("--localizar", action="store_true", help="Adaptação explícita de idioma, moeda ou pagamento")

    s = sp.add_parser("nova"); s.add_argument("id"); s.add_argument("--nome", default="")
    s.add_argument("--entrada", nargs=2, metavar=("TIPO", "VALOR"), default=["nicho", ""],
                   help="nicho | link | material | continuacao")
    s.add_argument("--mercado", default="", type=str.strip, help="Destino de venda definido")
    parametros_mercado(s)
    s.add_argument("--idioma", default="", help="padrão pelo mercado: BR pt-BR, MX es-MX, LATAM es")
    s.add_argument("--canal", choices=["direct", "tsl", "vsl", "whatsapp"], default="direct")
    for campo in ("moeda", "moeda-midia", "moeda-recebimento", "fuso"):
        s.add_argument("--" + campo, default="")
    s.add_argument("--nao-marcar-atual", action="store_true"); s.set_defaults(f=cmd_nova)

    s = sp.add_parser("encontrar"); s.add_argument("termo"); s.set_defaults(f=cmd_encontrar)
    s = sp.add_parser("estado"); s.add_argument("id"); s.set_defaults(f=cmd_estado)

    s = sp.add_parser("fase"); s.add_argument("id"); s.add_argument("parte"); s.add_argument("estado", choices=ESTADOS)
    s.add_argument("--agente"); s.add_argument("--nota"); s.add_argument("--bloqueio", default="")
    s.add_argument("--canais-mineracao", nargs="+", choices=("x1", "tsl", "vsl"))
    s.set_defaults(f=cmd_fase)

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

    s = sp.add_parser("material", help="material produzido pelo operador (arquivo ou link); sem --tipo lista o que tem e o que falta")
    s.add_argument("id"); s.add_argument("--tipo", choices=list(MATERIAL)); s.add_argument("--arquivo", action="append")
    s.add_argument("--link"); s.add_argument("--nota"); s.set_defaults(f=cmd_material)

    s = sp.add_parser("campanha", help="vincula uma campanha que o operador criou no Gerenciador (pra leitura de resultados)")
    s.add_argument("--rascunho", action="store_true")
    s.add_argument("id"); s.add_argument("--id", dest="cid", required=True); s.add_argument("--nome"); s.add_argument("--conta")
    s.add_argument("--link"); s.set_defaults(f=cmd_campanha)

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
    s = sp.add_parser("dados"); s.add_argument("id"); s.add_argument("--nome"); s.add_argument("--mercado", type=str.strip); s.add_argument("--idioma")
    parametros_mercado(s)
    s.set_defaults(f=cmd_dados)
    s = sp.add_parser("exportar"); s.add_argument("id"); s.add_argument("--saida"); s.set_defaults(f=cmd_exportar)
    s = sp.add_parser("importar"); s.add_argument("zip"); s.add_argument("--substituir", action="store_true"); s.set_defaults(f=cmd_importar)

    a = ap.parse_args(argv)
    with armazenamento.edicao(pasta_ofertas()):
        a.f(a)


if __name__ == "__main__":
    main()
