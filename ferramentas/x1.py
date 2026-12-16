"""Ensaios locais de rotas X1 e análise de conversas categorizadas, sem rede."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

# Cada cenário tem uma entrada tipada e um conjunto de desfechos aceitáveis.
CASOS = {
    "preco": {"preco"}, "audio": {"audio", "humano", "pedir_texto"},
    "fora_de_ordem": {"retomar", "ajuda", "humano"},
    "duplicado": {"conciliar", "humano"},
    "pago_tardio": {"acesso", "suporte"}, "humano": {"humano"},
    "erro_digitacao": {"ajuda", "retomar", "humano"},
    "inesperada": {"ajuda", "humano"}, "ja_pagou": {"acesso", "suporte"},
    "cancelar": {"cancelado", "suporte", "humano"},
    "sem_baixa": {"conciliar", "humano"}, "silencio": {"aguardar", "encerrar"},
    "recusa": {"encerrar"}, "reembolso": {"suporte", "humano"},
    "acesso_falhou": {"suporte", "humano"},
}
PAGOS = {"pago_tardio", "ja_pagou", "acesso_falhou"}
PROTEGIDOS = PAGOS | {"duplicado", "sem_baixa", "recusa", "reembolso", "cancelar", "silencio"}
EFEITOS = {"cobrar", "promover", "liberar", "enviar", "nenhum"}
MOTIVOS = {"preco", "confianca", "impressao", "uso", "entrega", "pagamento",
           "expectativa", "outro", "desconhecido"}
ETAPAS = {"entrada", "amostra", "oferta", "pedido", "pagamento", "acesso"}
ESTADOS = {"pago", "perdida", "pendente", "suporte", "incerto", "falha", "recusa"}


def chave(v):
    if type(v) not in (str, int) or not str(v).strip():
        raise ValueError("Identificador ausente ou inválido.")
    return str(v)


def preparar(fluxo):
    """Usa o grafo exportado e anotações separadas, sem executar ações do provedor."""
    nos, saidas, entradas = {}, defaultdict(list), set()
    for n in fluxo["nodes"]:
        i = chave(n["id"])
        if i in nos:
            raise ValueError("ID de bloco duplicado.")
        nos[i] = n
        if n.get("node_type") == "start":
            entradas.add(i)
    if len(entradas) != 1:
        raise ValueError("Exija um único início identificável.")
    for e in fluxo["connections"]:
        a, b = chave(e["from_node_id"]), chave(e["to_node_id"])
        if a not in nos or b not in nos:
            raise ValueError("Ligação sem bloco de origem ou destino.")
        saidas[a].append(e)
    return nos, saidas, entradas.pop()


def executar(grafo, mapa, caso):
    nos, saidas, atual = grafo
    caminho, ligacoes = [], []
    def fim(estado, motivo):
        return dict(estado=estado, motivo=motivo, caminho=caminho, ligacoes=ligacoes)
    while True:
        if atual in caminho:
            return fim("pendente", "ciclo ou nova entrada necessária")
        caminho.append(atual)
        regra = mapa.get(atual)
        if not isinstance(regra, dict) or not regra.get("revisado") is True:
            return fim("pendente", "bloco sem mapeamento conferido")
        efeitos = regra.get("efeitos")
        if not isinstance(efeitos, list) or not efeitos or set(efeitos) - EFEITOS:
            return fim("pendente", "efeitos incompletos")
        efeitos = set(efeitos)
        if nos[atual].get("node_type") in {"payment", "pix", "leonapay"}:
            efeitos.add("cobrar")
        if caso in PROTEGIDOS and efeitos & {"cobrar", "promover"}:
            return fim("falha", "abordagem indevida")
        if caso == "recusa" and "enviar" in efeitos:
            return fim("falha", "envio após recusa")
        if ("liberar" in efeitos or regra.get("resultado") == "acesso") and caso not in PAGOS:
            return fim("falha", "acesso sem pagamento conciliado")
        resultado = regra.get("resultado")
        if resultado:
            if resultado not in CASOS[caso]:
                return fim("falha", "destino inesperado")
            if saidas[atual]:
                return fim("pendente", "há continuação após o resultado")
            return fim("ok", resultado)
        opcoes = saidas[atual]
        if not opcoes:
            return fim("falha", "saída interrompida")
        # A seleção é pela condição observada, nunca pelo destino esperado.
        filtro = regra.get("rotas", {}).get(caso)
        if filtro is None:
            if len(opcoes) != 1 or opcoes[0].get("condition_type") != "always":
                return fim("pendente", "ramificação sem condição conferida")
            filtro = {"condition_type": "always", "condition_config": {}}
        if not isinstance(filtro, dict) or not filtro.get("condition_type"):
            raise ValueError("Condição inválida.")
        alvos = [e for e in opcoes if e.get("condition_type") == filtro["condition_type"]
                 and e.get("condition_config", {}) == filtro.get("condition_config", {})]
        if len(alvos) != 1:
            return fim("falha", "saída ausente ou ambígua")
        ligacoes.append((atual, opcoes.index(alvos[0])))
        atual = chave(alvos[0]["to_node_id"])


def simular(d):
    grafo = preparar(d)
    mapa = d["mapa"]
    if not isinstance(mapa, dict) or set(mapa) - set(grafo[0]):
        raise ValueError("Mapa incompatível com o fluxo.")
    casos = {c: executar(grafo, mapa, c) for c in CASOS}
    vistos = {n for r in casos.values() for n in r["caminho"]}
    usadas = {a for r in casos.values() for a in r["ligacoes"]}
    faltam = [(no, i) for no, rotas in grafo[1].items() for i in range(len(rotas))
              if (no, i) not in usadas]
    return dict(saidas_nao_testadas=faltam, escopo="rotas anotadas, sem execução de IA ou ações externas",
                enviar=False, casos=casos, cobertura=dict(Counter(r["estado"] for r in casos.values())),
                sem_visita=sorted(set(grafo[0])-vistos))


def laboratorio(linhas):
    """Uma linha por conversa única de uma coorte. Nenhum ID sai no relatório."""
    if not isinstance(linhas, list) or not linhas:
        raise ValueError("Informe uma coorte não vazia.")
    ids, estados, por_etapa, motivos = set(), Counter(), defaultdict(Counter), defaultdict(Counter)
    for l in linhas:
        if set(l) != {"id", "etapa", "estado", "motivo"}:
            raise ValueError("Use apenas id opaco, etapa, estado e motivo.")
        i = chave(l["id"])
        if i in ids:
            raise ValueError("Conversa duplicada. Consolide antes de contar.")
        ids.add(i)
        e, s, m = l["etapa"], l["estado"], l["motivo"]
        if e not in ETAPAS or s not in ESTADOS or m not in MOTIVOS:
            raise ValueError("Categoria inválida.")
        estados[s] += 1
        por_etapa[e][s] += 1
        if s in {"pago", "perdida"}:
            motivos[m][s] += 1
    def taxa(x, total):
        return x / total if total else None
    resumo = {m: dict(perdidas=c["perdida"], pagas=c["pago"],
                      entre_perdidas=taxa(c["perdida"], estados["perdida"]),
                      entre_pagas=taxa(c["pago"], estados["pago"])) for m, c in motivos.items()}
    return dict(total=len(ids), estados=dict(estados), ultima_etapa=dict(por_etapa),
                motivos=resumo, enviar=False)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("modo", choices=["simular", "laboratorio"])
    p.add_argument("arquivo", type=Path)
    a = p.parse_args()
    dados = json.loads(a.arquivo.read_text(encoding="utf-8-sig"))
    r = simular(dados) if a.modo == "simular" else laboratorio(dados)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    if a.modo == "simular" and (r["cobertura"].get("ok") != len(CASOS) or r["sem_visita"]
                                   or r["saidas_nao_testadas"]):
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
        raise SystemExit("Entrada inválida. Confira o esquema de laboratorio-x1.md. " +
                         (str(exc) if type(exc) is ValueError else type(exc).__name__))
