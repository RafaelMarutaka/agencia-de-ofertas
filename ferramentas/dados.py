#!/usr/bin/env python3
"""Onde ficam os dados privados da agência (métricas reais, ids operacionais, histórico financeiro e as pastas
das ofertas reais) e como guardar tudo no repositório PRIVADO, pra nada se perder quando a sessão do Claude fecha.

O repositório público só tem a implementação, os modelos e exemplos fictícios. Os dados reais ficam num repositório
git privado seu (ex.: <seu-usuario>/agencia-de-ofertas-dados), clonado AO LADO deste:
    ../agencia-de-ofertas-dados/
        acompanhadas.json      ofertas acompanhadas: conta, campanhas, mercado, moeda, fuso, destino, objetivo
        metricas/              base diária versionada (ferramentas/metricas.py)
        entrada/<fonte>/       exportações que o operador solta pra importar (Meta CSV, Utmify, checkout, player)
        ofertas/<id>/          cópia das pastas das ofertas reais (histórico de aprendizado, linha do tempo, resultados)

Uso (na raiz do repositório público):
  python ferramentas/dados.py onde                 # qual pasta está em uso, se é git, se tem remoto e o que falta
  python ferramentas/dados.py salvar [-m "msg"]    # copia ofertas reais pra pasta privada, commit e push
  python ferramentas/dados.py restaurar [--forcar] # traz as ofertas reais da pasta privada pra ofertas/ (sessão nova)

Ordem pra achar a pasta: variável AGENCIA_DADOS > privado/config.json "dados.pasta" > ../agencia-de-ofertas-dados
(se existir) > privado/dados (só local: some com a sessão na nuvem; serve pra testar).
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(AQUI))
REPO_PRIVADO = "<seu-usuario>/agencia-de-ofertas-dados"  # crie o seu repositório privado no GitHub
_FORCADO = None  # testes


def raiz():
    if _FORCADO:
        return Path(_FORCADO)
    if os.environ.get("AGENCIA_DADOS"):
        return Path(os.environ["AGENCIA_DADOS"]).expanduser()
    try:
        import config
        p = config.pegar(config.carregar(), "dados.pasta")
        if p:
            p = Path(p).expanduser()
            return p if p.is_absolute() else (RAIZ / p)
    except Exception:
        pass
    vizinho = RAIZ.parent / "agencia-de-ofertas-dados"
    if vizinho.exists():
        return vizinho
    return RAIZ / "privado" / "dados"


def persistente():
    """(é git com remoto?, descrição)"""
    r = raiz()
    if not (r / ".git").exists():
        return False, f"{r} não é um repositório git: o que estiver aqui some quando a sessão na nuvem fechar"
    remoto = _git(["remote", "get-url", "origin"], r)
    if not remoto:
        return False, f"{r} é git, mas sem remoto (origin)"
    return True, f"{r} → {remoto}"


def _git(args, cwd):
    try:
        p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=120)
    except Exception:
        return ""
    return p.stdout.strip() if p.returncode == 0 else ""


def ofertas_reais():
    base = RAIZ / "ofertas"
    return [p for p in sorted(base.iterdir()) if p.is_dir() and not p.name.startswith("_")] if base.exists() else []


def copiar(origem, destino):
    for arq in origem.rglob("*"):
        if arq.is_dir() or "__pycache__" in arq.parts or arq.suffix == ".pyc":
            continue
        alvo = destino / arq.relative_to(origem)
        if alvo.exists() and alvo.stat().st_size == arq.stat().st_size and alvo.read_bytes() == arq.read_bytes():
            continue
        alvo.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(arq, alvo)


def salvar(msg=None, push=True):
    r = raiz()
    r.mkdir(parents=True, exist_ok=True)
    for p in ofertas_reais():
        copiar(p, r / "ofertas" / p.name)
    ok, desc = persistente()
    if not (r / ".git").exists():
        print(f"copiado para {r}, mas não é git: rode 'python ferramentas/dados.py onde' pra ver como guardar de vez")
        return 1
    _git(["add", "-A"], r)
    if not _git(["status", "--porcelain"], r):
        print(f"nada novo para salvar em {r}")
        return 0
    subprocess.run(["git", "commit", "-q", "-m", msg or "dados: atualização"], cwd=r)
    if push and ok:
        for _ in range(4):
            p = subprocess.run(["git", "-c", "push.negotiate=true", "push", "-q", "-u", "origin", "HEAD"], cwd=r,
                               capture_output=True, text=True)
            if p.returncode == 0:
                print(f"salvo e enviado: {desc}")
                return 0
        print("commit feito, mas o push falhou: " + p.stderr.strip()[-300:])
        return 1
    print(f"commit feito em {r} (sem remoto para enviar)")
    return 0


def restaurar(forcar=False):
    r = raiz() / "ofertas"
    if not r.exists():
        print(f"nada para restaurar: {r} não existe")
        return 0
    for p in sorted(r.iterdir()):
        if not p.is_dir():
            continue
        alvo = RAIZ / "ofertas" / p.name
        if alvo.exists() and not forcar:
            print(f"{p.name}: já existe em ofertas/ (use --forcar pra sobrescrever com a cópia privada)")
            continue
        copiar(p, alvo)
        print(f"{p.name}: restaurada")
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "onde":
        ok, desc = persistente()
        print(f"pasta de dados: {raiz()}")
        print(("persistente: " if ok else "ATENÇÃO: ") + desc)
        if not ok:
            print(f"Pra guardar de vez: git clone https://github.com/{REPO_PRIVADO} {RAIZ.parent / 'agencia-de-ofertas-dados'}")
        return 0
    if argv[0] == "salvar":
        msg = argv[argv.index("-m") + 1] if "-m" in argv else None
        return salvar(msg)
    if argv[0] == "restaurar":
        return restaurar("--forcar" in argv)
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
