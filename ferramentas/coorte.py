"""Concilia versões de pedidos de uma única coorte. Só lê JSON local."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def inteiro(obj, chave):
    n = obj.get(chave)
    if type(n) is not int or n < 0:
        raise ValueError(f"{chave} precisa ser inteiro não negativo")
    return n


def texto(obj, chave):
    s = obj.get(chave)
    if not isinstance(s, str) or not s.strip() or s != s.strip():
        raise ValueError(f"Confira {chave}")
    return s


def instante(obj, chave):
    t = datetime.fromisoformat(texto(obj, chave))
    if t.tzinfo is None:
        raise ValueError("Inclua fuso no horário")
    return t


def calcular(dados):
    if not isinstance(dados, dict):
        raise ValueError("Informe uma coorte")
    contexto = {k: texto(dados, k) for k in
                ("pais", "moeda", "canal", "janela", "corte")}
    corte = instante(dados, "corte")
    grupos = dados.get("grupos")
    pedidos = dados.get("pedidos")
    if not isinstance(grupos, dict) or not grupos or not isinstance(pedidos, list):
        raise ValueError("Informe grupos e lista de pedidos")
    sem = "sem_origem"
    saida = {}
    for nome, g in grupos.items():
        if not isinstance(g, dict) or not nome.strip() or nome == sem:
            raise ValueError("Grupo inválido ou reservado")
        saida[nome] = dict(entradas=inteiro(g, "entradas"), pagos=0,
                           pendentes=0, recebido=0, estornos=0,
                           custos=sum(inteiro(g, k) for k in
                                      ("midia", "atendimento", "outros")))
        if g.get("alcance") is not None:
            alcance = inteiro(g, "alcance")
            saida[nome]["cpmr"] = g["midia"] * 1000 / alcance if alcance else None
    saida[sem] = dict(pagos=0, pendentes=0, recebido=0, estornos=0)
    versoes = {}
    for p in pedidos:
        if not isinstance(p, dict):
            raise ValueError("Pedido inválido")
        chave = texto(p, "id"), instante(p, "atualizado")
        if chave[1] > corte:
            continue
        valor = (p.get("grupo"), inteiro(p, "recebido"), inteiro(p, "estornos"),
                 texto(p, "estado"))
        if versoes.setdefault(chave, valor) != valor:
            raise ValueError("Versões simultâneas divergentes")
    ultimos = {}
    for chave in sorted(versoes):
        ultimos[chave[0]] = versoes[chave]
    for grupo, bruto, devolvido, estado in ultimos.values():
        if estado not in ("pago", "pendente", "recusado") or devolvido > bruto:
            raise ValueError("Estado ou estorno inválido")
        if (estado == "pago") != (bruto > 0):
            raise ValueError("Pagamento incompatível com o valor recebido")
        if grupo is not None and not isinstance(grupo, str):
            raise ValueError("Grupo inválido")
        r = saida.get(grupo, saida[sem])
        r["recebido"] += bruto
        r["estornos"] += devolvido
        r["pagos"] += int(estado == "pago")
        r["pendentes"] += int(estado == "pendente")
    for nome in grupos:
        r = saida[nome]
        saldo = r["recebido"] - r["estornos"] - r["custos"]
        r["margem"] = saldo
        r["margem_por_entrada"] = saldo / r["entradas"] if r["entradas"] else None
    return dict(contexto=contexto, grupos=saida, pedidos_unicos=len(ultimos))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("arquivo", type=Path)
    args = cli.parse_args()
    try:
        print(json.dumps(calcular(json.loads(args.arquivo.read_text(encoding="utf-8-sig"))),
                         ensure_ascii=False, indent=2))
    except (OSError, ValueError, OverflowError) as erro:
        cli.error(str(erro))
