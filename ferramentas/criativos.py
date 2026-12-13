"""Apoio local à pesquisa de ganchos e à seleção de clipes da oferta."""
import argparse
from datetime import date
import hashlib
import json
import math
from pathlib import Path
import subprocess
from urllib.parse import parse_qs, quote, urlsplit

import oferta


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
        grupos.setdefault(plataforma, []).append({
            **item, "curtidas_pct": taxa(item.get("likes"), views, 100),
            "views_por_seguidor": taxa(views, item.get("seguidores")),
            "interacao_pct": taxa(total, views, 100),
        })
    saida = {}
    for plataforma, linhas in grupos.items():
        resumo = {"amostra": len(linhas)}
        for chave in ("views", "likes", "views_por_seguidor"):
            validas = [x for x in linhas if x.get(chave) is not None]
            resumo[chave] = sorted(validas, key=lambda x: (-x[chave], x["url"]))[:10]
        saida[plataforma] = resumo
    return {"plataformas": saida, "repetidos": repetidos}


def numero(n):
    if type(n) not in (float, int) or not math.isfinite(n) or n < 0:
        raise ValueError("Use segundos numéricos não negativos.")
    return n


def analisar(arquivo):
    cmd = ["ffprobe", "-v", "error", "-protocol_whitelist", "file",
           "-select_streams", "V:0", "-show_entries",
           "stream=width,height,duration:format=duration", "-of", "json", str(arquivo)]
    try:
        p = subprocess.run(cmd, capture_output=True, check=True, timeout=30)
    except FileNotFoundError:
        raise ValueError("ffprobe indisponível. Confira os clipes manualmente.") from None
    info = json.loads(p.stdout)
    if not info.get("streams"):
        raise ValueError(f"Não há vídeo em {arquivo.name}")
    video = info["streams"][0]
    tempos = [numero(float(d)) for d in (video.get("duration"), info.get("format", {}).get("duration"))
              if d not in (None, "N/A")]
    if not tempos or not video.get("width") or not video.get("height"):
        raise ValueError(f"Duração ou dimensão ausente em {arquivo.name}")
    with arquivo.open("rb") as f:
        sha = hashlib.file_digest(f, "sha256").hexdigest()
    return {"sha256": sha, "largura": video["width"], "altura": video["height"],
            "duracao_s": min(tempos)}


def conferir(itens, raiz, pasta):
    biblioteca = raiz / "biblioteca-cenas"
    vistos, cache, cortes = {}, {}, []
    for item in itens:
        for k in ("peca", "fala", "origem", "autor", "licenca"):
            campo(item, k)
        date.fromisoformat(campo(item, "conferido_em"))
        if item.get("uso_comercial") is not True:
            raise ValueError("Permissão de uso comercial pendente.")
        rel = Path(campo(item, "arquivo"))
        if rel.anchor or ".." in rel.parts or ":" in str(rel):
            raise ValueError("Use caminho relativo à raiz privada.")
        f = (raiz / rel).resolve()
        if not (f.is_relative_to(pasta) or f.is_relative_to(biblioteca)):
            raise ValueError("Arquivo fora da oferta ou biblioteca privada.")
        if f.suffix.lower() not in (".mp4", ".mov", ".webm", ".mkv", ".m4v") or not f.is_file():
            raise ValueError(f"Vídeo local ausente ou formato inválido: {rel}")
        inicio, fim = numero(item.get("inicio_s")), numero(item.get("fim_s"))
        if f not in cache:
            cache[f] = analisar(f)
        dados = cache[f]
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
    parser.add_argument("acao", choices=("buscar", "ranking", "conferir"))
    parser.add_argument("valor", help="termo de busca ou ID da oferta")
    args = parser.parse_args()
    try:
        print(json.dumps(executar(args.acao, args.valor), ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, OverflowError, subprocess.SubprocessError) as erro:
        raise SystemExit(f"Confira os materiais: {erro}")
