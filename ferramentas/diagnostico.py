"""Apoio local ao chat principal. Dados agregados ou sintéticos, sem rede nem gravação."""
import argparse
import json
from pathlib import Path


def numero(d, chave):
    n = d.get(chave)
    if type(n) is not int or n < 0:
        raise ValueError(f"Confira {chave}")
    return n


def avaliar(d):
    if not isinstance(d, dict):
        raise ValueError("Informe um objeto por cenário.")
    tipo = d.get("tipo")
    if tipo == "recuperacao":
        estado = d.get("estado")
        if not isinstance(estado, str):
            return {"rota": "conferir", "enviar": False}
        if estado in ("disputa", "reembolso", "estornado"):
            rota = "suporte"
        elif estado == "visita":
            rota = "sem_cobranca"
        elif estado == "conversa_nova":
            rota = "atendimento"
        elif estado == "pago":
            rota = "encerrar" if d.get("acesso") is True else "suporte"
        elif estado not in ("abandono", "recusado", "pendente", "expirado") or d.get("conciliado") is not True:
            rota = "conferir"
        elif (d.get("consentimento") is not True or d.get("janela") is not True
              or d.get("desistiu") is not False or d.get("duplicado") is not False):
            rota = "bloqueado"
        else:
            rota = {"abandono": "duvida", "recusado": "metodo", "pendente": "aguardar",
                    "expirado": "validade"}[estado]
        return {"rota": rota, "enviar": False}
    if tipo == "vsl":
        duracao = numero(d, "duracao_s")
        if not duracao:
            raise ValueError("Confira a duração da VSL")
        marcos = ["visitas", "plays"]
        for limite, nome in ((60, "minuto_1"), (300, "minuto_5")):
            if duracao >= limite:
                marcos.append(nome)
        contagens = [d.get(k) for k in marcos]
        # O pitch ou o clique podem anteceder os minutos de referência.
        # Não os imponha como etapas posteriores de uma sequência linear.
        curva = avaliar({"tipo": "cro", "etapas": contagens})
        por_play = {}
        for marco in ("oferta", "cta"):
            por_play[marco] = avaliar({"tipo": "cro", "etapas": [d.get("plays"), d.get(marco)]})["conversao"]
        compra = [d.get(k) for k in ("visitas", "checkout", "pagas")]
        venda = avaliar({"tipo": "cro", "etapas": compra})
        return {"bases": {k: d.get(k) for k in marcos + ["oferta", "cta", "checkout", "pagas"]},
                "taxas_entre_marcos": dict(zip(marcos[1:], curva["taxas"])),
                "por_play": por_play, "checkout_por_visita": venda["taxas"][0],
                "pagas_por_checkout": venda["taxas"][1], "pagas_por_visita": venda["conversao"]}
    if tipo == "quiz":
        etapas = d.get("etapas")
        taxas = avaliar({"tipo": "cro", "etapas": etapas})
        pagamentos = avaliar({"tipo": "cro", "etapas": [etapas[-1], d.get("pagas")]})
        if d.get("pagas") is not None and any(n is not None and n < d["pagas"] for n in etapas):
            raise ValueError("Confira as compras do quiz")
        return {"etapas": etapas, "abandono": [1 - t if t is not None else None for t in taxas["taxas"]],
                "pagas_por_inicio": avaliar({"tipo": "cro", "etapas": [etapas[0], d.get("pagas")]})["conversao"],
                "pagas_por_conclusao": pagamentos["conversao"]}
    if tipo == "checkout":
        saida = avaliar({**d, "tipo": "monetizacao"})
        for k in ("controle", "variante"):
            g = d[k]
            etapas = [g["elegiveis"], g.get("pagas"), g.get("com_adicional")]
            resumo = avaliar({"tipo": "cro", "etapas": etapas})
            saida[k + "_taxas"] = dict(aprovacao=resumo["taxas"][0], adesao=resumo["taxas"][1])
        return saida
    if tipo == "cro":
        etapas = d.get("etapas")
        if not isinstance(etapas, list) or len(etapas) < 2:
            raise ValueError("Informe pelo menos duas etapas.")
        valores = []
        for n in etapas:
            if n is not None and (type(n) is not int or n < 0):
                raise ValueError("Contagem inválida")
            if n is not None:
                if valores and n > valores[-1]:
                    raise ValueError("Confira a população e a ordem das etapas")
                valores.append(n)
        def taxa(a, b):
            return b / a if a and b is not None else None
        return {"taxas": [taxa(a, b) for a, b in zip(etapas, etapas[1:])],
                "conversao": taxa(etapas[0], etapas[-1])}
    if tipo == "monetizacao":
        def margem(g):
            if not isinstance(g, dict):
                raise ValueError("Falta grupo")
            n = numero(g, "elegiveis")
            saldo = numero(g, "recebido") - numero(g, "estornos") - numero(g, "custos")
            return saldo / n if n else None
        if d.get("comparaveis") is not True:
            raise ValueError("Confirme moeda, janela, atribuição e elegibilidade equivalentes")
        a, b = margem(d.get("controle")), margem(d.get("variante"))
        return {"controle": a, "variante": b,
                "incremento": b - a if a is not None and b is not None else None}
    raise ValueError("Tipo desconhecido")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("arquivo", type=Path)
    args = cli.parse_args()
    try:
        print(json.dumps(avaliar(json.loads(args.arquivo.read_text(encoding="utf-8-sig"))),
                         ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, OverflowError) as erro:
        cli.error(str(erro))
