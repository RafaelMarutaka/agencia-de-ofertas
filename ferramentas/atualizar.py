"""Atualização sob demanda do clone oficial. Não envia commits ou dados locais."""
import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import subprocess
import sys
import uuid

BASE = Path(__file__).resolve().parents[1]
SLUG = "RafaelMarutaka/agencia-de-ofertas"
URL = "https://github.com/" + SLUG + ".git"
ORIGENS = {u.lower() + sufixo for u in ("https://github.com/" + SLUG,
           "git@github.com:" + SLUG, "ssh://git@github.com/" + SLUG)
           for sufixo in ("", ".git")}


def git(base, *args, verificar=True):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_OPTIONAL_LOCKS="0")
    r = subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=base, env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       timeout=120)
    if verificar and r.returncode:
        raise ValueError("Falha no Git (" + args[0] + "). Confira rede, histórico e permissões.")
    return r


def conferir(base):
    if Path(git(base, "rev-parse", "--show-toplevel").stdout.strip()).resolve() != base:
        raise ValueError("Use um clone Git da Agência na raiz do projeto.")
    if git(base, "branch", "--show-current").stdout.strip() != "main":
        raise ValueError("Preserve a branch atual. O atualizador só trabalha na main.")
    if git(base, "remote", "get-url", "origin").stdout.strip().lower() not in ORIGENS:
        raise ValueError("Origem diferente do projeto oficial. Nenhuma atualização aplicada.")
    if git(base, "status", "--porcelain", "--untracked-files=normal").stdout:
        raise ValueError("Há alterações locais. Guarde seu trabalho e revise antes de atualizar.")
    if (base / ".agencia-codex.lock").exists() or (base / "AGENTS.override.md").exists():
        raise ValueError("Confira a sincronização em curso ou as regras locais.")
    for item in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-apply", "rebase-merge"):
        if (base / git(base, "rev-parse", "--git-path", item).stdout.strip()).exists():
            raise ValueError("Há uma operação Git em curso.")
    return git(base, "rev-parse", "HEAD").stdout.strip()


def buscar(base):
    # O nome local não controla a URL usada pelo download.
    if git(base, "ls-remote", "--get-url", URL).stdout.strip() != URL:
        raise ValueError("A configuração local redireciona a origem oficial.")
    git(base, "fetch", "--no-tags", "--no-recurse-submodules", URL, "refs/heads/main")
    return git(base, "rev-parse", "--verify", "FETCH_HEAD^{commit}").stdout.strip()


def codex(base, acao):
    subprocess.run([sys.executable, "-B", str(base / "ferramentas/codex_agencia.py"), acao],
                   cwd=base, check=True)


def preservar_gerados(base):
    # Reutiliza a mesma validação de hashes do sincronizador, sem gravar.
    subprocess.run([sys.executable, "-B", "-c",
                    "import codex_agencia as c; c.planejar(c.compilar()[0])"],
                   cwd=base / "ferramentas", check=True)


def atualizar(base, aplicar=False, esperado=None, sincronizar=False):
    anterior = conferir(base)
    alvo = buscar(base)
    if not re.fullmatch(r"[0-9a-f]{40,64}", alvo):
        raise ValueError("Revisão remota inválida.")
    if esperado and esperado != alvo:
        raise ValueError("A main mudou desde a consulta. Refaça a comparação.")
    if git(base, "merge-base", "--is-ancestor", anterior, alvo, verificar=False).returncode:
        raise ValueError("Histórico local adiantado ou divergente. Preserve seus commits.")
    print("Versão local:", anterior, "Versão disponível:", alvo, flush=True)
    if anterior != alvo:
        print(git(base, "log", "--oneline", "--no-decorate", "-15", anterior+".."+alvo).stdout)
        print(git(base, "diff", "--stat", anterior, alvo).stdout, flush=True)
    usar_codex = sincronizar or (base / ".agents/agencia/manifesto.json").exists()
    if not aplicar:
        print("Consulta concluída. Nenhum arquivo de trabalho alterado.")
        return
    novos = git(base, "diff", "--no-renames", "--diff-filter=A", "--name-only", "-z",
                anterior, alvo).stdout
    for rel in filter(None, novos.split("\0")):
        caminho = base / rel
        if caminho.exists() or caminho.is_symlink() or caminho.resolve() != caminho:
            raise ValueError("Um caminho local colide com a nova versão. Revise antes de atualizar.")
    if usar_codex:
        preservar_gerados(base)
    if conferir(base) != anterior:
        raise ValueError("O clone mudou durante a consulta. Repita a operação.")
    if anterior != alvo:
        nome = "_backup/atualizacao-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
        nome += "-" + uuid.uuid4().hex[:8]
        git(base, "branch", nome, anterior)
        print("Backup local:", nome, flush=True)
        # --no-overwrite-ignore também protege personalizados ignorados pelo Git.
        git(base, "merge", "--ff-only", "--no-overwrite-ignore", "--no-edit", alvo)
        if git(base, "rev-parse", "HEAD").stdout.strip() != alvo:
            raise ValueError("O HEAD mudou durante a atualização. Confira o backup.")
    if usar_codex:
        try:
            codex(base, "sincronizar")
            codex(base, "verificar")
        except (OSError, subprocess.CalledProcessError) as exc:
            raise ValueError("Código na revisão indicada. Sincronização do Codex incompleta. "
                             "Preserve as cópias locais, resolva o conflito e repita.") from exc
    print("Código atualizado. Reabra a conversa na pasta da Agência.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--aplicar", action="store_true")
    p.add_argument("--esperado", help="SHA completo apresentado na consulta")
    p.add_argument("--codex", action="store_true", help="Sincronizar mesmo na primeira instalação")
    args = p.parse_args()
    try:
        if sys.version_info < (3, 12):
            raise ValueError("Use Python 3.12 ou mais recente.")
        atualizar(BASE, args.aplicar, args.esperado, args.codex)
    except (OSError, subprocess.SubprocessError, ValueError) as erro:
        raise SystemExit(f"Agência: {erro}")
