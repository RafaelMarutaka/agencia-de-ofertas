#!/usr/bin/env python3
"""Ponte entre a agência e a skill: gera a página de uma oferta a partir da pasta dela.

Uso (na raiz do repositório da agência):
  python .claude/skills/pagina-de-vendas/scripts/da_oferta.py <id-da-oferta> [--conferir] [--permitir-sem-link]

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
        if (p / "CLAUDE.md").is_file() and (p / "ferramentas" / "oferta.py").is_file():
            return p
    raise SystemExit("Rode na pasta do repositório agencia-de-ofertas (não achei CLAUDE.md e ferramentas/oferta.py).")


from valores import numero as num, moeda, formatar
from urllib.parse import urlsplit

def ativo(url):
    try:
        u=urlsplit(url or "")
        return u.scheme=="https" and bool(u.hostname) and not u.username and not re.search(r"\s",url)
    except ValueError:
        return False

def valor_de(valor):
    # O briefing também aceita a legenda completa do preço riscado.
    if isinstance(valor, str):
        return re.sub(r"^de\s+|\s+por\s+apenas$", "", valor.strip(), flags=re.I)
    return valor


def validar(o,cfg,previa=False):
    erros=[]
    planos=cfg.get("planos") or {}
    links={x["nome"]:x.get("url") for x in o.get("links",[]) if x.get("status")=="ativo"}
    cod=o.get("moeda") or cfg.get("moeda")
    if o.get("moeda") and cfg.get("moeda") and o["moeda"]!=cfg["moeda"]:
        erros.append("moeda difere da oferta")
    if not previa and not cod:
        erros.append("confirme a moeda da venda")
    if cod:
        cfg["moeda"]=cod
    for k in ("idioma","fuso"):
        if o.get(k):
            if cfg.get(k) and cfg[k]!=o[k]:
                erros.append(k+" diferente da ficha")
            cfg[k]=o[k]
    for key,aliases in [("basico",("basico","básico")),("completo",("completo","premium")),("popup",("popup","upsell"))]:
        pl=cfg.get("upsell") if key=="popup" else planos.get(key)
        if key=="popup" and not pl:
            continue
        if not pl:
            erros.append("plano ausente: "+key)
            continue
        href=links.get("checkout-"+key)
        if not previa and (not ativo(href) or pl.get("link")!=href):
            erros.append("checkout inativo ou divergente: "+key)
        preco=pl.get("preco")
        if key == "popup":
            if "por" not in pl and preco is not None:
                pl["por"] = preco
            if preco is not None and (num(preco) != num(pl.get("por")) or moeda(preco) not in (None, cod)):
                erros.append("preços conflitantes no popup")
            preco = pl.get("por")
        tab=o.get("planos",{})
        ficha=next((tab[a].get("preco") for a in aliases if a in tab),None)
        if num(preco) is None or (not previa or ficha is not None) and num(preco)!=num(ficha):
            erros.append("preço diferente da ficha: "+key)
        if any(moeda(x) and cod and moeda(x)!=cod for x in (preco,ficha)):
            erros.append("moeda incompatível: "+key)
    bonus=cfg.get("bonus") or {}
    itens=bonus.get("itens") or []
    nums=[num(i.get("valor")) for i in itens]
    if any(cod and moeda(i.get("valor")) not in (None,cod) for i in itens):
        erros.append("moeda de bônus incompatível")
    if itens and None in nums and not previa:
        erros.append("verifique todos os valores de bônus")
    basico=num((planos.get("basico") or {}).get("preco"))
    if itens and None not in nums and basico is not None and cod:
        for obj,k,total in [(bonus,"total",sum(nums)),(planos.get("completo",{}),"de",basico+sum(nums))]:
            valor = valor_de(obj.get(k)) if k == "de" else obj.get(k)
            if valor not in (None, "") and (num(valor)!=total or moeda(valor) not in (None,cod)):
                erros.append("soma de bônus ou De divergente")
            elif not obj.get(k):
                obj[k]=formatar(total,cod,cfg.get("idioma","pt-BR"))
    return erros

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    raiz = achar_raiz()
    oid = args[0]
    sys.path.insert(0,str(raiz/"ferramentas"))
    import oferta
    o = oferta.carregar(oid)
    if o.get("canal") == "whatsapp":
        raise SystemExit("Para X1 direto, valide o fluxo em 09-whatsapp/fluxo.md.")
    base = oferta.pasta(oid)
    previa = "--previa" in sys.argv or "--permitir-sem-link" in sys.argv
    briefing_arq = base / "07-pagina" / "briefing.json"
    if not briefing_arq.exists():
        raise SystemExit(f"Falta {briefing_arq} (o copywriter-pagina escreve ele).")
    oferta.exigir_dependencias(o, "pagina", inicio=previa)
    cfg = json.loads(briefing_arq.read_text(encoding="utf-8"))
    links = {l["nome"]: l["url"] for l in o.get("links", []) if l.get("status") == "ativo" and l.get("url")}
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

    erros=validar(o,cfg,previa)
    if erros:
        raise SystemExit("Revise antes de gerar: " + " | ".join(erros))
    if previa:
        print("PRÉVIA LOCAL. Uso exclusivo para conferência.")
        briefing_arq=base/"07-pagina"/"briefing-previa.json"
        for plano in [*planos.values(),cfg.get("upsell")]:
            if isinstance(plano,dict):  # "planos" também guarda pill, título e rodapé da seção
                plano["link"]=""
        cfg["rastreio"]={}
    briefing_arq.write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    site=base/"07-pagina"/("previa" if previa else "site")
    subprocess.run([sys.executable, str(AQUI / "build.py"), str(briefing_arq), str(site)], check=True)
    if "--conferir" in sys.argv:
        extra = ["--permitir-sem-link"] if previa else []
        r = subprocess.run([sys.executable, str(AQUI / "conferir.py"), str(site / "index.html"), *extra])
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
