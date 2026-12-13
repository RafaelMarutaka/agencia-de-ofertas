"""Armazenamento local da agência. Não usa remotos nem sincronização automática."""
import os
import shutil
import sys
from pathlib import Path
from datetime import datetime
from contextlib import contextmanager
import uuid

RAIZ = Path(__file__).resolve().parent.parent
_FORCADO = None

def raiz():
    if _FORCADO:
        return Path(_FORCADO).resolve()
    p = Path(os.environ.get("AGENCIA_DADOS") or Path.home() / "Agencia de Ofertas - Dados").expanduser()
    if not p.is_absolute():
        raise SystemExit("AGENCIA_DADOS precisa de um caminho absoluto.")
    p = p.resolve()
    if p.is_relative_to(RAIZ) or RAIZ.is_relative_to(p) or any((d / ".git").exists() for d in (p, *p.parents)):
        raise SystemExit("Escolha uma pasta privada fora do repositório e de outras árvores Git.")
    return p

def persistente():
    return True, str(raiz())

def gravar(arq, texto):
    arq.parent.mkdir(parents=True, exist_ok=True)
    tmp = arq.with_name("." + uuid.uuid4().hex + ".tmp")
    try:
        tmp.write_text(texto, encoding="utf-8")
        tmp.replace(arq)
    finally:
        tmp.unlink(missing_ok=True)

@contextmanager
def edicao(base):
    # Um escritor por índice, inclusive quando duas ofertas são alteradas.
    base.mkdir(parents=True, exist_ok=True)
    lock = base / ".escrita.lock"
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise SystemExit(f"Gravação em andamento. Aguarde e repita a operação. Verifique {lock} se persistir.")
    try:
        os.write(fd, str(os.getpid()).encode())
        yield
    finally:
        os.close(fd)
        lock.unlink(missing_ok=True)

def salvar(msg=None, push=False):
    if push:
        raise SystemExit("Envio automático desativado.")
    print("Dados locais em", raiz())
    return 0

def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    cmd = args[0] if args else "status"
    area = raiz()
    base = area / "ofertas"
    if cmd == "cenas":
        cenas = (area / "biblioteca-cenas").resolve()
        if not cenas.is_relative_to(area) or cenas == area:
            raise SystemExit("Biblioteca fora da área privada.")
        print(cenas)
        return
    if cmd in ("status", "pasta", "salvar"):
        print(base)
        return
    if cmd not in ("migrar", "restaurar"):
        raise SystemExit("Use status, pasta, cenas ou migrar [--confirmar].")
    antiga = RAIZ / "ofertas"
    if not antiga.is_dir():
        print("Nenhuma pasta de ofertas antigas neste projeto.")
        return
    if antiga.resolve().parent != RAIZ or base.resolve().parent != area:
        raise SystemExit("Verifique a origem e o destino da migração.")
    origens = [p for p in antiga.iterdir() if p.is_dir() and
               ((p / "oferta.json").is_file() or (p / "status.md").is_file() or p.name == "_mineracao")]
    for p in origens:
        print(p.name, "já existe, preservada" if (base / p.name).exists() else "copiar para " + str(base))
    if "--confirmar" not in args:
        print("Prévia. Use migrar --confirmar para copiar sem apagar a origem.")
        return
    with edicao(base):
        for p in origens:
            if (base / p.name).exists():
                continue
            if any(x.is_symlink() or getattr(x, "is_junction", lambda: False)() for x in [p,*p.rglob("*")]):
                raise SystemExit("Revise os links da oferta " + p.name)
            tmp = base / ("_copia-" + uuid.uuid4().hex)
            shutil.copytree(p, tmp)
            tmp.rename(base / p.name)

if __name__ == "__main__":
    main()
