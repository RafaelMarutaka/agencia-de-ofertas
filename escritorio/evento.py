#!/usr/bin/env python3
"""Registra um evento no escritório. Todo agente chama isso ao começar, terminar, conversar ou parar.

Exemplos (rodar na raiz do repositório):
  python escritorio/evento.py minerador inicio "Buscando 'atlas visual fisioterapia'" --oferta atlas-fisio-mx
  python escritorio/evento.py copywriter-anuncio conversa "Usei 'ahorita' no gancho 2, ok?" --para revisor --oferta atlas-fisio-mx
  python escritorio/evento.py criativos parada "Lote de 6 cenas: 540 créditos. Esperando o ok." --oferta atlas-fisio-mx
  python escritorio/evento.py minerador fim "Mineração salva em _mineracao/"

Tipos: inicio | fim | conversa | parada | erro | info

Também pode ser importado: from evento import registrar
"""
import argparse
import json
from datetime import datetime
from pathlib import Path

ARQUIVO = Path(__file__).resolve().parent / "eventos.jsonl"
TIPOS = ["inicio", "fim", "conversa", "parada", "erro", "info"]


def registrar(agente, tipo, msg, para="", oferta="", arquivo=None):
    if tipo not in TIPOS:
        raise ValueError(f"tipo inválido: {tipo}")
    ev = {"t": datetime.now().astimezone().isoformat(timespec="seconds"), "agente": agente, "tipo": tipo,
          "msg": str(msg)[:280]}
    if para:
        ev["para"] = para
    if oferta:
        ev["oferta"] = oferta
    destino = Path(arquivo) if arquivo else ARQUIVO
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    return ev


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("agente")
    p.add_argument("tipo", choices=TIPOS)
    p.add_argument("msg")
    p.add_argument("--para", default="")
    p.add_argument("--oferta", default="")
    a = p.parse_args()
    registrar(a.agente, a.tipo, a.msg, a.para, a.oferta)
    print("ok")
