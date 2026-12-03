#!/usr/bin/env python3
"""Abre o escritório no navegador, reaproveitando o servidor se ele já estiver de pé.

Uso (na raiz do repositório):
    python escritorio/abrir.py                     # modo local (agentes rodando neste PC)
    python escritorio/abrir.py --github [branch]   # agentes rodando na nuvem: lê eventos e ofertas do GitHub
    python escritorio/abrir.py --sem-navegador     # só garante o servidor e imprime o endereço
    python escritorio/abrir.py --oferta <id>       # marca a oferta atual antes de abrir

O que faz:
1. Procura o escritório da agência a partir da porta 8765 (endpoint /saude).
2. Se achar, reaproveita. Se a porta estiver ocupada por OUTRO programa, não mexe nele e tenta a próxima.
3. Se não achar, sobe `servidor.py` em segundo plano, espera responder e abre o navegador.
4. Imprime numa linha: `ESCRITORIO <url> <reaproveitado|iniciado|remoto> <fonte>`.

Em sessão de nuvem (sem tela), não abre navegador: imprime como conectar o escritório do PC.
"""
import json
import os
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
APP = "escritorio-agencia-de-ofertas"
PORTA_BASE = int(os.environ.get("PORTA_ESCRITORIO", "8765"))
TENTATIVAS = 10


def saude(porta, timeout=1.0):
    """Devolve o JSON de /saude se for o nosso escritório, 'outro' se a porta tem outro programa, None se livre."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{porta}/saude", timeout=timeout) as r:
            dados = json.loads(r.read().decode("utf-8"))
            return dados if dados.get("app") == APP else "outro"
    except urllib.error.HTTPError:
        return "outro"
    except (urllib.error.URLError, ConnectionError, TimeoutError, OSError):
        import socket
        with socket.socket() as s:
            s.settimeout(0.3)
            return "outro" if s.connect_ex(("127.0.0.1", porta)) == 0 else None
    except (json.JSONDecodeError, UnicodeDecodeError):
        return "outro"


def sessao_na_nuvem():
    if os.environ.get("ESCRITORIO_FORCAR_LOCAL"):
        return False
    if os.environ.get("CLAUDE_CODE_REMOTE") or os.environ.get("CLAUDE_CODE_REMOTE_SESSION_ID"):
        return True
    return sys.platform.startswith("linux") and not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY")


def iniciar(porta, branch):
    cmd = [sys.executable, str(AQUI / "servidor.py"), "--porta", str(porta)]
    if branch:
        cmd += ["--github", branch]
    log = open(AQUI / ".servidor.log", "a", encoding="utf-8")
    extra = {"creationflags": 0x00000008 | 0x00000200} if os.name == "nt" else {"start_new_session": True}
    subprocess.Popen(cmd, cwd=str(RAIZ), stdout=log, stderr=log, stdin=subprocess.DEVNULL, **extra)
    for _ in range(50):
        time.sleep(0.2)
        s = saude(porta)
        if isinstance(s, dict):
            return s
    raise SystemExit(f"O servidor não respondeu na porta {porta}. Veja escritorio/.servidor.log")


def garantir(branch=None):
    fonte_pedida = f"github:{branch}" if branch else "local"
    ocupadas = []
    for porta in range(PORTA_BASE, PORTA_BASE + TENTATIVAS):
        s = saude(porta)
        if isinstance(s, dict):
            if s.get("fonte") == fonte_pedida and Path(s.get("raiz", "")).resolve() == RAIZ:
                return porta, "reaproveitado", s, ocupadas
            ocupadas.append((porta, f"outro escritório ({s.get('fonte')}, {s.get('raiz')})"))
            continue
        if s == "outro":
            ocupadas.append((porta, "outro programa"))
            continue
        return porta, "iniciado", iniciar(porta, branch), ocupadas
    raise SystemExit("Nenhuma porta livre entre %d e %d." % (PORTA_BASE, PORTA_BASE + TENTATIVAS - 1))


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    branch = None
    if "--github" in argv:
        i = argv.index("--github")
        prox = argv[i + 1] if len(argv) > i + 1 else ""
        branch = prox if prox and not prox.startswith("--") else "main"
    if "--oferta" in argv:
        oid = argv[argv.index("--oferta") + 1]
        subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "oferta.py"), "atual", oid], cwd=str(RAIZ), check=False,
                       stdout=subprocess.DEVNULL)

    if sessao_na_nuvem() and "--forcar" not in argv:
        print(f"ESCRITORIO remoto github:{branch or 'main'}")
        print("Esta sessão roda na nuvem e não alcança o navegador do seu PC. Pra ver o escritório ao vivo:")
        print(f"  1. no PC, na pasta do repositório: git pull && python escritorio/abrir.py --github {branch or 'main'}")
        print("  2. os agentes daqui fazem commit e push de escritorio/eventos.jsonl e ofertas/*/oferta.json ao fim de cada fase")
        print("  3. o painel mostra 'desatualizado' se a nuvem ficar mais de 20 min sem mandar novidade")
        return 0

    porta, como, s, ocupadas = garantir(branch)
    url = f"http://127.0.0.1:{porta}"
    for p, quem in ocupadas:
        print(f"porta {p} ocupada por {quem}: deixei como está")
    print(f"ESCRITORIO {url} {como} {s.get('fonte')}")
    if "--sem-navegador" not in argv:
        try:
            webbrowser.open(url)
        except Exception:
            print("não consegui abrir o navegador sozinho: abra o endereço acima")
    return 0


if __name__ == "__main__":
    sys.exit(main())
