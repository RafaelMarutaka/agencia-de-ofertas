#!/usr/bin/env python3
"""Escritório da Agência: servidor local.

Uso (na raiz do repositório):
    python escritorio/servidor.py
Depois abra http://127.0.0.1:8765 no navegador.

Serve a página do escritório e um /estado.json montado a partir de:
- escritorio/eventos.jsonl  (cada agente escreve uma linha quando começa, termina, conversa ou para)
- ofertas/*/status.md        (situação de cada oferta)
"""
import json
import os
import sys
import urllib.request
import re
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "escritorio"
EVENTOS = PASTA / "eventos.jsonl"
PORTA = int(os.environ.get("PORTA_ESCRITORIO", "8765"))
# Modo GitHub: quando os agentes rodam no Projeto (nuvem), os eventos chegam pelo repositório.
# python escritorio/servidor.py --github            (lê a branch main)
# python escritorio/servidor.py --github nome-da-branch
REMOTO = None
if "--github" in sys.argv:
    i = sys.argv.index("--github")
    branch = sys.argv[i + 1] if len(sys.argv) > i + 1 else "main"
    REMOTO = f"https://raw.githubusercontent.com/RafaelMarutaka/agencia-de-ofertas/{branch}/escritorio/eventos.jsonl"

AGENTES = [
    "ceo", "minerador", "analista-de-oferta", "gerador-de-ideias", "pesquisador-de-publico",
    "pesquisador-organico", "estrategista-de-oferta", "produtor-do-material", "copywriter-anuncio",
    "copywriter-pagina", "criativos", "construtor-de-pagina", "cadastro-de-produto", "montador-x1",
    "gestor-de-campanha", "revisor",
]


def texto_eventos():
    if REMOTO:
        try:
            with urllib.request.urlopen(REMOTO + "?t=" + str(datetime.now().timestamp()), timeout=5) as r:
                return r.read().decode("utf-8", errors="ignore")
        except Exception:
            pass
    return EVENTOS.read_text(encoding="utf-8", errors="ignore") if EVENTOS.exists() else ""


def ler_eventos(limite=200):
    linhas = texto_eventos().splitlines()[-limite:]
    saida = []
    for linha in linhas:
        linha = linha.strip()
        if not linha:
            continue
        try:
            saida.append(json.loads(linha))
        except json.JSONDecodeError:
            continue
    return saida


def ler_ofertas():
    ofertas = []
    pasta = RAIZ / "ofertas"
    if not pasta.exists():
        return ofertas
    for status in sorted(pasta.glob("*/status.md")):
        slug = status.parent.name
        if slug.startswith("_"):
            continue
        texto = status.read_text(encoding="utf-8", errors="ignore")
        fases = re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", texto, re.M)
        fases = [f for f in fases if f[0] not in ("Fase", "---") and not f[0].startswith("-")]
        feitas = sum(1 for f in fases if re.search(r"feito|ok|pronto|conclu", f[2], re.I))
        ofertas.append({"slug": slug, "total": len(fases), "feitas": feitas})
    return ofertas


def montar_estado():
    eventos = ler_eventos()
    agentes = {a: {"estado": "livre", "oferta": "", "msg": "", "t": ""} for a in AGENTES}
    for ev in eventos:
        nome = ev.get("agente", "")
        if nome not in agentes:
            agentes[nome] = {"estado": "livre", "oferta": "", "msg": "", "t": ""}
        tipo = ev.get("tipo", "")
        estado = {"inicio": "trabalhando", "fim": "livre", "parada": "esperando", "erro": "erro"}.get(tipo)
        if estado:
            agentes[nome]["estado"] = estado
        agentes[nome].update({"oferta": ev.get("oferta", agentes[nome]["oferta"]),
                              "msg": ev.get("msg", ""), "t": ev.get("t", "")})
    ofertas = ler_ofertas()
    return {
        "agora": datetime.now().strftime("%H:%M:%S"),
        "agentes": agentes,
        "eventos": eventos[-60:][::-1],
        "ofertas": ofertas,
        "ativos": sum(1 for a in agentes.values() if a["estado"] == "trabalhando"),
        "esperando": sum(1 for a in agentes.values() if a["estado"] == "esperando"),
    }


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PASTA), **kwargs)

    def do_GET(self):
        if self.path.startswith("/estado.json"):
            corpo = json.dumps(montar_estado(), ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(corpo)
            return
        return super().do_GET()

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    if REMOTO:
        print("Lendo eventos do GitHub:", REMOTO)
    print(f"Escritório da Agência rodando em http://127.0.0.1:{PORTA}  (Ctrl+C pra parar)")
    ThreadingHTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
