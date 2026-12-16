"""Preços de catálogo. Use um valor por campo e indique a moeda da oferta."""
import re
from decimal import Decimal

def numero(v):
    if v is None or isinstance(v,bool):
        return None
    if isinstance(v,(int,float,Decimal)):
        d=Decimal(str(v))
        return d if d.is_finite() and d>=0 else None
    s=re.sub(r"\s","",str(v))
    m=re.fullmatch(r"[A-Za-z$€£¥₹₩₱₫/]*([0-9][0-9.,]*)[A-Za-z$€£¥₹₩₱₫]*",s)
    if not m:
        return None
    s=m[1]
    # 1.234 e 1,234 são agrupamentos de milhar. Frações de 3 dígitos usam campo numérico.
    if re.fullmatch(r"\d{1,3}([.,])\d{3}(?:\1\d{3})*",s):
        s=re.sub("[.,]","",s)
    elif re.fullmatch(r"(?:\d+|\d{1,3}(?:,\d{3})+)\.\d{1,2}",s):
        s=s.replace(",","")
    elif re.fullmatch(r"(?:\d+|\d{1,3}(?:\.\d{3})+),\d{1,2}",s):
        s=s.replace(".","").replace(",",".")
    elif not s.isdigit():
        return None
    return Decimal(s)

def moeda(valor):
    if valor is None or str(valor).strip()=="":
        return None  # sem valor não há moeda (senão "NONE" vira "NON")
    s=str(valor).strip().upper()
    for prefix,codigo in [("MX$","MXN"),("AR$","ARS"),("US$","USD"),("R$","BRL"),("€","EUR"),("£","GBP")]:
        if s.startswith(prefix) or s.endswith(prefix):
            return codigo
    m=re.search(r"^[A-Z]{3}|[A-Z]{3}$",s)
    return m[0] if m else None

def formatar(v,cod,idioma):
    cod=cod.upper()
    casas=0 if cod in ("JPY","KRW","CLP","VND") else 3 if cod in ("BHD","KWD","OMR","TND") else 2
    s=f"{v:,.{casas}f}"
    if idioma.lower().startswith(("pt","es-ar","es-es","de","fr","it")):
        s=s.translate(str.maketrans(".,",",."))
    return {"BRL":"R$","MXN":"MX$","ARS":"AR$","USD":"US$","EUR":"€"}.get(cod,cod)+" "+s
