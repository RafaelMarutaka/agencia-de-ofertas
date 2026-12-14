"""Consultas para a Biblioteca e desenho de testes. Sem rede ou mutações."""
import argparse
import json
import math
from pathlib import Path
import re


def busca(canal, termo):
    if canal not in ("whatsapp", "pagina", "ambos"):
        raise ValueError("Canal desconhecido.")
    termo = " ".join(termo.split())
    if re.search(r"(?i)://|www\.|wa\.me/|whatsapp\.com/", termo):
        raise ValueError("Use expressões de pesquisa, mantenha links separados.")
    termo = re.sub(r"(?i)(?:\s+api)+$", "", termo)
    if not termo or termo.lower() == "api":
        raise ValueError("Informe um termo.")
    return {k: v for k, v in (("pagina", termo), ("whatsapp", termo+" api"))
            if canal in (k, "ambos")}


def variar(peca):
    """Taxas em [0,1]. Exige grupo comparável identificado pelo analista."""
    if not isinstance(peca, dict) or not str(peca.get("id") or "").strip():
        raise ValueError("Identifique o criativo de controle.")
    base = peca.get("referencia") or {}
    if not isinstance(base, dict):
        raise ValueError("Referência inválida.")
    campos = ("gancho", "ponte", "retencao", "conversa_pagamento")
    for d in (peca, base):
        for k in campos:
            x = d.get(k)
            if x is not None and (type(x) not in (int,float) or not math.isfinite(x) or not 0 <= x <= 1):
                raise ValueError("Taxa inválida em " + k)
    def pior(k):
        return (peca.get(k) is not None and base.get(k) is not None and peca[k] < base[k])
    acao, n, k = "hipóteses exploratórias de abertura", 2, "gancho"
    if peca.get("comparavel") is True and base.get("grupo"):
        if pior("conversa_pagamento"):
            acao, n, k = "auditar atendimento, pagamento e atribuição antes de variar", 0, "conversa_pagamento"
        elif pior("gancho"):
            acao, n, k = "testar 3 hooks com 1 body fixo", 3, "gancho"
        elif pior("ponte"):
            acao, n, k = "testar só a ponte com gancho e demonstração fixos", 2, "ponte"
        elif pior("retencao"):
            acao, n, k = "mudar só o momento da demonstração", 2, "retencao"
    return dict(controle=peca["id"], hipotese=acao, quantidade=n, metrica=k,
                atual=peca.get(k), referencia=base.get(k), grupo=base.get("grupo"))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sp = parser.add_subparsers(required=True, dest="cmd")
    b = sp.add_parser("busca")
    b.add_argument("canal", choices=["whatsapp","pagina","ambos"])
    b.add_argument("termo", nargs="+")
    v = sp.add_parser("variar")
    v.add_argument("arquivo", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.cmd == "busca":
            saida = busca(args.canal, " ".join(args.termo))
        else:
            lote = json.loads(args.arquivo.read_text(encoding="utf-8-sig"))
            if not isinstance(lote, list) or not lote:
                raise ValueError("Envie uma lista de peças identificadas.")
            saida = [variar(x) for x in lote]
            if len({str(x["controle"]) for x in saida}) != len(lote):
                raise ValueError("Controle repetido.")
    except (OSError, ValueError) as e:
        parser.error(str(e))
    print(json.dumps(saida, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
