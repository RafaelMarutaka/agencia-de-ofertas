"""Confere as evidências da busca no TikTok. Não pesquisa nem concede direitos de uso."""
from datetime import date
import hashlib
import json
import re
import dados as armazenamento
import video_hd
from urllib.parse import urlsplit


META = 50
LISTA = "10-anuncios/fundos-tiktok.json"


def texto(obj, chave):
    valor = obj.get(chave)
    if not isinstance(valor, str) or not valor.strip() or valor.strip().startswith("<"):
        raise ValueError(f"Preencha {chave} com dados da pesquisa.")
    return valor.strip()


def id_video(video):
    if not isinstance(video, dict):
        raise ValueError("Vídeo inválido.")
    url = urlsplit(texto(video, "url"))
    ref = re.fullmatch(r"/@[^/]+/video/([0-9]+)/?", url.path)
    if url.scheme != "https" or url.hostname not in ("www.tiktok.com", "tiktok.com", "m.tiktok.com") or not ref:
        raise ValueError("Use o link direto do TikTok com /@perfil/video/ID.")
    return ref[1]


def resumir(dados):
    if not isinstance(dados, dict):
        raise ValueError("Informe buscas e vídeos do TikTok.")
    buscas = dados.get("buscas")
    if not isinstance(buscas, list) or not buscas:
        raise ValueError("Registre a busca no TikTok mesmo quando houver clipes no banco.")
    for busca in buscas:
        if not isinstance(busca, dict):
            raise ValueError("Busca inválida.")
        texto(busca, "termo")
        date.fromisoformat(texto(busca, "data"))
        texto(busca, "resultado")
    videos = dados.get("videos")
    if not isinstance(videos, list):
        raise ValueError("Informe a lista videos.")
    vistos = set()
    autorizados = 0
    for video in videos:
        ident = id_video(video)
        if ident in vistos:
            raise ValueError(f"TikTok repetido: {ident}")
        vistos.add(ident)
        for campo in ("acao", "angulo"):
            texto(video, campo)
        v = video.get("views")
        if v is not None and (type(v) is not int or v < 0):
            raise ValueError("views deve ser inteiro não negativo ou null.")
        if video.get("conferido") is not True or type(video.get("uso_comercial")) is not bool:
            raise ValueError("Verifique a cena e registre uso_comercial como true ou false. "
                             "Use true só para vídeo de outro país, fora o da campanha.")
        if video["uso_comercial"]:
            texto(video, "pais_origem")
            autorizados += 1
    return {"meta": META, "selecionados": len(vistos), "autorizados": autorizados,
            "faltam": max(0, META - len(vistos)), "lacuna": dados.get("lacuna") or ""}


RODADA = "10-anuncios/rodada-fundos.json"
ESTRATEGIAS = (
    "Procure outras ações e objetos do roteiro no idioma local.",
    "Varie os sinônimos, o enquadramento e a etapa da tarefa.",
    "Explore outros perfis do nicho e hashtags relacionadas.",
    "Traduza a ação para outro idioma e varie o país de origem.",
)


def caminho(pasta, nome):
    arquivo = (pasta / nome).resolve()
    if not arquivo.is_relative_to(pasta.resolve()):
        raise ValueError("Lista fora da oferta.")
    return arquivo


def ler(pasta):
    arquivo = caminho(pasta, LISTA)
    if not arquivo.is_file():
        raise ValueError(f"Falta {LISTA}.")
    return avaliar(pasta, json.loads(arquivo.read_text("utf-8-sig")))


def avaliar(pasta, dados, cache=None):
    if cache is None:
        cache = {}
    resumo = resumir(dados)
    hashes, familias = set(), set()
    sem_familia = 0
    problemas = []
    for item in dados["videos"]:
        try:
            if not item["uso_comercial"]:
                raise ValueError("uso comercial pendente")
            if item.get("limpo") is not True or item.get("qualidade_aprovada") is not True:
                raise ValueError("falta conferir texto, marcas, nitidez, movimento e aderência à fala")
            f = video_hd.localizar(texto(item, "arquivo"), pasta.resolve().parent.parent, pasta)
            if f not in cache:
                cache[f] = video_hd.analisar(f)
            info = cache[f]
            video_hd.exigir_hd(info, f.name)
            inicio, fim = video_hd.numero(item.get("inicio_s")), video_hd.numero(item.get("fim_s"))
            if not inicio < fim <= info["duracao_s"]:
                raise ValueError("trecho fora do vídeo")
            if info["sha256"] in hashes:
                raise ValueError("arquivo duplicado")
            familia = texto(item, "familia_visual") if "familia_visual" in item else None
            hashes.add(info["sha256"])
            if familia:
                familias.add(" ".join(familia.casefold().split()))
            else:
                sem_familia += 1
        except (OSError, ValueError) as erro:
            problemas.append({"url": item["url"], "motivo": str(erro)})
    faltam = max(0, META - len(hashes))
    rodadas = dados.get("rodadas", [])
    if not isinstance(rodadas, list):
        raise ValueError("Histórico de rodadas inválido.")
    return {**resumo, "aprovados": len(hashes), "faltam": faltam,
            "familias_visuais": len(familias), "sem_familia": sem_familia,
            "pendencias": problemas, "rodadas": len(rodadas),
            "acao": "continuar_busca" if faltam else "concluir",
            "proxima_busca": ESTRATEGIAS[len(rodadas) % len(ESTRATEGIAS)] if faltam else None}


def rodada(pasta):
    """Acumula uma rodada do agente 12 e devolve a próxima ação ao mesmo agente."""
    arquivo = caminho(pasta, LISTA)
    entrada = caminho(pasta, RODADA)
    with armazenamento.edicao(arquivo.parent):
        banco = {"buscas": [], "videos": []}
        cache = {}
        anteriores = 0
        pendentes = set()
        if arquivo.exists():
            banco = json.loads(arquivo.read_text("utf-8-sig"))
            atual = avaliar(pasta, banco, cache)
            if not atual["faltam"]:
                return atual
            anteriores = atual["aprovados"]
            pendentes = {id_video(x) for x in atual["pendencias"]}
        lote = json.loads(entrada.read_text("utf-8-sig"))
        if not isinstance(lote, dict) or not isinstance(lote.get("videos"), list):
            raise ValueError("Informe buscas e videos da rodada.")
        resumir({"buscas": lote.get("buscas"), "videos": []})
        historico = banco.setdefault("rodadas", [])
        # Repetir a entrega da mesma rodada não duplica o histórico.
        chave = hashlib.sha256(json.dumps(lote, sort_keys=True, allow_nan=False).encode()).hexdigest()
        if any(r["chave"] == chave for r in historico):
            return atual
        por_id = {id_video(v): v for v in banco["videos"]}
        repetidos = 0
        for video in lote["videos"]:
            ident = id_video(video)
            if ident in por_id:
                repetidos += 1
                if ident not in pendentes:
                    continue
                # Só substitua uma referência pendente por um original agora utilizável.
                teste = avaliar(pasta, {"buscas": lote["buscas"], "videos": [video]}, cache)
                if not teste["aprovados"]:
                    continue
                pendentes.remove(ident)
            por_id[ident] = video
        banco["videos"] = list(por_id.values())
        banco["buscas"].extend(lote["buscas"])
        registro = {"chave": chave, "repetidos": repetidos, "buscas": len(lote["buscas"])}
        historico.append(registro)
        banco.pop("lacuna", None)
        resultado = avaliar(pasta, banco, cache)
        registro.update(aprovados=resultado["aprovados"], novos=resultado["aprovados"] - anteriores)
        armazenamento.gravar(arquivo, json.dumps(banco, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
        return {**resultado, "novos": registro["novos"], "repetidos": repetidos}


def exigir_banco(pasta):
    resumo = ler(pasta)
    if resumo["faltam"]:
        motivos = "; ".join(dict.fromkeys(x["motivo"] for x in resumo["pendencias"][:3]))
        raise ValueError(f"Banco incompleto: {resumo['aprovados']}/{META} vídeos aprovados em 1080p. "
                         f"Continue a busca no TikTok. Faltam {resumo['faltam']}. {motivos or resumo['lacuna']}")
    return resumo
