"""Regras comuns de vídeo para fundos, cortes, VSL e exportações."""
import hashlib
import json
import math
from pathlib import Path
import subprocess


def numero(n):
    if type(n) not in (float, int) or not math.isfinite(n) or n < 0:
        raise ValueError("Use segundos numéricos não negativos.")
    return n


def localizar(rel, raiz, pasta, *, entrega=False):
    if not isinstance(rel, str) or not rel.strip():
        raise ValueError("Informe o arquivo local de vídeo.")
    arq = Path(rel)
    if arq.anchor or ".." in arq.parts or ":" in rel:
        raise ValueError("Use caminho relativo à raiz privada.")
    f = (raiz / arq).resolve()
    if not f.is_relative_to(pasta.resolve()) and (entrega or not f.is_relative_to(raiz / "biblioteca-cenas")):
        raise ValueError("Arquivo fora da oferta ou biblioteca privada.")
    if f.suffix.lower() not in (".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg") or not f.is_file():
        raise ValueError(f"Vídeo local ausente ou formato inválido: {rel}")
    return f


def analisar(arquivo):
    cmd = ["ffprobe", "-v", "error", "-protocol_whitelist", "file",
           "-select_streams", "V:0", "-show_entries",
           "stream=width,height,duration:format=duration", "-of", "json", str(arquivo)]
    try:
        p = subprocess.run(cmd, capture_output=True, check=True, timeout=30)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(f"Não foi possível medir {arquivo.name} com ffprobe. Verifique a instalação e a mídia.") from exc
    info = json.loads(p.stdout)
    if not info.get("streams"):
        raise ValueError(f"Não há vídeo em {arquivo.name}")
    video = info["streams"][0]
    tempos = [numero(float(d)) for d in (video.get("duration"), info.get("format", {}).get("duration"))
              if d not in (None, "N/A")]
    if not tempos or not min(tempos) or not video.get("width") or not video.get("height"):
        raise ValueError(f"Duração ou dimensão ausente em {arquivo.name}")
    with arquivo.open("rb") as f:
        sha = hashlib.file_digest(f, "sha256").hexdigest()
    return {"sha256": sha, "largura": video["width"], "altura": video["height"],
            "duracao_s": min(tempos)}


def exigir_hd(dados, nome, *, fonte=None):
    menor, maior = sorted((dados["largura"], dados["altura"]))
    if menor >= 1080 and maior >= 1920:
        return
    if fonte and fonte.get("origem") == "geracao_creditos" and (menor, maior) == (720, 1280):
        if (fonte.get("uso_comercial") is True and fonte.get("autorizacao_creditos") is True
                and all(isinstance(fonte.get(k), str) and fonte[k].strip() and not fonte[k].strip().startswith("<")
                        for k in ("servico", "id_geracao"))):
            return
        raise ValueError(f"{nome}: registre serviço, ID e autorização da geração com créditos.")
    raise ValueError(f"{nome}: {dados['largura']}×{dados['altura']}. Mínimo 1080p (1080×1920 ou 1920×1080).")


def entregas(pasta):
    """Todos os renders do lote, inclusive hooks alternativos e a VSL quando produzida."""
    arq = (pasta / "10-anuncios/criativos/entregas.json").resolve()
    if not arq.is_relative_to(pasta.resolve()) or not arq.is_file():
        raise ValueError("Falta 10-anuncios/criativos/entregas.json.")
    itens = json.loads(arq.read_text("utf-8-sig"))
    if not isinstance(itens, list) or not itens:
        raise ValueError("Informe a lista de entregas de vídeo.")
    saida = {}
    for item in itens:
        if not isinstance(item, dict) or not isinstance(item.get("peca"), str) or not item["peca"].strip():
            raise ValueError("Indique a peça de cada exportação.")
        ident = item["peca"].strip()
        if ident in saida:
            raise ValueError(f"ID de entrega repetido: {ident}")
        f = localizar(item.get("arquivo"), pasta, pasta, entrega=True)
        dados = analisar(f)
        exigir_hd(dados, f.name)
        saida[ident] = dados
    return saida
