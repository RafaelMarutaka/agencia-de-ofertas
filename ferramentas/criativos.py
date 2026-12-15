"""Apoio local à pesquisa de ganchos e à seleção de clipes da oferta."""
import argparse
from datetime import date
import json
import math
import subprocess
from urllib.parse import parse_qs, quote, urlsplit

import oferta
import fundos
import roteiros
import video_hd
from video_hd import numero


def buscar(termo):
    termo = " ".join(termo.split())
    if not termo or termo in {".", ".."}:
        raise ValueError("Informe a ação ou o objeto a pesquisar.")
    q = quote(termo, safe="")
    return {
        "TikTok": f"https://www.tiktok.com/search?q={q}",
        "Pexels": f"https://www.pexels.com/search/videos/{q}/",
        "Pixabay": f"https://pixabay.com/videos/search/{q}/",
        "Mixkit": "https://mixkit.co/free-stock-video/" + quote(termo.replace(" ", "-"), safe="") + "/",
    }


def campo(item, nome):
    v = item.get(nome)
    if not isinstance(v, str) or not v.strip() or v.strip().startswith("<"):
        raise ValueError(f"Campo ausente ou provisório: {nome}")
    return v.strip()


def taxa(a, b, escala=1):
    return round(escala * a / b, 4) if a is not None and b else None


def ranking(itens):
    grupos, vistos = {}, set()
    repetidos = []
    for item in itens:
        plataforma = campo(item, "plataforma").casefold()
        if "principio_hook" in item:
            roteiros.principio(item)
            campo(item, "hipotese_hook")
        url = urlsplit(campo(item, "url"))
        if url.scheme != "https" or not url.hostname or not url.path.strip("/"):
            raise ValueError("Informe o link direto do vídeo em HTTPS.")
        chave = (url.hostname.lower(), url.path.rstrip("/"))
        if chave[1] == "/watch":
            chave += (parse_qs(url.query).get("v", [url.query])[0],)
        if chave in vistos:
            repetidos.append(item["url"])
            continue
        vistos.add(chave)
        for k in ("views", "likes", "comentarios", "compartilhamentos", "seguidores"):
            n = item.get(k)
            if n is not None and (type(n) is not int or n < 0):
                raise ValueError(f"{k} deve ser inteiro não negativo ou null.")
        interacoes = [item.get(k) for k in ("likes", "comentarios", "compartilhamentos")]
        total = None if None in interacoes else sum(interacoes)
        views = item.get("views")
        referencia = item.get("mediana_views_comparaveis")
        if referencia is not None and (type(referencia) not in (int, float) or not math.isfinite(referencia) or referencia < 0):
            raise ValueError("mediana_views_comparaveis deve ser número não negativo ou null.")
        grupos.setdefault(plataforma, []).append({
            **item, "multiplo_views": taxa(views, referencia), "curtidas_pct": taxa(item.get("likes"), views, 100),
            "views_por_seguidor": taxa(views, item.get("seguidores")),
            "interacao_pct": taxa(total, views, 100),
        })
    saida = {}
    for plataforma, linhas in grupos.items():
        resumo = {"amostra": len(linhas)}
        for chave in ("views", "likes", "views_por_seguidor"):
            validas = [x for x in linhas if x.get(chave) is not None]
            resumo[chave] = sorted(validas, key=lambda x: (-x[chave], x["url"]))[:10]
        observados = [x for x in linhas if (x.get("multiplo_views") or 0) > 1
                      and isinstance(x.get("abertura"), str) and x["abertura"].strip()
                      and not x["abertura"].strip().startswith("<")]
        resumo["aberturas_acima_da_mediana"] = sorted(
            observados, key=lambda x: (-x["multiplo_views"], x["url"]))[:10]
        saida[plataforma] = resumo
    return {"plataformas": saida, "repetidos": repetidos}


def conferir(itens, raiz, pasta):
    vistos, cache, cortes = {}, {}, []
    for item in itens:
        for k in ("peca", "fala", "origem", "autor", "pais_origem"):
            campo(item, k)
        date.fromisoformat(campo(item, "conferido_em"))
        if item.get("uso_comercial") is not True:
            raise ValueError("Clipe pendente: confira a cena e o país de origem.")
        rel = campo(item, "arquivo")
        f = video_hd.localizar(rel, raiz, pasta)
        inicio, fim = numero(item.get("inicio_s")), numero(item.get("fim_s"))
        if f not in cache:
            cache[f] = video_hd.analisar(f)
        dados = cache[f]
        video_hd.exigir_hd(dados, rel, fonte=item)
        if inicio >= fim or fim > dados["duracao_s"]:
            raise ValueError(f"Trecho fora da duração ou invertido: {rel}")
        anterior = vistos.setdefault(dados["sha256"], str(rel))
        cortes.append({"peca": item["peca"], "arquivo": str(rel), **dados,
                       "inicio_s": inicio, "fim_s": fim,
                       "duplicado_de": anterior if anterior != str(rel) else None})
    return {"arquivos_unicos": len(vistos), "cortes": cortes}


def executar(acao, valor):
    if acao == "buscar":
        return buscar(valor)
    pasta = oferta.pasta(valor).resolve()
    if not (pasta / "oferta.json").is_file():
        raise ValueError("Oferta não encontrada.")
    if acao == "copy":
        return roteiros.lote(pasta, oferta.carregar(valor), exigir_texto=False)
    if acao == "entregas":
        return video_hd.entregas(pasta)
    if acao == "rodada-fundos":
        o = oferta.carregar(valor)
        oferta.exigir_dependencias(o, "fundos-tiktok")
        if o["partes"]["fundos-tiktok"]["estado"] in oferta.FEITO:
            raise ValueError("Para alterar um banco finalizado, reabra a fase de fundos.")
        return fundos.rodada(pasta)
    if acao == "fundos":
        return fundos.ler(pasta)
    nome = "organico.json" if acao == "ranking" else "broll/manifesto.json"
    arquivo = (pasta / "10-anuncios" / nome).resolve()
    if not arquivo.is_relative_to(pasta):
        raise ValueError("Lista fora da oferta.")
    itens = json.loads(arquivo.read_text(encoding="utf-8-sig"))
    if not isinstance(itens, list) or not itens or not all(isinstance(i, dict) for i in itens):
        raise ValueError("Esperava uma lista não vazia de objetos.")
    if acao == "ranking":
        return ranking(itens)
    return conferir(itens, oferta.area().resolve(), pasta)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("acao", choices=("buscar", "ranking", "fundos", "rodada-fundos", "conferir", "entregas", "copy"))
    parser.add_argument("valor", help="termo de busca ou ID da oferta")
    args = parser.parse_args()
    try:
        print(json.dumps(executar(args.acao, args.valor), ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, OverflowError, subprocess.SubprocessError) as erro:
        raise SystemExit(f"Confira os materiais: {erro}")
