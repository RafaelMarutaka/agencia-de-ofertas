#!/usr/bin/env python3
"""Escritório da Agência: servidor local.

Uso (na raiz do repositório):
    python escritorio/servidor.py                      # agentes rodando neste PC (lê os arquivos locais)
    python escritorio/servidor.py --github [branch]    # agentes rodando na nuvem (lê TUDO do GitHub, branch main por padrão)
    python escritorio/servidor.py --porta 8766
O jeito normal de abrir é `python escritorio/abrir.py` (ou /escritorio, ou /nova-oferta), que reaproveita
o servidor se ele já estiver de pé.

Endpoints:
  /             página do escritório
  /estado.json  agentes, eventos, ofertas, oferta atual, origem dos dados e se estão frescos
  /saude        identifica este servidor (o abrir.py usa pra não confundir com outro programa na porta)
"""
import json
import os
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "escritorio"
APP = "escritorio-agencia-de-ofertas"
VERSAO = 2
REPO = os.environ.get("REPO_AGENCIA", "RafaelMarutaka/agencia-de-ofertas")
FRESCO_MIN = int(os.environ.get("ESCRITORIO_FRESCO_MIN", "20"))  # sem novidade há mais que isso = desatualizado

AGENTES = [
    "ceo", "minerador", "analista-de-oferta", "gerador-de-ideias", "gps-da-oferta", "pesquisador-de-publico",
    "pesquisador-organico", "estrategista-de-oferta", "copywriter-anuncio",
    "copywriter-pagina", "criativos", "construtor-de-pagina", "cadastro-de-produto", "montador-x1",
    "revisor", "gestor-de-trafego", "pesquisador-de-mercado",
]  # 17 agentes. Material e campanha na Meta são do Rafael (não aparecem como mesa)


def argumentos(argv):
    cfg = {"porta": int(os.environ.get("PORTA_ESCRITORIO", "8765")), "branch": None}
    if "--porta" in argv:
        cfg["porta"] = int(argv[argv.index("--porta") + 1])
    if "--github" in argv:
        i = argv.index("--github")
        prox = argv[i + 1] if len(argv) > i + 1 else ""
        cfg["branch"] = prox if prox and not prox.startswith("--") else "main"
    return cfg


class Fonte:
    """De onde vêm eventos e ofertas. Uma origem só por servidor: ou tudo local, ou tudo do GitHub."""

    def __init__(self, branch=None):
        self.branch = branch
        self.erro = ""
        self._cache = {}

    @property
    def nome(self):
        return f"github:{self.branch}" if self.branch else "local"

    def _remoto(self, rel):
        url = f"https://raw.githubusercontent.com/{REPO}/{self.branch}/{rel}"
        agora = time.time()
        if rel in self._cache and agora - self._cache[rel][0] < 8:
            return self._cache[rel][1]
        try:
            with urllib.request.urlopen(url + "?t=" + str(int(agora)), timeout=6) as r:
                txt = r.read().decode("utf-8", errors="ignore")
            self.erro = ""
        except Exception as e:  # sem rede, branch errada, arquivo ainda não existe
            if rel == "escritorio/eventos.jsonl":
                self.erro = f"não consegui ler o GitHub ({type(e).__name__})"
            txt = None
        self._cache[rel] = (agora, txt)
        return txt

    def ler(self, rel):
        if self.branch:
            return self._remoto(rel)
        p = RAIZ / rel
        return p.read_text(encoding="utf-8", errors="ignore") if p.exists() else None


def ler_eventos(fonte, limite=300):
    saida = []
    for linha in (fonte.ler("escritorio/eventos.jsonl") or "").splitlines()[-limite:]:
        linha = linha.strip()
        if not linha:
            continue
        try:
            saida.append(json.loads(linha))
        except json.JSONDecodeError:
            continue
    return saida


def ofertas_legado(fonte):
    """Ofertas no formato antigo (status.md sem oferta.json). Só no modo local."""
    if fonte.branch:
        return []
    saida = []
    for status in sorted((RAIZ / "ofertas").glob("*/status.md")):
        if status.parent.name.startswith("_") or (status.parent / "oferta.json").exists():
            continue
        texto = status.read_text(encoding="utf-8", errors="ignore")
        fases = re.findall(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", texto, re.M)
        fases = [f for f in fases if f[0] not in ("Fase",) and not f[0].startswith("-")]
        feitas = sum(1 for f in fases if re.search(r"feito|ok|pronto|conclu", f[2], re.I))
        saida.append({"id": status.parent.name, "nome": status.parent.name, "fase": "formato antigo", "estado": "",
                      "agente": "", "bloqueio": "", "atualizada": "", "feitas": feitas, "total": len(fases), "legado": True})
    return saida


def _quando(txt):
    try:
        d = datetime.fromisoformat(txt)
        return d if d.tzinfo else d.astimezone()
    except Exception:
        return None


def montar_estado(fonte):
    eventos = ler_eventos(fonte)
    agentes = {a: {"estado": "livre", "oferta": "", "msg": "", "t": ""} for a in AGENTES}
    for ev in eventos:
        nome = ev.get("agente", "")
        if nome not in agentes:
            continue  # evento de agente que saiu (ex.: produtor-do-material, gestor-de-campanha) ou do Rafael: só no feed
        estado = {"inicio": "trabalhando", "fim": "livre", "parada": "esperando", "erro": "erro"}.get(ev.get("tipo", ""))
        if estado:
            agentes[nome]["estado"] = estado
        agentes[nome].update({"oferta": ev.get("oferta", agentes[nome]["oferta"]), "msg": ev.get("msg", ""), "t": ev.get("t", "")})

    indice = {}
    bruto = fonte.ler("ofertas/_indice.json")
    if bruto:
        try:
            indice = json.loads(bruto)
        except json.JSONDecodeError:
            indice = {}
    ofertas = (indice.get("ofertas") or []) + ofertas_legado(fonte)
    atual_id = indice.get("atual") or (eventos[-1].get("oferta") if eventos else "")
    atual = next((o for o in ofertas if o.get("id") == atual_id), None)

    pesquisa = {}
    bruto = fonte.ler("conhecimento/painel.json")
    if bruto:
        try:
            pesquisa = json.loads(bruto)
        except json.JSONDecodeError:
            pesquisa = {}

    ultimas = [d for d in (_quando(e.get("t", "")) for e in eventos[-1:]) if d]
    ultimas += [d for d in (_quando(o.get("atualizada", "")) for o in ofertas) if d]
    ultima = max(ultimas) if ultimas else None
    idade_min = (datetime.now(timezone.utc) - ultima).total_seconds() / 60 if ultima else None
    trabalhando = any(a["estado"] == "trabalhando" for a in agentes.values())
    if fonte.erro:
        dados = "sem-conexao"
    elif ultima is None:
        dados = "vazio"
    elif trabalhando and idade_min is not None and idade_min > FRESCO_MIN:
        dados = "desatualizado"
    else:
        dados = "ao-vivo"

    return {
        "app": APP,
        "agora": datetime.now().strftime("%H:%M:%S"),
        "fonte": fonte.nome,
        "dados": dados,
        "erro": fonte.erro,
        "ultima_atualizacao": ultima.isoformat(timespec="seconds") if ultima else "",
        "idade_min": round(idade_min, 1) if idade_min is not None else None,
        "agentes": agentes,
        "eventos": eventos[-60:][::-1],
        "ofertas": ofertas,
        "atual": atual,
        "pesquisa": pesquisa,
        "ativos": sum(1 for a in agentes.values() if a["estado"] == "trabalhando"),
        "esperando": sum(1 for a in agentes.values() if a["estado"] == "esperando"),
    }


def criar_handler(fonte):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(PASTA), **kwargs)

        def _json(self, dados):
            corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(corpo)

        def do_GET(self):
            if self.path.startswith("/estado.json"):
                return self._json(montar_estado(fonte))
            if self.path.startswith("/saude"):
                return self._json({"app": APP, "versao": VERSAO, "fonte": fonte.nome, "raiz": str(RAIZ), "pid": os.getpid()})
            return super().do_GET()

        def log_message(self, *args):
            pass

    return Handler


def main(argv=None):
    cfg = argumentos(sys.argv[1:] if argv is None else argv)
    fonte = Fonte(cfg["branch"])
    if fonte.branch:
        print(f"Lendo eventos e ofertas do GitHub ({REPO}, branch {fonte.branch})")
    srv = ThreadingHTTPServer(("127.0.0.1", cfg["porta"]), criar_handler(fonte))
    print(f"Escritório da Agência rodando em http://127.0.0.1:{cfg['porta']}  (Ctrl+C pra parar)", flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
