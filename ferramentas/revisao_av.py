"""Prepara os dois canais de conferência e preserva o corte original."""
import argparse
import json
from pathlib import Path
import subprocess


def executar(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout


def faixas(arquivo):
    s = executar("ffprobe", "-v", "error", "-show_entries",
                 "stream=codec_type:stream_disposition=attached_pic", "-of", "json", str(arquivo))
    return [f["codec_type"] for f in json.loads(s)["streams"]
            if not f.get("disposition", {}).get("attached_pic")]


def preparar(original, saida):
    original, saida = Path(original).resolve(strict=True), Path(saida).resolve()
    if not original.is_file() or saida.is_relative_to(Path(__file__).resolve().parents[1]):
        raise ValueError("Use um corte local e uma pasta nova fora do clone.")
    pistas = faixas(original)
    if "video" not in pistas:
        raise ValueError("Falta faixa de vídeo.")
    saida.mkdir(parents=True, exist_ok=False)
    mudo, som = saida / "mudo.mp4", saida / "som.wav"
    inicio = ("ffmpeg", "-nostdin", "-v", "error", "-n", "-i", str(original), "-map_metadata", "-1")
    executar(*inicio, "-map", "0:V:0", "-an", "-c:v", "copy", str(mudo))
    if "audio" in pistas:
        executar(*inicio, "-map", "0:a:0", "-vn", "-c:a", "pcm_s16le", str(som))
    if faixas(mudo) != ["video"] or (som.exists() and faixas(som) != ["audio"]):
        raise ValueError("Falha na separação das faixas.")
    return dict(original=str(original), mudo=str(mudo), som=str(som) if som.exists() else None,
                audios=pistas.count("audio"), revisao="pendente de inspeção audiovisual")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("corte")
    p.add_argument("pasta")
    a = p.parse_args()
    try:
        print(json.dumps(preparar(a.corte, a.pasta), ensure_ascii=False, indent=2))
    except FileExistsError:
        raise SystemExit("Use outra pasta para preservar a revisão anterior.")
    except (OSError, ValueError, subprocess.CalledProcessError) as erro:
        raise SystemExit(f"Confira FFmpeg, ffprobe e o arquivo de entrada. Revisão pendente. {erro}")
