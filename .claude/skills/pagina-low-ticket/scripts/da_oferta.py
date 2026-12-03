#!/usr/bin/env python3
"""Ponte entre a agência e a skill: gera a página de uma oferta a partir da pasta dela.

Uso (na raiz do repositório da agência):
  python .claude/skills/pagina-low-ticket/scripts/da_oferta.py <id-da-oferta> [--conferir] [--permitir-sem-link]

Lê:
  ofertas/<id>/07-pagina/briefing.json   (JSON da skill, escrito pelo copywriter-pagina)
  ofertas/<id>/oferta.json               (preços da ficha aprovada, links de checkout, pixel)
Faz:
  1. completa os links vazios de cada plano com os links registrados na oferta
     (checkout-basico, checkout-completo, checkout-popup) e o pixel da Meta / Utmify registrados como recurso;
  2. confere se os preços do briefing batem com os planos da ficha (oferta.json > planos);
  3. gera ofertas/<id>/07-pagina/site/index.html com o build.py;
  4. com --conferir, roda o conferir.py (celular, desktop e botões de cada plano).
Sai com código 1 se algum preço divergir ou se a conferência falhar.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def achar_raiz():
    for p in [Path.cwd(), *Path.cwd().parents]:
        if (p / "ofertas").is_dir() and (p / "ferramentas" / "oferta.py").exists():
            return p
    raise SystemExit("Rode na pasta do repositório agencia-de-ofertas (não achei ofertas/ e ferramentas/oferta.py).")


def num(preco):
    m = re.search(r"(\d[\d.]*),(\d{2})", preco or "") or re.search(r"(\d+)()", preco or "")
    if not m:
        return None
    inteiro = m.group(1).replace(".", "")
    return float(inteiro + ("." + m.group(2) if m.group(2) else ""))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    raiz = achar_raiz()
    oid = args[0]
    base = raiz / "ofertas" / oid
    briefing_arq = base / "07-pagina" / "briefing.json"
    if not briefing_arq.exists():
        raise SystemExit(f"Falta {briefing_arq.relative_to(raiz)} (o copywriter-pagina escreve ele).")
    o = json.loads((base / "oferta.json").read_text(encoding="utf-8"))
    cfg = json.loads(briefing_arq.read_text(encoding="utf-8"))
    links = {l["nome"]: l["url"] for l in o.get("links", []) if l.get("status") in ("ativo", "rascunho") and l.get("url")}
    mudou, divergencias = [], []

    planos = cfg.setdefault("planos", {})
    for chave, nome_link in (("basico", "checkout-basico"), ("completo", "checkout-completo")):
        pl = planos.get(chave)
        if pl is not None and not pl.get("link") and links.get(nome_link):
            pl["link"] = links[nome_link]
            mudou.append(f"{chave}.link")
    if cfg.get("upsell") and not cfg["upsell"].get("link") and links.get("checkout-popup"):
        cfg["upsell"]["link"] = links["checkout-popup"]
        mudou.append("upsell.link")

    if not cfg.get("idioma"):
        idioma = o.get("idioma") or ""
        if idioma:
            cfg["idioma"] = idioma
            mudou.append("idioma")
    rast = cfg.setdefault("rastreio", {})
    for r in o.get("recursos", []):
        if r.get("tipo") == "pixel" and r.get("plataforma") == "meta" and not rast.get("meta_pixel_id"):
            rast["meta_pixel_id"] = str(r["id"])
            mudou.append("rastreio.meta_pixel_id")
        if r.get("tipo") == "pixel" and r.get("plataforma") == "utmify" and not rast.get("utmify_pixel_id"):
            rast["utmify_pixel_id"] = str(r["id"])
            mudou.append("rastreio.utmify_pixel_id")

    ficha = o.get("planos") or {}
    apelidos = {"basico": ["basico", "básico"], "completo": ["completo", "premium"]}
    for chave, nomes in apelidos.items():
        oficial = next((ficha[n]["preco"] for n in nomes if n in ficha and ficha[n].get("preco")), None)
        pagina = (planos.get(chave) or {}).get("preco")
        if oficial and pagina and num(oficial) != num(pagina):
            divergencias.append(f"plano {chave}: ficha {oficial} x página {pagina}")
        if not oficial:
            print(f"aviso: a oferta não tem preço registrado pro plano {chave} (python ferramentas/oferta.py preco {oid} --plano {chave} --valor ...)")

    if mudou:
        briefing_arq.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("briefing completado com:", ", ".join(mudou))
    if divergencias:
        print("PREÇO DIFERENTE DA FICHA:", *divergencias, sep="\n  ")
        sys.exit(1)

    site = base / "07-pagina" / "site"
    subprocess.run([sys.executable, str(AQUI / "build.py"), str(briefing_arq), str(site)], check=True)
    if "--conferir" in sys.argv:
        extra = ["--permitir-sem-link"] if "--permitir-sem-link" in sys.argv else []
        r = subprocess.run([sys.executable, str(AQUI / "conferir.py"), str(site / "index.html"), *extra])
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
