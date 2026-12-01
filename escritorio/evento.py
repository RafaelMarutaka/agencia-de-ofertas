#!/usr/bin/env python3
"""Registra um evento no escritório. Todo agente chama isso ao começar, terminar, conversar ou parar.

Exemplos (rodar na raiz do repositório):
  python escritorio/evento.py minerador inicio "Buscando 'atlas visual fisioterapia'" --oferta atlas-fisio-mx
  python escritorio/evento.py copywriter-anuncio conversa "Usei 'ahorita' no gancho 2, ok?" --para revisor --oferta atlas-fisio-mx
  python escritorio/evento.py criativos parada "Lote de 6 cenas: 540 créditos. Esperando o ok." --oferta atlas-fisio-mx
  python escritorio/evento.py minerador fim "Mineração salva em _mineracao/"

Tipos: inicio | fim | conversa | parada | erro | info
"""
import argparse
import json
from datetime import datetime
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("agente")
p.add_argument("tipo", choices=["inicio", "fim", "conversa", "parada", "erro", "info"])
p.add_argument("msg")
p.add_argument("--para", default="")
p.add_argument("--oferta", default="")
a = p.parse_args()

ev = {"t": datetime.now().isoformat(timespec="seconds"), "agente": a.agente, "tipo": a.tipo, "msg": a.msg[:280]}
if a.para:
    ev["para"] = a.para
if a.oferta:
    ev["oferta"] = a.oferta
arquivo = Path(__file__).resolve().parent / "eventos.jsonl"
with arquivo.open("a", encoding="utf-8") as f:
    f.write(json.dumps(ev, ensure_ascii=False) + "\n")
print("ok")
