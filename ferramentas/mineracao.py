"""Planeja buscas e confere evidências da mineração. Não consulta a Meta nem abre páginas."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import parse_qs, urlsplit

from operacao import busca

MATRIZ = (Path(__file__).resolve().parents[1] / ".claude/skills/minerador-de-oferta"
          / "references/palavras-chave.md")
MINIMOS = {"x1": 5, "tsl": 10, "vsl": 10}
# De onde a oferta saiu. "cabeca" = termo da lista de palavras-chave na primeira página de resultados.
ORIGENS = ("cabeca", "profunda", "anunciante", "dominio", "organico", "exterior")


def termos():
    """Lê as listas separadas por vírgulas da fonte de verdade da agência."""
    secao = ""
    for linha in MATRIZ.read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            secao = linha.split()[1]
        elif secao in {"5.2", "5.3", "5.4", "5.5", "5.6", "5.8", "5.10"} and ": " in linha and not linha.startswith(("Quando ", "No high ")):
            grupo, valores = linha.split(": ", 1)
            for termo in valores.rstrip(".").split(", "):
                yield secao, grupo, termo.split(" e outros ")[0].strip()


def plano(idioma, nicho, canais, faixa):
    """Página serve à descoberta de TSL e VSL. O destino decide a classificação."""
    es = idioma == "es"
    formatos, ofertas, dominios = [], [], []
    for sec, grupo, palavra in termos():
        if sec == "5.5":
            dominios.append(palavra)
        if faixa == "mid-high":
            if sec == "5.10" and grupo.endswith("(ES)" if es else "(PT)"):
                (ofertas if grupo.startswith("Funil") else formatos).append(palavra)
        elif es and sec == "5.6" and grupo in ("Formatos", "Oferta"):
            (formatos if grupo == "Formatos" else ofertas).append(palavra)
        elif not es and sec in ("5.2", "5.4"):
            (formatos if sec == "5.2" else ofertas).append(palavra)
    if not formatos or not ofertas or not dominios:
        raise ValueError("Confira formatos, ofertas e domínios em palavras-chave.md.")
    formatos.sort(key=lambda x: (x.casefold() != "pdf", "pdf" not in x.casefold()))
    tipo = "pagina" if "x1" not in canais else ("ambos" if set(canais) - {"x1"} else "whatsapp")
    # Intercale famílias. A saída é um ponto de partida, nunca um teto de consultas.
    sugestoes = []
    for i, formato in enumerate(formatos):
        sugestoes.append(f"{formato} {nicho}")
        if i < len(ofertas):
            sugestoes.append(f"{formato} {nicho} {ofertas[i]}")
        if i < len(dominios):
            sugestoes.append(f"{nicho} {dominios[i]}")
    return [busca(tipo, t) for t in dict.fromkeys(sugestoes)]


def texto(valor, nome):
    if not isinstance(valor, str) or not valor.strip() or valor.strip().startswith("<"):
        raise ValueError(f"Falta {nome}.")
    return " ".join(valor.split())


def dia(valor):
    return date.fromisoformat(texto(valor, "data de início ou coleta"))


def numero(valor, nome, minimo=0):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f"{nome} precisa ser inteiro a partir de {minimo}.")
    return valor


def url(valor):
    partes = urlsplit(texto(valor, "link"))
    if partes.scheme not in ("http", "https") or not partes.hostname:
        raise ValueError("Confira o link observado.")
    return partes


def classificar(d):
    """Deriva o canal do percurso registrado, sem confiar no rótulo do anúncio."""
    if not isinstance(d, dict):
        raise ValueError("Falta a observação do destino.")
    texto(d.get("evidencia"), "evidência do destino")
    destino = url(d.get("url"))
    host = destino.hostname.lower().rstrip(".")
    wa = host in {"wa.me", "api.whatsapp.com", "web.whatsapp.com", "whatsapp.com"}
    if d.get("direto") is True:
        partes = destino.path.strip("/")
        parametros = parse_qs(destino.query)
        if wa and (re.fullmatch(r"\+?[0-9]{6,15}|message/[a-zA-Z0-9]+", partes)
                   or (partes == "send" and parametros.get("phone"))):
            return "x1"
        # Certos anúncios mostram apenas o botão nativo que abre o WhatsApp.
        if (host in {"facebook.com", "www.facebook.com"} and partes == "ads/library"
                and d.get("botao_whatsapp") is True and parametros.get("id")):
            return "x1"
    if wa or host.endswith(".whatsapp.com") or d.get("direto") is True:
        raise ValueError("WhatsApp direto não confirmado.")
    if d.get("texto_venda") is True and d.get("compra_inicial") is True:
        return "tsl"
    if (d.get("texto_venda") is False and d.get("video") is True
            and d.get("compra_inicial") is False and d.get("depende_play") is True):
        pitch = numero(d.get("pitch_s"), "pitch_s", 1)
        numero(d.get("liberacao_s"), "liberacao_s", pitch)
        return "vsl"
    raise ValueError("Destino inconclusivo. Confira a página antes e depois do pitch.")


def pontuar(qtd, piso, dias, item):
    variacoes = numero(item.get("variacoes", 0), "variacoes")
    if variacoes > qtd:
        raise ValueError("Mais variações do que anúncios ativos.")
    pontos = {"tempo": sum(dias >= n for n in (7, 14, 30)),
              "volume": sum(qtd >= n for n in (piso + 1, 2 * piso, 3 * piso)),
              "variacoes": sum(variacoes >= n for n in (2, 5)),
              "produto": 0, "demanda": 0}
    for k in ("produto", "demanda"):
        if item.get("prova_" + k):
            url(item["prova_" + k])
            pontos[k] = 1
    riscos = item.get("riscos", [])
    if not isinstance(riscos, list):
        raise ValueError("Liste os riscos observados.")
    desconto = len({texto(r, "motivo do desconto").casefold() for r in riscos})
    pontos["descontos"] = -desconto
    return max(0, sum(pontos.values())), pontos


def validar_buscas(registros):
    if not isinstance(registros, list):
        raise ValueError("Registre as buscas da Biblioteca.")
    bases = {t.casefold() for _, _, t in termos()}
    feitas = set()
    for b in registros:
        if not isinstance(b, dict):
            raise ValueError("Busca inválida.")
        base = texto(b.get("base"), "termo da matriz").casefold()
        if base not in bases:
            raise ValueError(f"Termo fora da matriz: {base}")
        termo = texto(b.get("termo"), "consulta")
        if b.get("traducao"):
            base = texto(b["traducao"], "termo localizado").casefold()
        if not re.search(r"(?<!\w)" + re.escape(base) + r"(?!\w)", termo.casefold()):
            raise ValueError("A consulta precisa usar o termo da matriz ou sua tradução.")
        if numero(b.get("resultados"), "resultados") > 0:
            feitas.add((texto(b.get("pais"), "país").upper(), termo.casefold()))
    return feitas


def candidato(item, coleta, buscas):
    canal = classificar(item.get("destino"))
    pais = texto(item.get("pais"), "país").upper()
    termo = texto(item.get("termo"), "consulta de origem").casefold()
    tipo = "whatsapp" if canal == "x1" else "pagina"
    if (pais, termo) not in buscas or busca(tipo, termo)[tipo] != termo:
        raise ValueError("Consulta sem resultado registrado ou sufixo api incorreto para o canal.")
    chave = texto(item.get("chave"), "chave estável do produto").casefold()
    produto = texto(item.get("produto"), "produto")
    pagina = texto(item.get("page_id"), "page_id")
    if not pagina.isascii() or not pagina.isdigit():
        raise ValueError("Confira o ID da página na Biblioteca.")
    ativos = item.get("ativos")
    if not isinstance(ativos, dict) or not ativos:
        raise ValueError("Faltam IDs de anúncios ativos.")
    if canal == "x1" and item["destino"].get("botao_whatsapp") is True:
        link = url(item["destino"]["url"])
        if link.hostname in {"facebook.com", "www.facebook.com"}:
            if parse_qs(link.query)["id"][0] not in ativos:
                raise ValueError("O anúncio com botão nativo precisa constar nos ativos.")
    datas = {}
    for ad, inicio in ativos.items():
        if not isinstance(ad, str) or not ad.isascii() or not ad.isdigit():
            raise ValueError("Use IDs da Biblioteca.")
        if inicio is not None:
            datas[ad] = dia(inicio)
            if datas[ad] > coleta:
                raise ValueError("Anúncio posterior à coleta.")
    if not datas:
        raise ValueError("Nenhum ativo com data comprovada.")
    antigo = min(datas, key=datas.get)
    dias = (coleta - datas[antigo]).days
    piso = MINIMOS[canal]
    if dias < 3 or len(ativos) < piso:
        raise ValueError(f"{canal}: {dias} dias e {len(ativos)} ativos. Mínimo de 3 dias e {piso} ativos.")
    nota, pontos = pontuar(len(ativos), piso, dias, item)
    biblioteca = "https://www.facebook.com/ads/library/?"
    return {"produto": produto, "chave": chave, "canal": canal, "pais": pais,
            "ativos": len(ativos), "dias": dias, "nota": nota, "pontos": pontos,
            "biblioteca": biblioteca + f"active_status=active&ad_type=all&country={pais}&view_all_page_id={pagina}",
            "anuncio": biblioteca + "id=" + antigo, "destino": item["destino"]["url"]}


def conferir(doc):
    if not isinstance(doc, dict):
        raise ValueError("Informe um objeto de mineração.")
    canais = doc.get("canais")
    if (not isinstance(canais, list) or not canais
            or any(not isinstance(c, str) or c not in MINIMOS for c in canais)):
        raise ValueError("Escolha um ou mais canais entre x1, tsl e vsl.")
    alvo = numero(doc.get("minimo", 10), "minimo", 10)
    coleta = dia(doc.get("data"))
    if coleta > date.today():
        raise ValueError("Data de coleta futura.")
    buscas = validar_buscas(doc.get("buscas"))
    if not isinstance(doc.get("ofertas"), list):
        raise ValueError("Liste as ofertas.")
    ja = doc.get("ja_vistas", [])
    if not isinstance(ja, list):
        raise ValueError("ja_vistas é uma lista de page_id ou chaves.")
    ja = {str(v).casefold() for v in ja}
    ranking = {c: [] for c in canais}
    excluidas, vistos, anuncios = [], set(), set()
    aceitas = []
    for pos, item in enumerate(doc["ofertas"], 1):
        try:
            if not isinstance(item, dict):
                raise ValueError("Oferta inválida.")
            if {str(item.get("page_id", "")).casefold(), str(item.get("chave", "")).casefold()} & ja:
                raise ValueError("Já apresentada em mineração anterior.")
            r = candidato(item, coleta, buscas)
            if r["canal"] not in ranking:
                raise ValueError("Canal fora do pedido.")
            aceitas.append((pos, item, r))
        except ValueError as exc:
            excluidas.append({"linha": pos, "motivo": str(exc)})
    # Conserve a referência mais forte sem somar espelhos ou IDs repetidos.
    aceitas.sort(key=lambda t: (t[2]["nota"], t[2]["dias"], t[2]["ativos"]), reverse=True)
    for pos, item, r in aceitas:
        canal = r["canal"]
        url_destino = url(r["destino"])
        identidades = {(canal, "produto", r["chave"]),
                       (canal, "nome", item["page_id"], r["produto"].casefold())}
        if canal != "x1":
            # Preserve identificadores de produto, ignore parâmetros de rastreamento.
            params = parse_qs(url_destino.query)
            ids = tuple((k, tuple(params[k])) for k in ("id", "product", "produto", "sku") if k in params)
            identidades.add((canal, "pagina", url_destino.hostname, url_destino.path.rstrip("/"), ids))
        if vistos.intersection(identidades) or anuncios.intersection(item["ativos"]):
            excluidas.append({"linha": pos, "motivo": "Confira produto, destino ou IDs repetidos."})
            continue
        vistos.update(identidades)
        anuncios.update(item["ativos"])
        ranking[canal].append({"linha": pos, **r})
    faltam = {c: max(0, alvo - len(lista)) for c, lista in ranking.items()}
    origens = {}
    for lista in ranking.values():
        for r in lista:
            o = doc["ofertas"][r["linha"] - 1].get("origem")
            o = o if o in ORIGENS else "sem_origem"
            r["origem"] = o
            origens[o] = origens.get(o, 0) + 1
    total = sum(origens.values())
    rasas = origens.get("cabeca", 0) + origens.get("sem_origem", 0)
    saida = {"completa": not any(faltam.values()), "minimo_por_canal": alvo, "faltam": faltam,
             "ranking": ranking, "excluidas": excluidas, "origens": origens}
    if total and rasas * 3 > total:
        saida["aviso"] = (f"Lista rasa: {rasas} de {total} ofertas vieram de busca de cabeça ou sem origem. "
                          "Vá fundo (referencias/mineracao.md > Busca funda) antes de mostrar.")
    return saida


def vistas(base):
    """page_id e chaves de minerações anteriores na pasta privada, para não repetir ofertas."""
    arquivos = list(base.glob("_mineracao/*.json")) + list(base.glob("*/01-referencia/mineracao.json"))
    achados = set()
    for arq in arquivos:
        try:
            doc = json.loads(arq.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            continue
        for item in doc.get("ofertas", []) if isinstance(doc, dict) else []:
            if isinstance(item, dict):
                achados.update(str(item[k]) for k in ("page_id", "chave") if item.get(k))
    return sorted(achados)


def ler(arquivo):
    return conferir(json.loads(arquivo.read_text(encoding="utf-8-sig")))


def exigir(arquivo, canais=None):
    resultado = ler(arquivo)
    if canais and set(resultado["ranking"]) != set(canais):
        raise ValueError(f"Confira os canais do briefing: {', '.join(canais)}.")
    if not resultado["completa"]:
        raise ValueError(f"Mineração parcial. Continue a busca. Faltam {resultado['faltam']}.")
    return {c: len(v) for c, v in resultado["ranking"].items()}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    comandos = parser.add_subparsers(dest="cmd", required=True)
    gerar = comandos.add_parser("buscas")
    gerar.add_argument("idioma", choices=("pt", "es"))
    gerar.add_argument("nicho")
    gerar.add_argument("canais", nargs="+", choices=tuple(MINIMOS))
    gerar.add_argument("--faixa", choices=("low", "mid-high"), default="low")
    comandos.add_parser("conferir").add_argument("arquivo", type=Path)
    comandos.add_parser("vistas", help="lista page_id e chaves já mineradas (vão em ja_vistas)")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "buscas":
            saida = plano(args.idioma, args.nicho, args.canais, args.faixa)
        elif args.cmd == "vistas":
            import dados
            saida = vistas(dados.raiz() / "ofertas")
        else:
            saida = ler(args.arquivo)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(saida, ensure_ascii=False, indent=2))
    if args.cmd == "conferir" and not saida["completa"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
