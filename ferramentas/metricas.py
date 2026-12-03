#!/usr/bin/env python3
"""Métricas diárias por anúncio e por peça (X1 pelo WhatsApp e Direct com TSL ou VSL), com histórico de revisões.

Os dados reais ficam no armazenamento PRIVADO (ferramentas/dados.py: ../agencia-de-ofertas-dados), nunca no repo público.
Método, definições e fórmulas: referencias/metricas.md. Quem opera: gestor-de-trafego (skill /trafego).

Cada linha guarda contagens e valores (nunca médias): uma linha por dia × anúncio × fonte. Reimportar o mesmo dado não
duplica nada; se o valor mudou (compra atrasada, OXXO confirmado, reembolso), entra uma REVISÃO com o antes e o depois,
e a versão antiga continua lá. Assim dá pra responder "qual é o resultado hoje?" e "o que sabíamos no dia em que decidimos?".

Montar e atualizar
  metricas.py acompanhar <oferta> --conta act_123 --campanha 1202... [--padrao-nome "MOLDES PET"] --mercado BR --moeda BRL
              --fuso America/Sao_Paulo --canal direct|x1 --destino tsl|vsl|x1 [--destino-campanha 1202...=vsl]
              [--objetivo cpa|custo_comprador|margem|roas] [--cpa-alvo 7] [--custo-variavel 0.99]
              [--janela 7d_click_1d_view] [--dias-reconsulta 7] [--prazo-confirmacao-dias 3] [--desde 2026-10-01]
  metricas.py sincronizar [--oferta X] [--desde D] [--ate D]   # Meta API (dias pendentes + reconsulta) e arquivos de entrada/
  metricas.py importar-meta <arquivo.json|.csv> [--conta act_..] [--moeda BRL] [--fuso ..] [--janela ..] [--coletado-em ISO]
  metricas.py importar <leona|utmify|checkout|player> <arquivo.json|.csv> [--oferta X] [--fonte xpag] [--coletado-em ISO]
  metricas.py status [--oferta X]                    # última sincronização boa, período coberto, dias pendentes e a reconsultar

O que a pessoa viu (agente de criativos; uma leitura por versão do arquivo, reaproveitada em todos os anúncios)
  metricas.py peca registrar --arquivo <caminho> [--oferta X] [--versao v2] [--meta-video-id 123] [--image-hash abc]
  metricas.py peca ler <P-...> --primeiro-frame "..." --primeira-frase "..." --gancho <tipo> [--produto-s 2] [--demonstracao-s 4]
              [--cta "..."] [--cta-s 20] [--marco "0:05=mostra o molde"] [--corrigir]
  metricas.py anuncio <id ou nome> [--peca P-...] [--destino tsl] [--oferta X] [--dinamico] [--tipo-midia video|imagem|carrossel]

Perguntas
  metricas.py contas --oferta X                                  # em qual conta, campanha e período a oferta rodou
  metricas.py ranking --oferta X [--criterio auto|cpa|custo_comprador|ctr|gancho|compras|margem|roas] [--top 4]
              [--por anuncio|peca] [--de D --ate D] [--conta act_..] [--pais MX] [--canal x1|direct] [--destino tsl]
  metricas.py comparar <anúncio ou peça> <...> [--de D --ate D]   # gasto, CTR de link, CPC, compras, CPA, receita, período e arquivos
  metricas.py gancho --oferta X [--por anuncio|peca]              # 3 s ÷ impressões, ThruPlay, 25..100% × compradores
  metricas.py diario <anúncio ou peça> [--de D --ate D]           # dia a dia, sinais de mudança e o que aconteceu perto
  metricas.py historia <anúncio>                                  # tudo desde o primeiro dia (contexto, peça, versões, dias, decisões)
  metricas.py x1-conversas --oferta X                             # conversa barata e pouca compra confirmada
  metricas.py funil --oferta X [--anuncio A]                      # anúncio → página carregada → VSL → checkout → compra (verificável?)
  metricas.py reuso <peça ou anúncio>                             # a mesma peça em outras ofertas, contas e destinos
  metricas.py abandono <anúncio> [--oferta X]                     # por que paramos e o que sabemos hoje que não sabíamos
  metricas.py para-leitura --oferta X --de D --ate D [--destino tsl]   # monta 13-resultados/<período>.json pro trafego.py
Opções comuns: --dados <pasta> usa outra pasta de dados (exemplos e testes).
"""
import argparse
import csv
import hashlib
import io
import json
import os
import re
import statistics
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(AQUI))
import dados  # noqa: E402

API = "https://graph.facebook.com/v21.0"
SIMBOLO = {"BRL": "R$", "MXN": "MX$", "USD": "US$", "EUR": "€", "COP": "COL$", "ARS": "AR$", "CLP": "CLP$", "PEN": "S/"}
VIDEO = ["reproducoes", "video_3s", "thruplay", "p25", "p50", "p75", "p95", "p100", "tempo_medio_s"]
SOMAVEIS = ["gasto", "impressoes", "cliques_link", "cliques_todos", "reproducoes", "video_3s", "thruplay",
            "p25", "p50", "p75", "p95", "p100", "conversas", "lp_views", "checkouts", "compras", "receita"]
TIPOS = {
    "meta_dia": ("data", "conta_id", "anuncio_id", "asset"),
    "meta_periodo": ("de", "ate", "nivel", "id"),
    "leona_dia": ("data", "anuncio_id"),
    "utmify_dia": ("data", "anuncio_id"),
    "player_dia": ("data", "video", "anuncio_id"),
    "venda": ("fonte", "pedido", "item"),
    "anuncio": ("anuncio_id",),
    "peca": ("id",),
}
_CACHE = {}


# ---------------------------------------------------------------- utilidades
def agora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def hoje():
    return date.today().isoformat()


def iso_utc(s):
    if not s:
        return agora()
    dt = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds")


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", s).strip()


def num(v):
    """'1.234,5' / '1,234.5' / '12' / '' / None -> número ou None (vazio de coluna existente é tratado por quem chama)."""
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return v
    s = str(v).strip().replace(" ", "").replace(" ", "")
    s = re.sub(r"[^\d,.\-]", "", s)
    if s in ("", "-", "--"):
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".") if len(s.split(",")[-1]) != 3 else s.replace(",", "")
    try:
        f = float(s)
    except ValueError:
        return None
    return int(f) if f.is_integer() and "." not in s else f


def div(a, b):
    if a is None or b in (None, 0):
        return None
    return a / b


def dinheiro(v, moeda=""):
    if v is None:
        return "—"
    n = f"{abs(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{'-' if v < 0 else ''}{SIMBOLO.get(moeda, moeda)} {n}".strip()


def pct(v, casas=1):
    return "—" if v is None else f"{v * 100:.{casas}f}%".replace(".", ",")


def inteiro(v):
    return "—" if v is None else f"{v:,.0f}".replace(",", ".")


def dias(de, ate):
    d, f = date.fromisoformat(de), date.fromisoformat(ate)
    while d <= f:
        yield d.isoformat()
        d += timedelta(days=1)


def mmss(s):
    return "—" if s is None else f"{int(s) // 60}:{int(s) % 60:02d}"


def hash_pessoa(v):
    if not v:
        return None
    return "h:" + hashlib.sha256(norm(v).replace(" ", "").encode()).hexdigest()[:12]


def tabela(cab, linhas):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    out += ["| " + " | ".join(str(c).replace("|", "/") for c in l) + " |" for l in linhas]
    return "\n".join(out)


# ---------------------------------------------------------------- armazenamento versionado
def pasta_m():
    return dados.raiz() / "metricas"


def chave(tipo, d):
    return "|".join(str(d.get(k) or "") for k in TIPOS[tipo])


def _arquivos(tipo):
    base = pasta_m()
    if tipo in ("anuncio", "peca"):
        return [base / f"{tipo}s.jsonl"]
    return sorted((base / tipo).glob("*.jsonl"))


def _arquivo_de(tipo, d):
    if tipo in ("anuncio", "peca"):
        return pasta_m() / f"{tipo}s.jsonl"
    return pasta_m() / tipo / f"{(d.get('data') or d.get('de') or 'sem-data')[:7]}.jsonl"


def versoes(tipo):
    base = str(dados.raiz())
    k = (base, tipo)
    if k not in _CACHE:
        regs = []
        for a in _arquivos(tipo):
            if a.exists():
                regs += [json.loads(l) for l in a.read_text(encoding="utf-8").splitlines() if l.strip()]
        regs.sort(key=lambda r: (r["coletado_em"], r.get("v", 1)))
        idx = {}
        for r in regs:
            idx[r["chave"]] = r
        _CACHE[k] = (regs, idx)
    return _CACHE[k]


def atuais(tipo, ate_coleta=None):
    """Última versão de cada linha. ate_coleta (ISO UTC): só o que já tinha sido coletado naquele momento."""
    regs, idx = versoes(tipo)
    if not ate_coleta:
        return [r["dados"] for r in idx.values()]
    m = {}
    for r in regs:
        if r["coletado_em"] <= ate_coleta:
            m[r["chave"]] = r
    return [r["dados"] for r in m.values()]


def _achatar(d, pre=""):
    out = {}
    for k, v in (d or {}).items():
        if isinstance(v, dict) and k in ("m", "ctx", "leitura", "alcance"):
            out.update(_achatar(v, f"{pre}{k}."))
        else:
            out[pre + k] = v
    return out


def gravar(tipo, d, coletado_em, origem):
    """'nova' | 'revisada' | 'igual'. Nunca reescreve: revisão é uma linha nova com o que mudou."""
    regs, idx = versoes(tipo)
    k = chave(tipo, d)
    ant = idx.get(k)
    if ant and json.dumps(ant["dados"], sort_keys=True) == json.dumps(d, sort_keys=True):
        return "igual"
    reg = {"tipo": tipo, "chave": k, "v": (ant["v"] + 1) if ant else 1, "coletado_em": coletado_em, "origem": origem,
           "dados": d}
    if ant:
        a, n = _achatar(ant["dados"]), _achatar(d)
        reg["mudou"] = {c: [a.get(c), n.get(c)] for c in sorted(set(a) | set(n)) if a.get(c) != n.get(c)}
        reg["revisao"] = "metricas" if any(c.startswith("m.") or c in ("status", "valor", "taxa", "reembolso")
                                           for c in reg["mudou"]) else "contexto"
    arq = _arquivo_de(tipo, d)
    arq.parent.mkdir(parents=True, exist_ok=True)
    with arq.open("a", encoding="utf-8") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")
    regs.append(reg)
    idx[k] = reg
    return "revisada" if ant else "nova"


def revisoes(tipo, filtro=None):
    regs, _ = versoes(tipo)
    return [r for r in regs if r.get("v", 1) > 1 and (filtro is None or filtro(r["dados"]))]


def log_sync(fonte, escopo, de, ate, ok, cont=None, erro=None, coletado_em=None, arquivo=None):
    arq = pasta_m() / "sincronizacoes.jsonl"
    arq.parent.mkdir(parents=True, exist_ok=True)
    reg = {"quando": agora(), "coletado_em": coletado_em or agora(), "fonte": fonte, "escopo": escopo, "de": de, "ate": ate,
           "ok": ok, "contagem": cont or {}, "erro": erro, "arquivo": arquivo}
    with arq.open("a", encoding="utf-8") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")


def syncs():
    arq = pasta_m() / "sincronizacoes.jsonl"
    return [json.loads(l) for l in arq.read_text(encoding="utf-8").splitlines() if l.strip()] if arq.exists() else []


# ---------------------------------------------------------------- ofertas acompanhadas e contexto
def arq_acomp():
    return dados.raiz() / "acompanhadas.json"


def acompanhadas():
    a = arq_acomp()
    return json.loads(a.read_text(encoding="utf-8")).get("ofertas", {}) if a.exists() else {}


def salvar_acomp(ofs):
    a = arq_acomp()
    a.parent.mkdir(parents=True, exist_ok=True)
    a.write_text(json.dumps({"ofertas": ofs}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def cfg(oid):
    return acompanhadas().get(oid, {})


def _campanhas_das_pastas():
    """campanhas vinculadas com 'oferta.py campanha' nas pastas das ofertas (só ids)."""
    out = {}
    base = RAIZ / "ofertas"
    for p in base.iterdir() if base.exists() else []:
        j = p / "oferta.json"
        if j.exists():
            try:
                o = json.loads(j.read_text(encoding="utf-8"))
            except Exception:
                continue
            for r in o.get("recursos", []):
                if r.get("plataforma") == "meta" and r.get("tipo") == "campanha" and r.get("id"):
                    out[str(r["id"])] = p.name
    return out


def oferta_de(linha):
    ad = anuncio_reg(linha.get("anuncio_id"))
    if ad and ad.get("oferta"):
        return ad["oferta"]
    for oid, c in acompanhadas().items():
        if str(linha.get("campanha_id")) in [str(x) for x in c.get("campanhas", [])]:
            return oid
    for oid, c in acompanhadas().items():
        pad = c.get("padrao_nome")
        if pad and (not c.get("conta_id") or c["conta_id"] == linha.get("conta_id")) and \
                norm(pad) in norm(f"{linha.get('campanha_nome')} {linha.get('conjunto_nome')} {linha.get('anuncio_nome')}"):
            return oid
    return _campanhas_das_pastas().get(str(linha.get("campanha_id")))


def destino_de(oid, linha):
    ad = anuncio_reg(linha.get("anuncio_id"))
    if ad and ad.get("destino"):
        return ad["destino"]
    c = cfg(oid)
    return (c.get("destinos_campanha") or {}).get(str(linha.get("campanha_id"))) or c.get("destino") or (
        "x1" if c.get("canal") == "x1" else None)


def canal_de(destino, oid=None):
    if destino == "x1":
        return "x1"
    if destino in ("tsl", "vsl"):
        return "direct"
    return cfg(oid).get("canal") if oid else None


def versoes_em(oid, data, destino):
    """versões de flow/página/VSL/checkout registradas no histórico de aprendizado da oferta naquela data."""
    try:
        import aprendizado
        if not (aprendizado.arq_hist(oid)).exists():
            return []
        tipos = {"x1": ("flow",), "tsl": ("pagina", "checkout"), "vsl": ("vsl", "pagina", "checkout")}.get(destino,
                                                                                                         ("flow", "pagina", "vsl", "checkout"))
        return [aprendizado.rotulo_comp(c) for c in aprendizado.componentes_no_ar(oid, data) if c.get("componente") in tipos]
    except Exception:
        return []


def contexto(linha):
    oid = oferta_de(linha)
    c = cfg(oid) if oid else {}
    destino = destino_de(oid, linha) if oid else None
    ad = anuncio_reg(linha.get("anuncio_id")) or {}
    return {"oferta": oid, "mercado": c.get("mercado"), "canal": canal_de(destino, oid), "destino": destino,
            "versoes": versoes_em(oid, linha.get("data") or linha.get("de"), destino) if oid else [],
            "pecas": pecas_do_anuncio(ad), "nivel_detalhe": ad.get("nivel_detalhe") or "anuncio"}


def ctx(linha):
    c = dict(linha.get("ctx") or {})
    if not c.get("oferta"):
        c.update({k: v for k, v in contexto(linha).items() if v})
    if not c.get("pecas"):
        c["pecas"] = pecas_do_anuncio(anuncio_reg(linha.get("anuncio_id")) or {})
    return c


# ---------------------------------------------------------------- anúncios e peças
def anuncio_reg(aid):
    if not aid:
        return None
    _, idx = versoes("anuncio")
    r = idx.get(str(aid))
    return r["dados"] if r else None


def peca_reg(pid):
    _, idx = versoes("peca")
    r = idx.get(pid)
    return r["dados"] if r else None


def pecas_do_anuncio(ad):
    if ad.get("pecas"):
        return list(ad["pecas"])
    out = []
    vids, imgs = set(map(str, ad.get("video_ids") or [])), set(ad.get("image_hashes") or [])
    if vids or imgs:
        for p in atuais("peca"):
            if vids & set(map(str, p.get("meta_video_ids") or [])) or imgs & set(p.get("image_hashes") or []):
                out.append(p["id"])
    return sorted(set(out))


def sha_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def tipo_por_extensao(nome):
    ext = Path(nome).suffix.lower()
    return "video" if ext in (".mp4", ".mov", ".webm", ".m4v", ".avi") else "imagem" if ext in (
        ".jpg", ".jpeg", ".png", ".webp", ".gif") else "outro"


def cmd_peca(a):
    if a.acao == "registrar":
        cam = Path(a.arquivo)
        try:
            cam = cam.resolve().relative_to(RAIZ)
        except ValueError:
            pass
        cam_abs = cam if cam.is_absolute() else RAIZ / cam
        sha = sha_arquivo(cam_abs) if cam_abs.exists() else (a.sha or hashlib.sha256(str(cam).encode()).hexdigest())
        pid = "P-" + sha[:10]
        ant = peca_reg(pid) or {}
        d = dict(ant)
        d.update({"id": pid, "sha256": sha, "arquivo": ant.get("arquivo") or str(cam), "tipo": ant.get("tipo") or tipo_por_extensao(cam.name),
                  "versao": a.versao or ant.get("versao"), "oferta_origem": ant.get("oferta_origem") or a.oferta,
                  "meta_video_ids": sorted(set((ant.get("meta_video_ids") or []) + (a.meta_video_id or []))),
                  "image_hashes": sorted(set((ant.get("image_hashes") or []) + (a.image_hash or []))),
                  "outros_caminhos": sorted(set((ant.get("outros_caminhos") or []) + ([str(cam)] if ant and str(cam) != ant.get("arquivo") else []))),
                  "existe_arquivo": cam_abs.exists() or ant.get("existe_arquivo", False)})
        r = gravar("peca", d, agora(), "manual")
        ja = " (mesmo arquivo já registrado: a leitura existente vale)" if ant else ""
        print(f"{pid}: {d['arquivo']} · {d['tipo']} · {r}{ja}" + ("" if cam_abs.exists() else " · ATENÇÃO: arquivo não encontrado, id pelo caminho"))
        if ant.get("leitura"):
            print("  leitura já feita: " + resumo_leitura(ant["leitura"]))
        return 0
    if a.acao == "ler":
        p = peca_reg(a.id)
        if not p:
            raise SystemExit(f"peça {a.id} não registrada (metricas.py peca registrar --arquivo ...)")
        if p.get("leitura") and not a.corrigir:
            print(f"{a.id} já tem leitura (uma por versão do arquivo): {resumo_leitura(p['leitura'])}\n"
                  "Pra corrigir, repita com --corrigir (a leitura anterior fica guardada como revisão).")
            return 0
        lei = {"primeiro_frame": a.primeiro_frame, "primeira_frase": a.primeira_frase, "gancho": a.gancho,
               "produto_s": a.produto_s, "demonstracao_s": a.demonstracao_s, "cta": a.cta, "cta_s": a.cta_s,
               "marcos": dict(m.split("=", 1) for m in (a.marco or []) if "=" in m), "lida_em": hoje(), "por": a.por}
        d = dict(p, leitura={k: v for k, v in lei.items() if v not in (None, {}, "")})
        gravar("peca", d, agora(), "criativos")
        print(f"{a.id}: leitura {'corrigida (a anterior fica como revisão)' if p.get('leitura') else 'registrada'} · "
              f"{resumo_leitura(d['leitura'])}")
        return 0
    p = peca_reg(a.id) if a.id else None
    for x in ([p] if p else atuais("peca")):
        print(f"{x['id']} · {x.get('tipo')} · {x.get('arquivo')} · {resumo_leitura(x.get('leitura'))}")
    return 0


def resumo_leitura(l):
    if not l:
        return "sem leitura do criativo ainda"
    partes = [f"1º frame: {l['primeiro_frame']}" if l.get("primeiro_frame") else None,
              f"1ª frase: \"{l['primeira_frase']}\"" if l.get("primeira_frase") else None,
              f"gancho: {l['gancho']}" if l.get("gancho") else None,
              f"produto em {mmss(l['produto_s'])}" if l.get("produto_s") is not None else None,
              f"demonstração em {mmss(l['demonstracao_s'])}" if l.get("demonstracao_s") is not None else None,
              f"CTA \"{l['cta']}\"" + (f" em {mmss(l['cta_s'])}" if l.get("cta_s") is not None else "") if l.get("cta") else None]
    return " · ".join(x for x in partes if x)


def cmd_anuncio(a):
    aid = achar_anuncio(a.id)
    ant = anuncio_reg(aid) or {"anuncio_id": aid}
    d = dict(ant)
    if a.peca:
        d["pecas"] = sorted(set(a.peca))
    for k in ("destino", "oferta", "tipo_midia"):
        if getattr(a, k):
            d[k] = getattr(a, k)
    if a.dinamico:
        d["dinamico"] = True
    if d.get("dinamico") or len(d.get("pecas") or []) > 1:
        d.setdefault("nivel_detalhe", "anuncio")
    r = gravar("anuncio", d, agora(), "manual")
    print(f"anúncio {aid}: {r} · peças {', '.join(pecas_do_anuncio(d)) or 'nenhuma'} · destino {d.get('destino') or '—'}"
          + (" · vários assets: resultado fica no nível do anúncio, não vai pra cada peça" if len(pecas_do_anuncio(d)) > 1 else ""))
    return 0


# ---------------------------------------------------------------- importação: Meta
ACOES = {  # prioridade: o primeiro tipo presente vale (não soma variações do mesmo evento)
    "conversas": ["onsite_conversion.messaging_conversation_started_7d"],
    "lp_views": ["landing_page_view", "omni_landing_page_view"],
    "checkouts": ["offsite_conversion.fb_pixel_initiate_checkout", "initiate_checkout", "omni_initiated_checkout"],
    "compras": ["offsite_conversion.fb_pixel_purchase", "purchase", "omni_purchase"],
    "video_3s": ["video_view"],
}


def _acao(lista, tipos):
    if lista is None:
        return 0  # campo pedido à API e ausente na resposta = a Meta não registrou nenhum
    por = {x.get("action_type"): x.get("value") for x in lista}
    for t in tipos:
        if t in por:
            return num(por[t])
    return 0


def _video(row, campo):
    v = row.get(campo)
    if v is None:
        return 0  # pedido e ausente = zero; em anúncio de imagem vira "inaplicável" (marcar_inaplicavel)
    return sum(num(x.get("value")) or 0 for x in v if x.get("action_type") in ("video_view", None))


def linha_da_api(row, conta=None, moeda=None, fuso=None, janela=None):
    m = {"gasto": num(row.get("spend")), "impressoes": num(row.get("impressions")), "alcance": num(row.get("reach")),
         "cliques_link": num(row.get("inline_link_clicks")), "cliques_todos": num(row.get("clicks")),
         "reproducoes": _video(row, "video_play_actions"), "thruplay": _video(row, "video_thruplay_watched_actions"),
         "p25": _video(row, "video_p25_watched_actions"), "p50": _video(row, "video_p50_watched_actions"),
         "p75": _video(row, "video_p75_watched_actions"), "p95": _video(row, "video_p95_watched_actions"),
         "p100": _video(row, "video_p100_watched_actions"), "tempo_medio_s": _video(row, "video_avg_time_watched_actions")}
    for campo, tipos in ACOES.items():
        m[campo] = _acao(row.get("actions"), tipos)
    m["receita"] = _acao(row.get("action_values"), ACOES["compras"])
    for c in ("gasto", "impressoes", "cliques_link", "cliques_todos"):
        if m[c] is None:
            m[c] = 0
    asset = None
    for b in ("video_asset", "image_asset", "body_asset", "title_asset"):
        if row.get(b):
            v = row[b]
            asset = f"{b.split('_')[0]}:{v.get('id') if isinstance(v, dict) else v}"
    return {"data": row.get("date_start"), "conta_id": conta or (f"act_{row['account_id']}" if row.get("account_id") and not str(row['account_id']).startswith("act_") else row.get("account_id")),
            "conta_nome": row.get("account_name"), "campanha_id": row.get("campaign_id"), "campanha_nome": row.get("campaign_name"),
            "conjunto_id": row.get("adset_id"), "conjunto_nome": row.get("adset_name"), "anuncio_id": row.get("ad_id"),
            "anuncio_nome": row.get("ad_name"), "asset": asset, "nivel": "asset" if asset else "anuncio",
            "moeda": moeda or row.get("account_currency"), "fuso": fuso, "janela": janela, "fonte": "meta", "m": m}


CSV_META = {  # cabeçalho normalizado (pt-BR, en, es) -> campo. Colunas derivadas (CTR, CPC, CPM, frequência) são ignoradas.
    "data": ["inicio dos relatorios", "reporting starts", "inicio del informe", "dia", "day"],
    "conta_nome": ["nome da conta", "account name", "nombre de la cuenta"],
    "conta_id": ["identificacao da conta", "account id", "identificador de la cuenta"],
    "campanha_nome": ["nome da campanha", "campaign name", "nombre de la campana"],
    "campanha_id": ["identificacao da campanha", "campaign id", "identificador de la campana"],
    "conjunto_nome": ["nome do conjunto de anuncios", "ad set name", "nombre del conjunto de anuncios"],
    "conjunto_id": ["identificacao do conjunto de anuncios", "ad set id", "identificador del conjunto de anuncios"],
    "anuncio_nome": ["nome do anuncio", "ad name", "nombre del anuncio"],
    "anuncio_id": ["identificacao do anuncio", "ad id", "identificador del anuncio"],
    "m.gasto": ["valor usado", "amount spent", "importe gastado"],
    "m.impressoes": ["impressoes", "impressions", "impresiones"],
    "m.alcance": ["alcance", "reach"],
    "m.cliques_link": ["cliques no link", "link clicks", "clics en el enlace"],
    "m.cliques_todos": ["cliques (todos)", "clicks (all)", "clics (todos)"],
    "m.reproducoes": ["reproducoes do video", "video plays", "reproducciones de video"],
    "m.video_3s": ["reproducoes de 3 segundos do video", "3-second video plays", "reproducciones de video de 3 segundos"],
    "m.thruplay": ["thruplays", "thruplay"],
    "m.p25": ["reproducoes do video ate 25%", "video plays at 25%", "reproducciones de video hasta el 25%"],
    "m.p50": ["reproducoes do video ate 50%", "video plays at 50%", "reproducciones de video hasta el 50%"],
    "m.p75": ["reproducoes do video ate 75%", "video plays at 75%", "reproducciones de video hasta el 75%"],
    "m.p95": ["reproducoes do video ate 95%", "video plays at 95%", "reproducciones de video hasta el 95%"],
    "m.p100": ["reproducoes do video ate 100%", "video plays at 100%", "reproducciones de video hasta el 100%"],
    "m.tempo_medio_s": ["tempo medio de reproducao do video", "video average play time", "tiempo promedio de reproduccion del video"],
    "m.conversas": ["conversas por mensagem iniciadas", "messaging conversations started", "conversaciones con mensajes iniciadas"],
    "m.lp_views": ["visualizacoes da pagina de destino", "landing page views", "visitas a la pagina de destino"],
    "m.checkouts": ["finalizacoes de compra iniciadas", "checkouts initiated", "pagos iniciados"],
    "m.compras": ["compras", "purchases"],
    "m.receita": ["valor de conversao de compras", "purchases conversion value", "valor de conversion de compras"],
}


def _mapa_csv(cabecalho):
    mapa, moeda = {}, None
    for i, h in enumerate(cabecalho):
        n = norm(h)
        base = re.sub(r"\s*\(([a-z]{3})\)$", "", n)
        mm = re.search(r"\(([a-z]{3})\)$", n)
        for campo, nomes in CSV_META.items():
            if base in nomes and campo not in mapa.values():
                mapa[i] = campo
                if campo == "m.gasto" and mm:
                    moeda = mm.group(1).upper()
                break
    return mapa, moeda


def linhas_do_csv(texto, conta=None, moeda=None, fuso=None, janela=None):
    leitor = list(csv.reader(io.StringIO(texto.lstrip("﻿"))))
    if not leitor:
        return []
    mapa, moeda_csv = _mapa_csv(leitor[0])
    if "data" not in mapa.values() or "anuncio_id" not in mapa.values():
        raise SystemExit("o CSV precisa das colunas de dia (Início dos relatórios, com detalhamento por Dia) e da "
                         "identificação do anúncio. Exporte no Gerenciador: nível Anúncio, detalhamento Tempo > Dia.")
    out = []
    for cel in leitor[1:]:
        if not any(c.strip() for c in cel):
            continue
        d = {"m": {c[2:]: None for c in CSV_META if c.startswith("m.")}}
        for i, campo in mapa.items():
            v = cel[i] if i < len(cel) else ""
            if campo.startswith("m."):
                # coluna existe e veio vazia = a Meta não registrou nenhum (0); coluna ausente = indisponível (None)
                d["m"][campo[2:]] = 0 if v.strip() in ("", "-", "—") else num(v)
            else:
                d[campo] = v.strip() or None
        if d.get("data") and re.match(r"\d{2}/\d{2}/\d{4}", d["data"]):
            dd, mm_, aa = d["data"][:10].split("/")
            d["data"] = f"{aa}-{mm_}-{dd}"
        d.update({"conta_id": conta or d.get("conta_id"), "asset": None, "nivel": "anuncio",
                  "moeda": moeda or moeda_csv, "fuso": fuso, "janela": janela, "fonte": "meta"})
        if d.get("conta_id") and not str(d["conta_id"]).startswith("act_"):
            d["conta_id"] = "act_" + str(d["conta_id"])
        out.append(d)
    return out


def marcar_inaplicavel(linha):
    ad = anuncio_reg(linha.get("anuncio_id")) or {}
    if ad.get("tipo_midia") == "imagem":
        linha["inaplicavel"] = VIDEO
        for c in VIDEO:
            linha["m"][c] = None
    return linha


def registrar_criativos(lista, coletado_em, origem="meta"):
    """lista de anúncios da API: {"id", "creative": {"id","object_type","video_id","image_hash","asset_feed_spec"}}"""
    cont = {"nova": 0, "revisada": 0, "igual": 0}
    for ad in lista:
        cr = ad.get("creative") or {}
        afs = cr.get("asset_feed_spec") or {}
        vids = [str(v.get("video_id")) for v in afs.get("videos", []) if v.get("video_id")]
        imgs = [i.get("hash") for i in afs.get("images", []) if i.get("hash")]
        if cr.get("video_id"):
            vids.append(str(cr["video_id"]))
        if cr.get("image_hash"):
            imgs.append(cr["image_hash"])
        ant = anuncio_reg(ad["id"]) or {}
        d = dict(ant)
        d.update({"anuncio_id": str(ad["id"]), "criativo_id": cr.get("id"), "video_ids": sorted(set(vids)),
                  "image_hashes": sorted(set(imgs)), "dinamico": bool(afs) or ant.get("dinamico", False),
                  "tipo_midia": ant.get("tipo_midia") or ("video" if vids and not imgs else "imagem" if imgs and not vids else
                                                          "carrossel" if (cr.get("object_type") or "").upper() == "CAROUSEL" else "misto"),
                  "link": ad.get("link") or ant.get("link")})
        if d["dinamico"] or len(vids) + len(imgs) > 1:
            d["nivel_detalhe"] = ant.get("nivel_detalhe") or "anuncio"
        cont[gravar("anuncio", d, coletado_em, origem)] += 1
    return cont


def importar_linhas_meta(linhas, coletado_em, origem):
    cont = {"nova": 0, "revisada": 0, "igual": 0, "sem_oferta": 0}
    for l in linhas:
        if not l.get("data") or not l.get("anuncio_id"):
            continue
        marcar_inaplicavel(l)
        l["ctx"] = contexto(l)
        c = cfg(l["ctx"].get("oferta")) if l["ctx"].get("oferta") else {}
        for campo in ("janela", "fuso", "moeda"):  # o que a exportação não traz vem do acompanhamento da oferta
            l[campo] = l.get(campo) or c.get(campo)
        if not l["ctx"].get("oferta"):
            cont["sem_oferta"] += 1
        cont[gravar("meta_dia", l, coletado_em, origem)] += 1
    return cont


def ler_arquivo_meta(caminho, a):
    texto = Path(caminho).read_text(encoding="utf-8-sig")
    if Path(caminho).suffix.lower() == ".csv":
        return {"linhas": linhas_do_csv(texto, a.conta, a.moeda, a.fuso, a.janela), "criativos": [], "periodos": []}
    j = json.loads(texto)
    conta = j.get("conta", {}) if isinstance(j, dict) else {}
    moeda = a.moeda or conta.get("currency")
    fuso = a.fuso or conta.get("timezone_name")
    contaid = a.conta or conta.get("id")
    brutas = j if isinstance(j, list) else j.get("insights", j.get("data", []))
    if isinstance(brutas, dict):
        brutas = brutas.get("data", [])
    return {"linhas": [linha_da_api(r, contaid, moeda, fuso, a.janela or j.get("janela") if isinstance(j, dict) else a.janela)
                       for r in brutas],
            "criativos": (j.get("anuncios") or j.get("criativos") or []) if isinstance(j, dict) else [],
            "periodos": (j.get("periodos") or []) if isinstance(j, dict) else [],
            "coletado_em": j.get("coletado_em") if isinstance(j, dict) else None, "conta": contaid}


def gravar_periodos(periodos, coletado_em, origem):
    for p in periodos:
        d = {"de": p["de"], "ate": p["ate"], "nivel": p.get("nivel", "anuncio"), "id": str(p["id"]),
             "alcance": num(p.get("reach", p.get("alcance"))), "impressoes": num(p.get("impressions", p.get("impressoes"))),
             "fonte": "meta"}
        gravar("meta_periodo", d, coletado_em, origem)


def cmd_importar_meta(a):
    lido = ler_arquivo_meta(a.arquivo, a)
    col = iso_utc(a.coletado_em or lido.get("coletado_em"))
    cc = registrar_criativos(lido["criativos"], col, f"arquivo:{Path(a.arquivo).name}")
    c = importar_linhas_meta(lido["linhas"], col, f"arquivo:{Path(a.arquivo).name}")
    gravar_periodos(lido["periodos"], col, f"arquivo:{Path(a.arquivo).name}")
    datas = sorted(l["data"] for l in lido["linhas"] if l.get("data"))
    for oid in sorted({ctx(l).get("oferta") or "-" for l in lido["linhas"]}):
        log_sync("meta", oid, datas[0] if datas else None, datas[-1] if datas else None, True, c, coletado_em=col,
                 arquivo=Path(a.arquivo).name)
    print(f"Meta: {len(lido['linhas'])} linhas lidas ({datas[0] if datas else '—'} a {datas[-1] if datas else '—'}) · "
          f"{c['nova']} novas, {c['revisada']} revisadas, {c['igual']} iguais (nada duplicado)"
          + (f" · {sum(cc.values())} anúncios com criativo" if lido["criativos"] else "")
          + (f" · ATENÇÃO: {c['sem_oferta']} linhas sem oferta: rode 'metricas.py acompanhar'" if c["sem_oferta"] else ""))
    return 0


# ---------------------------------------------------------------- importação: Leona, Utmify, checkout, player
def _ler_tabela(caminho):
    texto = Path(caminho).read_text(encoding="utf-8-sig")
    if Path(caminho).suffix.lower() == ".json":
        j = json.loads(texto)
        return j if isinstance(j, list) else j.get("linhas", j.get("data", [])), (j.get("coletado_em") if isinstance(j, dict) else None)
    return list(csv.DictReader(io.StringIO(texto))), None


def data_local(valor, fuso):
    """timestamp da venda -> dia no fuso da oferta (o mesmo da conta de anúncio)."""
    if not valor:
        return None
    if len(valor) == 10:
        return valor
    dt = datetime.fromisoformat(valor.replace("Z", "+00:00"))
    if dt.tzinfo and fuso:
        try:
            from zoneinfo import ZoneInfo
            dt = dt.astimezone(ZoneInfo(fuso))
        except Exception:
            pass
    return dt.date().isoformat()


def cmd_importar(a):
    linhas, col_arq = _ler_tabela(a.arquivo)
    col = iso_utc(a.coletado_em or col_arq)
    cont = {"nova": 0, "revisada": 0, "igual": 0}
    datas = []
    for r in linhas:
        r = {k.strip(): (v.strip() if isinstance(v, str) else v) for k, v in r.items() if k}
        aid = str(r.get("anuncio_id") or r.get("utm_content") or r.get("ad_id") or "") or None
        ad = {"anuncio_id": aid}
        oid = a.oferta or r.get("oferta") or (oferta_de(_ultima_meta(aid) or ad) if aid else None)
        if a.fonte_tipo == "venda" or a.tipo == "checkout":
            fuso = cfg(oid).get("fuso")
            st = norm(r.get("status") or "aprovada")
            st = {"approved": "aprovada", "paid": "aprovada", "pago": "aprovada", "aprovado": "aprovada", "pending": "pendente",
                  "pendente": "pendente", "refunded": "reembolsada", "reembolsado": "reembolsada", "chargeback": "chargeback",
                  "cancelado": "cancelada", "canceled": "cancelada", "exibido": "exibida", "shown": "exibida",
                  "visto": "exibida", "viewed": "exibida"}.get(st, st)
            d = {"fonte": a.fonte or r.get("fonte") or "checkout", "pedido": str(r.get("pedido") or r.get("id")),
                 "item": r.get("item") or "principal", "oferta": oid, "data": data_local(r.get("data") or r.get("quando"), fuso),
                 "criado": r.get("criado") or None, "status": st, "metodo": r.get("metodo"), "plano": r.get("plano"),
                 "moeda": r.get("moeda") or cfg(oid).get("moeda"), "valor": num(r.get("valor")),
                 "taxa": num(r.get("taxa")), "reembolso": num(r.get("reembolso")) or (num(r.get("valor")) if st in ("reembolsada", "chargeback") else 0),
                 "anuncio_id": aid, "vinculo": (r.get("vinculo") or ("utm" if aid else "desconhecido")),
                 "comprador": hash_pessoa(r.get("comprador") or r.get("email") or r.get("telefone")) if not str(r.get("comprador") or "").startswith("h:") else r["comprador"]}
            tipo = "venda"
        elif a.tipo == "player":
            alc = r.get("alcance")
            alc = json.loads(alc) if isinstance(alc, str) and alc.startswith("{") else (alc or {})
            d = {"data": r.get("data"), "video": r.get("video"), "anuncio_id": aid, "oferta": oid, "pagina": r.get("pagina"),
                 "visitas": num(r.get("visitas")), "carregou": num(r.get("carregou")), "plays": num(r.get("plays")),
                 "alcance": {str(k): num(v) for k, v in alc.items()}, "compras_com_play": num(r.get("compras_com_play")),
                 "compras_sem_play": num(r.get("compras_sem_play")), "fonte": a.fonte or "player"}
            tipo = "player_dia"
        else:
            d = {"data": r.get("data"), "anuncio_id": aid, "oferta": oid, "fonte": a.tipo}
            for campo in ("conversas", "visitas", "vendas", "receita", "compradores_reportados"):
                if campo in r:
                    d[campo] = num(r.get(campo))
            tipo = f"{a.tipo}_dia"
        datas.append(d.get("data"))
        cont[gravar(tipo, d, col, f"arquivo:{Path(a.arquivo).name}")] += 1
    datas = sorted(x for x in datas if x)
    log_sync(a.tipo, a.oferta or "-", datas[0] if datas else None, datas[-1] if datas else None, True, cont, coletado_em=col,
             arquivo=Path(a.arquivo).name)
    print(f"{a.tipo}: {len(linhas)} linhas ({datas[0] if datas else '—'} a {datas[-1] if datas else '—'}) · "
          f"{cont['nova']} novas, {cont['revisada']} revisadas, {cont['igual']} iguais (nada duplicado)")
    return 0


def _ultima_meta(aid):
    for l in atuais("meta_dia"):
        if l.get("anuncio_id") == aid:
            return l
    return None


# ---------------------------------------------------------------- Meta API e sincronização
def token_meta():
    if os.environ.get("META_ACCESS_TOKEN"):
        return os.environ["META_ACCESS_TOKEN"]
    try:
        import config
        return config.pegar(config.carregar(), "meta_ads.token")
    except Exception:
        return None


def _get(caminho, params, buscar=None):
    if buscar:
        return buscar(caminho, params)
    tk = token_meta()
    p = dict(params)
    if tk:
        p["access_token"] = tk
    url = caminho if caminho.startswith("http") else f"{API}/{caminho}?{urllib.parse.urlencode(p)}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        corpo = e.read().decode(errors="replace")[:400]
        raise RuntimeError(f"Meta respondeu {e.code}: {corpo}")


CAMPOS_API = ("account_id,account_name,account_currency,campaign_id,campaign_name,adset_id,adset_name,ad_id,ad_name,spend,"
              "impressions,reach,clicks,inline_link_clicks,actions,action_values,video_play_actions,video_thruplay_watched_actions,"
              "video_p25_watched_actions,video_p50_watched_actions,video_p75_watched_actions,video_p95_watched_actions,"
              "video_p100_watched_actions,video_avg_time_watched_actions")


def baixar_meta(conta, de, ate, campanhas=None, janela=None, buscar=None):
    info = _get(conta, {"fields": "currency,timezone_name,name"}, buscar)
    params = {"level": "ad", "time_increment": 1, "fields": CAMPOS_API, "limit": 500,
              "time_range": json.dumps({"since": de, "until": ate})}
    if campanhas:
        params["filtering"] = json.dumps([{"field": "campaign.id", "operator": "IN", "value": [str(c) for c in campanhas]}])
    if janela:
        params["action_attribution_windows"] = json.dumps(_janelas(janela))
    linhas, r = [], _get(f"{conta}/insights", params, buscar)
    while True:
        linhas += r.get("data", [])
        prox = (r.get("paging") or {}).get("next")
        if not prox:
            break
        r = _get(prox, {}, buscar)
    ids = sorted({l["ad_id"] for l in linhas if l.get("ad_id")})
    anuncios = []
    for i in range(0, len(ids), 50):
        r = _get("", {"ids": ",".join(ids[i:i + 50]),
                      "fields": "creative{id,object_type,video_id,image_hash,asset_feed_spec}"}, buscar)
        anuncios += [{"id": k, **v} for k, v in r.items()]
    dinamicos = [a["id"] for a in anuncios if (a.get("creative") or {}).get("asset_feed_spec")]
    por_asset = []
    if dinamicos:
        for br in ("video_asset", "image_asset"):
            try:
                p = dict(params, breakdowns=br, filtering=json.dumps([{"field": "ad.id", "operator": "IN", "value": dinamicos}]))
                r = _get(f"{conta}/insights", p, buscar)
                por_asset += r.get("data", [])
            except RuntimeError:
                pass  # a Meta não entrega esse detalhamento pra esse anúncio: fica no nível do anúncio
    return {"conta": {"id": conta, "currency": info.get("currency"), "timezone_name": info.get("timezone_name"),
                      "name": info.get("name")}, "insights": linhas + por_asset, "anuncios": anuncios}


def _janelas(j):
    return [x for x in re.findall(r"\d+d_(?:click|view)", j or "")] or ["7d_click", "1d_view"]


def janela_sync(oid, desde=None, ate=None):
    """[de, ate] da próxima sincronização: dias nunca baixados + reconsulta dos dias recentes."""
    c = cfg(oid)
    ontem = (date.today() - timedelta(days=1)).isoformat()
    ate = ate or ontem
    if desde:
        return desde, ate
    feitos = [s for s in syncs() if s["fonte"] == "meta" and s["escopo"] == oid and s["ok"] and s.get("ate")]
    if not feitos:
        return c.get("desde") or (date.today() - timedelta(days=90)).isoformat(), ate
    ultimo = max(s["ate"] for s in feitos)
    reconsulta = (date.fromisoformat(ate) - timedelta(days=int(c.get("dias_reconsulta") or 7) +
                                         int(c.get("prazo_confirmacao_dias") or 0))).isoformat()
    proximo = (date.fromisoformat(ultimo) + timedelta(days=1)).isoformat()
    return min(proximo, reconsulta), ate


def cmd_sincronizar(a, buscar=None):
    ofs = [a.oferta] if a.oferta else list(acompanhadas())
    if not ofs:
        print("nenhuma oferta acompanhada: rode 'metricas.py acompanhar <oferta> --conta act_... --campanha ...'")
        return 1
    erros = 0
    for oid in ofs:
        c = cfg(oid)
        if not c.get("conta_id"):
            print(f"{oid}: sem conta de anúncio no acompanhamento")
            continue
        de, ate = janela_sync(oid, a.desde, a.ate)
        col = agora()
        try:
            r = baixar_meta(c["conta_id"], de, ate, c.get("campanhas"), c.get("janela"), buscar)
        except Exception as e:  # sem token, sem rede, sem permissão: registra a falha (status mostra) e segue
            log_sync("meta", oid, de, ate, False, erro=str(e)[:300], coletado_em=col)
            print(f"{oid}: Meta {de} a {ate} FALHOU: {str(e)[:200]}")
            erros += 1
            continue
        registrar_criativos(r["anuncios"], col)
        linhas = [linha_da_api(x, c["conta_id"], r["conta"]["currency"] or c.get("moeda"), r["conta"]["timezone_name"] or c.get("fuso"),
                               c.get("janela")) for x in r["insights"]]
        cont = importar_linhas_meta(linhas, col, "meta-api")
        log_sync("meta", oid, de, ate, True, cont, coletado_em=col)
        print(f"{oid}: Meta {de} a {ate} · {len(linhas)} linhas · {cont['nova']} novas, {cont['revisada']} revisadas, "
              f"{cont['igual']} iguais")
    entrada = dados.raiz() / "entrada"
    feitos = {s.get("arquivo") for s in syncs() if s.get("ok")}
    for pasta in sorted(entrada.iterdir()) if entrada.exists() else []:
        for arq in sorted(pasta.glob("*.*")) if pasta.is_dir() else []:
            if arq.name in feitos:
                continue
            ns = argparse.Namespace(arquivo=str(arq), coletado_em=None, oferta=a.oferta, fonte=None, fonte_tipo=None,
                                    tipo=pasta.name, conta=None, moeda=None, fuso=None, janela=None)
            (cmd_importar_meta if pasta.name == "meta" else cmd_importar)(ns)
    return 1 if erros else 0


def status_oferta(oid):
    c = cfg(oid)
    ss = [s for s in syncs() if s["escopo"] == oid]
    out = {"oferta": oid, "fontes": {}}
    ontem = (date.today() - timedelta(days=1)).isoformat()
    for fonte in sorted({s["fonte"] for s in ss} | {"meta"}):
        boas = [s for s in ss if s["fonte"] == fonte and s["ok"] and s.get("de")]
        falhas = [s for s in ss if s["fonte"] == fonte and not s["ok"]]
        cobertos = set()
        for s in boas:
            cobertos |= set(dias(s["de"], s["ate"]))
        inicio = c.get("desde") or (min(cobertos) if cobertos else None)
        pendentes = [d for d in dias(inicio, ontem) if d not in cobertos] if inicio and inicio <= ontem else []
        ult = max(boas, key=lambda s: s["coletado_em"]) if boas else None
        janela = int(c.get("dias_reconsulta") or 7) + int(c.get("prazo_confirmacao_dias") or 0)
        reconsultar = []
        if fonte in ("meta", "checkout", "leona", "utmify"):
            ultima_col = {}
            for s in boas:
                for d in dias(s["de"], s["ate"]):
                    ultima_col[d] = max(ultima_col.get(d, ""), s["coletado_em"][:10])
            reconsultar = sorted(d for d, col in ultima_col.items()
                                 if (date.fromisoformat(col) - date.fromisoformat(d)).days < janela
                                 and (date.today() - date.fromisoformat(d)).days <= janela + 30)
        out["fontes"][fonte] = {"ultima_ok": ult["quando"] if ult else None, "coletado_em": ult["coletado_em"] if ult else None,
                                "cobre": [min(cobertos), max(cobertos)] if cobertos else None, "pendentes": pendentes,
                                "reconsultar": reconsultar,
                                "ultima_falha": (max(falhas, key=lambda s: s["quando"])["erro"] if falhas and
                                                 (not ult or max(falhas, key=lambda s: s["quando"])["quando"] >= ult["quando"]) else None)}
    return out


def resumo_status(oid):
    """bloco curto pro índice da oferta e pro escritório."""
    if not cfg(oid) and not any(s["escopo"] == oid for s in syncs()):
        return None
    s = status_oferta(oid)
    m = s["fontes"].get("meta", {})
    if not m.get("ultima_ok") and not m.get("ultima_falha"):
        c = cfg(oid)
        m = dict(m, ultima_falha="nunca sincronizou: " + ("falta a conta e a campanha (metricas.py acompanhar)"
                                                         if not c.get("conta_id") else "rode metricas.py sincronizar"))
    return {"ultima_sync": m.get("ultima_ok"), "cobre": m.get("cobre"), "dias_pendentes": len(m.get("pendentes") or []),
            "reconsultar": len(m.get("reconsultar") or []), "falha": m.get("ultima_falha"),
            "fontes": {f: (v.get("ultima_ok") or "nunca") for f, v in s["fontes"].items()}}


def cmd_status(a):
    ofs = [a.oferta] if a.oferta else sorted(set(acompanhadas()) | {s["escopo"] for s in syncs() if s["escopo"] != "-"})
    ok, desc = dados.persistente()
    print(f"Dados: {desc}" if ok else f"ATENÇÃO: {desc}")
    if not ofs:
        print("nenhuma oferta acompanhada ainda")
    for oid in ofs:
        s = status_oferta(oid)
        print(f"\n## {oid}")
        for fonte, f in s["fontes"].items():
            pend = f["pendentes"]
            txt_p = "nenhum" if not pend else (f"{len(pend)} ({pend[0]} a {pend[-1]})" if len(pend) > 3 else ", ".join(pend))
            print(f"- {fonte}: última sincronização boa {f['ultima_ok'] or 'nunca'} · cobre {' a '.join(f['cobre']) if f['cobre'] else '—'}"
                  f" · dias pendentes: {txt_p} · a reconsultar: {len(f['reconsultar'])}"
                  + (f" · última tentativa falhou: {f['ultima_falha'][:120]}" if f["ultima_falha"] else ""))
    sem = [l for l in atuais("meta_dia") if not ctx(l).get("oferta")]
    if sem:
        print(f"\n{len(sem)} linhas da Meta sem oferta (campanhas não acompanhadas): "
              + ", ".join(sorted({l.get('campanha_nome') or l.get('campanha_id') or '?' for l in sem})[:5]))
    return 0


def cmd_acompanhar(a):
    ofs = acompanhadas()
    c = ofs.get(a.oferta, {})
    for k in ("conta_id", "padrao_nome", "mercado", "moeda", "fuso", "canal", "destino", "objetivo", "janela", "desde"):
        v = getattr(a, k.replace("conta_id", "conta"))
        if v:
            c[k] = v
    for k in ("cpa_alvo", "custo_variavel", "dias_reconsulta", "prazo_confirmacao_dias"):
        v = getattr(a, k)
        if v is not None:
            c[k if k != "custo_variavel" else "custo_variavel_por_venda"] = v
    if a.campanha:
        c["campanhas"] = sorted(set(c.get("campanhas", [])) | set(a.campanha))
    for dc in a.destino_campanha or []:
        k, v = dc.split("=", 1)
        c.setdefault("destinos_campanha", {})[k] = v
    ofs[a.oferta] = c
    salvar_acomp(ofs)
    print(f"{a.oferta} acompanhada: " + ", ".join(f"{k}={v}" for k, v in c.items()))
    print("dados reais ficam em " + str(dados.raiz()) + " (privado). Próximo: metricas.py sincronizar --oferta " + a.oferta)
    return 0


# ---------------------------------------------------------------- seleção e agregação
def periodo_args(a):
    return getattr(a, "de", None), getattr(a, "ate", None)


def linhas_meta(oid=None, de=None, ate=None, conta=None, pais=None, canal=None, destino=None, anuncios=None, ate_coleta=None):
    out = []
    for l in atuais("meta_dia", ate_coleta):
        c = ctx(l)
        if oid and c.get("oferta") != oid:
            continue
        if (de and l["data"] < de) or (ate and l["data"] > ate):
            continue
        if conta and l.get("conta_id") != conta:
            continue
        if pais and (c.get("mercado") or "").upper() != pais.upper():
            continue
        if canal and c.get("canal") != canal:
            continue
        if destino and c.get("destino") != destino:
            continue
        if anuncios is not None and l.get("anuncio_id") not in anuncios:
            continue
        out.append(l)
    return out


def vendas(oid, de=None, ate=None, ate_coleta=None):
    return [v for v in atuais("venda", ate_coleta) if v.get("oferta") == oid and (not de or (v.get("data") or "") >= de)
            and (not ate or (v.get("data") or "") <= ate)]


def tem_vendas_confirmadas(oid):
    return any(v.get("oferta") == oid for v in atuais("venda"))


def somar(linhas):
    s = {c: None for c in SOMAVEIS}
    tw = tn = 0
    video_inaplic = bool(linhas) and all(l.get("inaplicavel") for l in linhas)
    for l in linhas:
        for c in SOMAVEIS:
            v = l["m"].get(c)
            if v is not None:
                s[c] = (s[c] or 0) + v
        t, rep = l["m"].get("tempo_medio_s"), l["m"].get("reproducoes")
        if t is not None and rep:
            tw += t * rep
            tn += rep
    s["tempo_medio_s"] = tw / tn if tn else None
    s["video_inaplicavel"] = video_inaplic
    s["dias"] = sorted({l["data"] for l in linhas if (l["m"].get("gasto") or 0) > 0 or (l["m"].get("impressoes") or 0) > 0})
    s["moedas"] = sorted({l.get("moeda") for l in linhas if l.get("moeda")})
    return s


def resultado(oid, s, vs, extras=None, ofertas_vendas=True):
    """junta métricas da Meta (s) com vendas confirmadas (vs) e fontes de plataforma (extras)."""
    c = cfg(oid)
    extras = extras or {}
    aprov = [v for v in vs if v.get("status") == "aprovada"]
    princ = [v for v in aprov if (v.get("item") or "principal") == "principal"]
    pend = [v for v in vs if v.get("status") == "pendente"]
    reemb = [v for v in vs if v.get("status") in ("reembolsada", "chargeback")]
    recebidas = [v for v in vs if v.get("status") in ("aprovada", "reembolsada", "chargeback")]
    r = {"compradores": len({v.get("comprador") or v["pedido"] for v in princ}) if ofertas_vendas else None,
         "pedidos_extras": len([v for v in aprov if (v.get("item") or "principal") != "principal"]),
         "receita_bruta": sum(v.get("valor") or 0 for v in recebidas) if ofertas_vendas else None,
         "taxas": None if any(v.get("taxa") is None for v in recebidas) else sum(v.get("taxa") or 0 for v in recebidas),
         "reembolsos": sum(v.get("reembolso") or 0 for v in reemb), "reembolsados": len(reemb),
         "pendentes": len(pend), "pendentes_valor": sum(v.get("valor") or 0 for v in pend)}
    r["receita_liquida"] = None if r["receita_bruta"] is None else r["receita_bruta"] - (r["taxas"] or 0) - r["reembolsos"]
    cv = c.get("custo_variavel_por_venda")
    r["custos_variaveis"] = None if cv is None or r["compradores"] is None else cv * r["compradores"]
    r["faltam_custos"] = [x for x, v in (("taxas", r["taxas"]), ("custo variável por venda", cv)) if v is None]
    gasto = s.get("gasto")
    if ofertas_vendas:
        r["fonte_compras"] = "checkout (confirmadas)"
        r["compras_usadas"] = r["compradores"]
    elif extras.get("utmify_vendas") is not None:
        r["fonte_compras"], r["compras_usadas"] = "Utmify (reportadas)", extras["utmify_vendas"]
    elif s.get("compras") is not None:
        r["fonte_compras"], r["compras_usadas"] = "Meta (reportadas pela plataforma)", s["compras"]
    else:
        r["fonte_compras"], r["compras_usadas"] = "sem dado", None
    r["cpa"] = div(gasto, r["compras_usadas"])
    r["conversas"] = extras.get("leona_conversas") if extras.get("leona_conversas") is not None else s.get("conversas")
    r["fonte_conversas"] = "Leona" if extras.get("leona_conversas") is not None else ("Meta" if s.get("conversas") is not None else None)
    r["margem"] = None if r["receita_liquida"] is None or gasto is None else \
        r["receita_liquida"] - (r["custos_variaveis"] or 0) - gasto
    r["roas"] = div(r["receita_liquida"], gasto)
    r["receita_plataforma"] = s.get("receita")
    return r


def derivadas(s):
    rep = s.get("reproducoes") or s.get("video_3s")
    return {"cpm": div((s.get("gasto") or 0) * 1000, s.get("impressoes")) if s.get("gasto") is not None else None,
            "ctr_link": div(s.get("cliques_link"), s.get("impressoes")), "cpc_link": div(s.get("gasto"), s.get("cliques_link")),
            "ctr_todos": div(s.get("cliques_todos"), s.get("impressoes")),
            "gancho": None if s.get("video_inaplicavel") else div(s.get("video_3s"), s.get("impressoes")),
            "thruplay_taxa": None if s.get("video_inaplicavel") else div(s.get("thruplay"), s.get("impressoes")),
            "ret": {p: (None if s.get("video_inaplicavel") else div(s.get(p), rep)) for p in ("p25", "p50", "p75", "p95", "p100")},
            "carregamento": div(s.get("lp_views"), s.get("cliques_link"))}


def evidencia(r, gasto, alvo=None):
    n = r.get("compras_usadas")
    if n is None:
        return "sem dado de compra"
    if n == 0:
        return "sem compra"
    base = "boa" if n >= 5 else "razoável" if n >= 3 else "pouca"
    if alvo and gasto is not None and gasto < 2 * alvo:
        base += f", gasto < 2× CPA alvo"
    return f"{base} ({n} compra{'s' if n != 1 else ''})"


def unidades(linhas, por):
    """agrupa linhas por anúncio ou por peça. Por peça: só anúncios de uma peça só ou linhas por asset;
    anúncio com várias peças e só resultado do anúncio inteiro fica de fora (listado à parte)."""
    grupos, fora = {}, {}
    for l in linhas:
        c = ctx(l)
        moeda = l.get("moeda") or "?"
        if por == "anuncio":
            k = (l["anuncio_id"], moeda)
            grupos.setdefault(k, []).append(l)
            continue
        if l.get("nivel") == "asset":
            p = _peca_do_asset(l.get("asset"))
            if p:
                grupos.setdefault((p, moeda), []).append(l)
            continue
        ps = c.get("pecas") or []
        if len(ps) == 1:
            grupos.setdefault((ps[0], moeda), []).append(l)
        elif len(ps) > 1:
            fora.setdefault(l["anuncio_id"], []).append(l)
        else:
            fora.setdefault(l["anuncio_id"], []).append(l)
    return grupos, fora


def _peca_do_asset(asset):
    if not asset:
        return None
    tipo, _, aid = asset.partition(":")
    for p in atuais("peca"):
        if (tipo == "video" and aid in map(str, p.get("meta_video_ids") or [])) or (tipo == "image" and aid in (p.get("image_hashes") or [])):
            return p["id"]
    return None


def avaliar(oid, linhas, vs_todas, por_asset=False):
    s = somar(linhas)
    ads = {l["anuncio_id"] for l in linhas}
    tem = tem_vendas_confirmadas(oid)
    if por_asset:
        vs = []  # venda não tem asset: não dá pra atribuir a uma peça de anúncio dinâmico
        tem = False
    else:
        ds = set(s["dias"]) or {l["data"] for l in linhas}
        de, ate = (min(ds), max(ds)) if ds else (None, None)
        vs = [v for v in vs_todas if v.get("anuncio_id") in ads and de and de <= (v.get("data") or "") <= ate]
    extras = {}
    ut = [u for u in atuais("utmify_dia") if u.get("anuncio_id") in ads and u.get("data") in set(l["data"] for l in linhas)]
    if ut:
        extras["utmify_vendas"] = sum(u.get("vendas") or 0 for u in ut)
    le = [u for u in atuais("leona_dia") if u.get("anuncio_id") in ads and u.get("data") in set(l["data"] for l in linhas)]
    if le:
        extras["leona_conversas"] = sum(u.get("conversas") or 0 for u in le)
    r = resultado(oid, s, vs, extras, ofertas_vendas=tem)
    return s, derivadas(s), r


def rotulo(l_ou_id):
    if isinstance(l_ou_id, str) and l_ou_id.startswith("P-"):
        p = peca_reg(l_ou_id) or {}
        return f"{l_ou_id} ({Path(p.get('arquivo') or '').name or '?'})"
    l = l_ou_id if isinstance(l_ou_id, dict) else _ultima_meta(l_ou_id) or {"anuncio_id": l_ou_id}
    return f"{l.get('anuncio_nome') or '?'} [{l.get('anuncio_id')}]"


def achar_anuncio(termo):
    ids = {}
    for l in atuais("meta_dia"):
        ids[l["anuncio_id"]] = l.get("anuncio_nome") or ""
    for a in atuais("anuncio"):
        ids.setdefault(a["anuncio_id"], "")
    if termo in ids:
        return termo
    achados = [i for i, n in ids.items() if norm(termo) in norm(n)]
    if len(achados) == 1:
        return achados[0]
    if not achados:
        return termo  # anúncio ainda sem métrica (vínculo manual)
    raise SystemExit(f"'{termo}' bate com mais de um anúncio:\n" + "\n".join(f"  {i}\t{ids[i]}" for i in achados))


def resolver_oferta(termo):
    if not termo:
        return None
    ofs = set(acompanhadas()) | {ctx(l).get("oferta") for l in atuais("meta_dia")} - {None}
    if termo in ofs:
        return termo

    def nome(o):
        j = RAIZ / "ofertas" / o / "oferta.json"
        try:
            return json.loads(j.read_text(encoding="utf-8")).get("nome", "") if j.exists() else ""
        except Exception:
            return ""
    alvo = norm(termo).replace("-", " ")
    achados = [o for o in ofs if all(p in f"{norm(o).replace('-', ' ')} {norm(nome(o))}" for p in alvo.split())]
    if len(achados) == 1:
        return achados[0]
    if len(achados) > 1:
        raise SystemExit(f"'{termo}' bate com: {', '.join(sorted(achados))}. Qual?")
    try:
        import aprendizado
        return aprendizado.resolver(termo)
    except SystemExit:
        raise SystemExit(f"nenhuma oferta com dados de métricas parece com '{termo}' (status: metricas.py status)")


# ---------------------------------------------------------------- linha do tempo da oferta (histórico de aprendizado)
def eventos(oid):
    try:
        import aprendizado
        if not aprendizado.arq_hist(oid).exists():
            return []
        return aprendizado._ler_aplicado(oid)
    except Exception:
        return []


def _bate(rotulo_ap, linha):
    if not rotulo_ap:
        return False
    base, _, dest = str(rotulo_ap).partition("→")
    base = norm(base)
    if base and (base == str(linha.get("anuncio_id")) or base in norm(linha.get("anuncio_nome"))):
        return not dest.strip() or norm(dest) == norm(ctx(linha).get("destino") or "")
    return False


def eventos_do_anuncio(oid, linha):
    """registros do histórico que tocam este anúncio (pelo nome/id) ou o destino dele, inteiro."""
    out = []
    dest = ctx(linha).get("destino")
    tipos = {"x1": ("flow",), "tsl": ("pagina", "checkout"), "vsl": ("vsl", "pagina", "checkout")}.get(dest, ())
    for r in eventos(oid):
        if r["tipo"] in ("atualizacao", "releitura", "leitura"):
            continue  # atualizações e releituras vêm penduradas no registro principal (aprendizado.consolidado)
        if r["tipo"] == "veiculacao":
            if _bate(r.get("anuncio"), linha):
                out.append(r)
            continue
        if r["tipo"] == "componente":
            if r.get("componente") in tipos:
                out.append(r)
            continue
        ads = r.get("anuncios") or ([r["anuncio"]] if r.get("anuncio") else [])
        if ads:
            if any(_bate(x, linha) for x in ads):
                out.append(r)
        elif r.get("destino"):
            if r["destino"] == dest:
                out.append(r)
        elif not r.get("canal") or r.get("canal") == ctx(linha).get("canal"):
            out.append(r)
    return out


def incidentes(oid, linha):
    """dias em que um erro registrado atrapalhou a leitura deste anúncio (periodo do erro até a correção)."""
    out = []
    try:
        import aprendizado
        cons = aprendizado.consolidado(oid)
    except Exception:
        cons = {}
    for r in eventos_do_anuncio(oid, linha):
        if r["tipo"] != "erro":
            continue
        ini = (r.get("periodo") or {}).get("inicio") or r.get("data")
        corr = [x.get("data") for x in (cons.get(r["id"]) or {}).get("atualizacoes", []) if x.get("correcao")]
        fim = (r.get("periodo") or {}).get("fim") or (min(corr) if corr else None) or (None if r.get("status") == "aberto" else r.get("data"))
        if r.get("destino") and r["destino"] != ctx(linha).get("destino"):
            continue
        out.append({"id": r["id"], "titulo": r.get("titulo"), "de": ini, "ate": fim})
    return out


def data_evento(r):
    return r.get("desde") or r.get("data") or (r.get("periodo") or {}).get("inicio")


# ---------------------------------------------------------------- consultas
def _fmt_periodo(s):
    return f"{s['dias'][0]} a {s['dias'][-1]} ({len(s['dias'])} dias com entrega)" if s["dias"] else "sem entrega"


def criterio_auto(oid):
    c = cfg(oid)
    if c.get("objetivo"):
        return c["objetivo"], "objetivo registrado no acompanhamento da oferta"
    return ("custo_comprador", "canal X1: custo por comprador confirmado") if c.get("canal") == "x1" else \
        ("cpa", "canal Direct: CPA (gasto ÷ compras atribuídas)")


ORDEM = {"cpa": ("cpa", False), "custo_comprador": ("cpa", False), "ctr": ("ctr_link", True), "gancho": ("gancho", True),
         "compras": ("compras_usadas", True), "margem": ("margem", True), "roas": ("roas", True)}


def ranking(oid, criterio, por="anuncio", de=None, ate=None, conta=None, pais=None, canal=None, destino=None):
    ls = linhas_meta(oid, de, ate, conta, pais, canal, destino)
    grupos, fora = unidades(ls, por)
    vs = vendas(oid)
    itens = []
    for (k, moeda), g in grupos.items():
        s, d, r = avaliar(oid, g, vs, por_asset=(por == "peca" and any(x.get("nivel") == "asset" for x in g)))
        itens.append({"id": k, "moeda": moeda, "s": s, "d": d, "r": r, "linhas": g})
    campo, desc = ORDEM[criterio]

    def valor(i):
        return i["r"].get(campo) if campo in i["r"] else i["d"].get(campo)
    com = [i for i in itens if valor(i) is not None]
    sem = [i for i in itens if valor(i) is None]
    com.sort(key=lambda i: valor(i), reverse=desc)
    sem.sort(key=lambda i: -(i["s"].get("gasto") or 0))
    return com, sem, fora, ls


def linha_ranking(n, i, alvo):
    s, d, r = i["s"], i["d"], i["r"]
    l0 = i["linhas"][0]
    c = ctx(l0)
    nome = rotulo(i["id"]) if str(i["id"]).startswith("P-") else rotulo(l0)
    contas = sorted({x.get("conta_nome") or x.get("conta_id") for x in i["linhas"]})
    return [n, nome, ", ".join(contas), c.get("destino") or "—", _fmt_periodo(s), dinheiro(s["gasto"], i["moeda"]),
            inteiro(s["impressoes"]), pct(d["ctr_link"], 2), f"{inteiro(r['compras_usadas'])}",
            dinheiro(r["cpa"], i["moeda"]) if r["compras_usadas"] else "— (sem compra)", dinheiro(r["receita_liquida"], i["moeda"]),
            evidencia(r, s["gasto"], alvo)]


def cmd_ranking(a):
    oid = resolver_oferta(a.oferta)
    crit, motivo = (a.criterio, "pedido") if a.criterio != "auto" else criterio_auto(oid)
    com, sem, fora, ls = ranking(oid, crit, a.por, a.de, a.ate, a.conta, a.pais, a.canal, a.destino)
    if not ls:
        print(f"{oid}: nenhuma linha de métrica no período/filtros pedidos (metricas.py status --oferta {oid})")
        return 1
    s_all = somar(ls)
    alvo = cfg(oid).get("cpa_alvo")
    rot = {"cpa": "menor CPA (gasto ÷ compras atribuídas)", "custo_comprador": "menor custo por comprador confirmado",
           "ctr": "maior CTR de link (cliques no link ÷ impressões, somados)", "gancho": "maior taxa de gancho (reproduções de 3 s ÷ impressões)",
           "compras": "mais compras atribuídas", "margem": "maior margem de contribuição", "roas": "maior ROAS (receita líquida ÷ gasto)"}[crit]
    print(f"# Ranking por {'peça' if a.por == 'peca' else 'anúncio'} · {oid}")
    print(f"Critério: {rot} ({motivo}). Período: {_fmt_periodo(s_all)}. Gasto total: "
          f"{' + '.join(dinheiro(somar([l for l in ls if l.get('moeda') == m])['gasto'], m) for m in s_all['moedas'])}.")
    filtros = [f"{k}={v}" for k, v in (("conta", a.conta), ("país", a.pais), ("canal", a.canal), ("destino", a.destino)) if v]
    if filtros:
        print("Filtros: " + ", ".join(filtros))
    f = (com[0]["r"]["fonte_compras"] if com else sem[0]["r"]["fonte_compras"] if sem else "")
    print(f"Compras: {f}. Taxas somadas de contagens do período (nunca média de taxas diárias).\n")
    cab = ["#", "peça" if a.por == "peca" else "anúncio", "conta", "destino", "período", "gasto", "impressões", "CTR link",
           "compras", "custo por comprador" if crit == "custo_comprador" else "CPA", "receita líquida", "evidência"]
    print(tabela(cab, [linha_ranking(n, i, alvo) for n, i in enumerate(com[:a.top], 1)]))
    if len(com) > a.top:
        print(f"\n(+{len(com) - a.top} com valor calculável fora do top {a.top})")
    if sem:
        print("\nSem valor calculável pelo critério (gasto visível, CPA não calculável):")
        print(tabela(cab, [linha_ranking("—", i, alvo) for i in sem]))
    if fora:
        print("\nAnúncios com várias peças e resultado só do anúncio inteiro (não somados a nenhuma peça):")
        for aid, g in fora.items():
            print(f"- {rotulo(g[0])}: gasto {dinheiro(somar(g)['gasto'], g[0].get('moeda'))}, "
                  f"peças {', '.join(ctx(g[0]).get('pecas') or ['não identificadas'])}")
    if com and "pouca" in evidencia(com[0]["r"], com[0]["s"]["gasto"], alvo):
        print(f"\nCuidado: o 1º lugar tem {evidencia(com[0]['r'], com[0]['s']['gasto'], alvo)}: posição numérica, não evidência "
              "pra receber mais verba.")
    return 0


def cmd_contas(a):
    oid = resolver_oferta(a.oferta)
    ls = linhas_meta(oid)
    if not ls:
        print(f"{oid}: sem métricas ainda")
        return 1
    print(f"# Onde {oid} rodou")
    por = {}
    for l in ls:
        por.setdefault((l.get("conta_id"), l.get("conta_nome"), l.get("campanha_id"), l.get("campanha_nome"), l.get("moeda")), []).append(l)
    linhas = []
    for (cid, cn, kid, kn, moeda), g in sorted(por.items(), key=lambda x: str(x[0])):
        s = somar(g)
        linhas.append([f"{cn or ''} ({cid})", f"{kn or ''} ({kid})", ctx(g[0]).get("destino") or "—", _fmt_periodo(s),
                       len({x['anuncio_id'] for x in g}), dinheiro(s["gasto"], moeda)])
    print(tabela(["conta", "campanha", "destino", "período", "anúncios", "gasto"], linhas))
    return 0


def _resolver_itens(termos, oid=None):
    out = []
    for t in termos:
        if t.startswith("P-"):
            out.append(("peca", t))
        else:
            out.append(("anuncio", achar_anuncio(t)))
    return out


def _linhas_item(tipo, k, de=None, ate=None, oid=None):
    if tipo == "anuncio":
        return linhas_meta(oid, de, ate, anuncios={k})
    out = []
    for l in linhas_meta(oid, de, ate):
        if l.get("nivel") == "asset":
            if _peca_do_asset(l.get("asset")) == k:
                out.append(l)
        elif ctx(l).get("pecas") == [k]:
            out.append(l)
    return out


def cmd_comparar(a):
    itens = _resolver_itens(a.itens)
    linhas = []
    arquivos = []
    for tipo, k in itens:
        ls = _linhas_item(tipo, k, a.de, a.ate)
        if not ls:
            linhas.append([rotulo(k), "sem métricas"] + ["—"] * 10)
            continue
        oid = ctx(ls[0]).get("oferta")
        s, d, r = avaliar(oid, ls, vendas(oid))
        m = ls[0].get("moeda")
        linhas.append([rotulo(k) if tipo == "peca" else rotulo(ls[0]), oid, ctx(ls[0]).get("destino") or "—", _fmt_periodo(s),
                       dinheiro(s["gasto"], m), pct(d["ctr_link"], 2), dinheiro(d["cpc_link"], m), dinheiro(d["cpm"], m),
                       inteiro(r["compras_usadas"]), dinheiro(r["cpa"], m) if r["compras_usadas"] else "—",
                       dinheiro(r["receita_liquida"], m), "—" if r["roas"] is None else f"{r['roas']:.2f}".replace(".", ",")])
        pecas = [k] if tipo == "peca" else (ctx(ls[0]).get("pecas") or [])
        for p in pecas:
            pr = peca_reg(p) or {}
            arquivos.append(f"- {rotulo(ls[0]) if tipo == 'anuncio' else p}: `{pr.get('arquivo') or 'arquivo não registrado'}`"
                            + ("" if pr.get("existe_arquivo") else " (não encontrado no registro)") + f" · {resumo_leitura(pr.get('leitura'))}")
        if not pecas:
            arquivos.append(f"- {rotulo(ls[0])}: sem peça vinculada (metricas.py anuncio {k} --peca P-...)")
    print("# Comparação\n")
    print(tabela(["item", "oferta", "destino", "período", "gasto", "CTR link", "CPC link", "CPM", "compras", "CPA", "receita líquida",
                  "ROAS"], linhas))
    print("\nCompras = confirmadas no checkout quando a oferta tem vendas importadas; senão, a fonte aparece no ranking.")
    print("\nArquivos (abrir no computador ou na pasta da oferta):\n" + "\n".join(arquivos))
    return 0


def cmd_gancho(a):
    oid = resolver_oferta(a.oferta)
    ls = linhas_meta(oid, a.de, a.ate)
    grupos, fora = unidades(ls, a.por)
    vs = vendas(oid)
    linhas = []
    melhores = []
    for (k, moeda), g in grupos.items():
        s, d, r = avaliar(oid, g, vs, por_asset=(a.por == "peca" and any(x.get("nivel") == "asset" for x in g)))
        nome = rotulo(k) if a.por == "peca" else rotulo(g[0])
        if s["video_inaplicavel"]:
            linhas.append([nome, inteiro(s["impressoes"]), "inaplicável (imagem)", "—", "—", "—", "—", "—", inteiro(r["compras_usadas"])])
            continue
        ret = d["ret"]
        linhas.append([nome, inteiro(s["impressoes"]), pct(d["gancho"]), pct(d["thruplay_taxa"]), pct(ret["p25"]), pct(ret["p50"]),
                       pct(ret["p75"]), pct(ret["p100"]), inteiro(r["compras_usadas"])])
        melhores.append((nome, d["gancho"], r["compras_usadas"], s["impressoes"]))
    print(f"# Gancho e retenção do vídeo do anúncio (Meta) · {oid}\n")
    print("Gancho = reproduções de 3 s ÷ impressões. 25%..100% = ÷ reproduções do vídeo do anúncio. Isto é o vídeo do ANÚNCIO "
          "na Meta, não a VSL da página (essa está em 'funil') nem compra.\n")
    print(tabela(["item", "impressões", "gancho (3 s)", "ThruPlay ÷ imp.", "25%", "50%", "75%", "100%", "compras"], linhas))
    v = [m for m in melhores if m[1] is not None]
    if v:
        g = max(v, key=lambda m: m[1])
        c = max(melhores, key=lambda m: m[2] or 0)
        print(f"\nMelhor gancho: {g[0]} ({pct(g[1])} de {inteiro(g[3])} impressões). Mais compradores: {c[0]} ({inteiro(c[2])}).")
        if g[0] != c[0]:
            print("Não são o mesmo: segurar a atenção nos primeiros segundos não garantiu compra. Compare a promessa do gancho com o "
                  "que a pessoa encontra depois do clique.")
    return 0


def serie(linhas, vs, oid):
    por_dia = {}
    for l in linhas:
        por_dia.setdefault(l["data"], []).append(l)
    tem = tem_vendas_confirmadas(oid)
    ads = {l["anuncio_id"] for l in linhas}
    leona = {}
    for u in atuais("leona_dia"):
        if u.get("anuncio_id") in ads and u.get("conversas") is not None:
            leona[u["data"]] = leona.get(u["data"], 0) + u["conversas"]
    out = []
    for d in sorted(por_dia):
        s = somar(por_dia[d])
        vd = [v for v in vs if v.get("data") == d]
        r = resultado(oid, s, vd, {"leona_conversas": leona[d]} if d in leona else None, ofertas_vendas=tem)
        out.append({"data": d, "s": s, "d": derivadas(s), "r": r})
    return out


def sinais(ser, minimo_compras=3, x1=False):
    """Primeiro dia a partir do qual CPM, CTR de link ou conversão (compras ÷ cliques no link) ficam 25% ou mais
    longe da base (3 primeiros dias com entrega), olhando a janela de 3 dias que começa nele e a seguinte.
    Conversão só entra quando a base tem pelo menos 3 compras: com 1 ou 2 por dia, a variação é ruído."""
    ser = [x for x in ser if (x["s"].get("impressoes") or 0) > 0]
    if len(ser) < 6:
        return []

    def janela(xs, campo):
        g = sum(x["s"].get("gasto") or 0 for x in xs)
        im = sum(x["s"].get("impressoes") or 0 for x in xs)
        cl = sum(x["s"].get("cliques_link") or 0 for x in xs)
        en = sum((x["r"].get("conversas") or 0) if x1 else (x["s"].get("cliques_link") or 0) for x in xs)
        co = sum(x["r"].get("compras_usadas") or 0 for x in xs)
        return {"cpm": div(g * 1000, im), "ctr": div(cl, im), "conv": div(co, en)}[campo]
    out = []
    base = ser[:3]
    for campo, nome in (("cpm", "CPM"), ("ctr", "CTR de link"), ("conv", "conversa→comprador" if x1 else "conversão clique→compra")):
        if campo == "conv" and sum(x["r"].get("compras_usadas") or 0 for x in base) < minimo_compras:
            continue
        b = janela(base, campo)
        if not b:
            continue
        for i in range(3, len(ser) - 3):
            v1, v2 = janela(ser[i:i + 3], campo), janela(ser[i + 1:i + 4], campo)
            if v1 is None or v2 is None:
                continue
            var1, var2 = (v1 - b) / b, (v2 - b) / b
            if campo == "conv":  # poucas compras: a diferença em compras precisa passar da variação normal (Poisson)
                cl = sum((x["r"].get("conversas") or 0) if x1 else (x["s"].get("cliques_link") or 0) for x in ser[i:i + 3])
                obs = sum(x["r"].get("compras_usadas") or 0 for x in ser[i:i + 3])
                esperado = b * cl
                if abs(obs - esperado) < max(2, 1.5 * esperado ** 0.5):
                    continue
            if abs(var1) >= 0.25 and abs(var2) >= 0.25 and (var1 > 0) == (var2 > 0):
                k = i
                if campo != "conv":  # a janela pode começar 1 ou 2 dias antes da virada: anda até o dia que já mudou
                    while k < i + 2 and abs(((janela([ser[k]], campo) or b) - b) / b) < 0.125:
                        k += 1
                    v1 = janela(ser[k:k + 3], campo) or v1
                out.append({"metrica": nome, "campo": campo, "dia": ser[k]["data"], "base": b, "depois": v1, "var": (v1 - b) / b})
                break
    return sorted(out, key=lambda x: x["dia"])


def leitura_sinais(sin):
    if not sin:
        return ["nenhuma mudança sustentada de 25% ou mais em CPM, CTR de link ou conversão: o desempenho ficou no mesmo patamar."]
    m = {x["campo"]: x for x in sin}
    out = []
    for x in sin:
        sobe = x["var"] > 0
        if x["campo"] == "cpm":
            out.append(f"{x['dia']}: CPM {'subiu' if sobe else 'caiu'}" + (" com o CTR de link estável: o leilão ou o público ficou mais "
                       "caro, não o anúncio que parou de atrair clique. Ver frequência do período e concorrência." if "ctr" not in m and sobe
                       else "."))
        elif x["campo"] == "ctr":
            out.append(f"{x['dia']}: CTR de link {'subiu' if sobe else 'caiu'}" + (" com o CPM estável: o anúncio perdeu força com "
                       "quem vê (cansaço ou público diferente)." if "cpm" not in m and not sobe else "."))
        else:
            out.append(f"{x['dia']}: {x['metrica']} {'subiu' if sobe else 'caiu'}" + (
                " com o CTR de link estável: o que mudou está depois do clique (página, VSL, checkout, flow, conversa ou "
                "pagamento)." if "ctr" not in m else ".") + " Veja abaixo o que mudou perto dessa data.")
    if len(sin) > 1:
        out.append("Mais de uma mudança: a que apareceu primeiro orienta a investigação.")
    return out


def cmd_diario(a, mostrar_contexto=False):
    tipo, k = _resolver_itens([a.item])[0]
    ls = _linhas_item(tipo, k, a.de, a.ate)
    if not ls:
        print(f"{a.item}: sem métricas (metricas.py status)")
        return 1
    oid = ctx(ls[0]).get("oferta")
    m = ls[0].get("moeda")
    vs = [v for v in vendas(oid) if v.get("anuncio_id") in {l["anuncio_id"] for l in ls}]
    ser = serie(ls, vs, oid)
    alvo = cfg(oid).get("cpa_alvo")
    inc = incidentes(oid, ls[0]) if tipo == "anuncio" else []
    evs = eventos_do_anuncio(oid, ls[0]) if tipo == "anuncio" else []
    cab = ["dia", "gasto", "impressões", "CPM", "cliques link", "CTR link", "CPC link",
           "conversas (Leona)" if any(x["r"].get("fonte_conversas") == "Leona" for x in ser) else "conversas (Meta)"
           if ctx(ls[0]).get("canal") == "x1" else "página carregada (Meta)", "compras", "CPA", "observação"]
    linhas = []
    gastos = [x["s"]["gasto"] for x in ser if x["s"].get("gasto")]
    med = statistics.median(gastos) if gastos else 0
    for x in ser:
        s, d, r = x["s"], x["d"], x["r"]
        obs = []
        for i in inc:
            if i["de"] and i["de"] <= x["data"] <= (i["ate"] or "9999"):
                obs.append(f"⚠ {i['id']} {i['titulo'][:40]}")
        if (s["impressoes"] or 0) < 300 or (s["gasto"] or 0) < 0.3 * med:
            obs.append("pouca entrega")
        for e in evs:
            if data_evento(e) == x["data"] and e["tipo"] in ("mudanca", "componente", "decisao", "rodada", "teste"):
                obs.append(f"{e['id']} {e['tipo']}")
        entrada = r["conversas"] if ctx(ls[0]).get("canal") == "x1" else s["lp_views"]
        linhas.append([x["data"], dinheiro(s["gasto"], m), inteiro(s["impressoes"]), dinheiro(d["cpm"], m), inteiro(s["cliques_link"]),
                       pct(d["ctr_link"], 2), dinheiro(d["cpc_link"], m), inteiro(entrada), inteiro(r["compras_usadas"]),
                       dinheiro(r["cpa"], m) if r["compras_usadas"] else "—", "; ".join(obs)])
    if not mostrar_contexto:
        print(f"# Dia a dia · {rotulo(k) if tipo == 'peca' else rotulo(ls[0])} · {oid}\n")
    print(tabela(cab, linhas))
    sin = sinais(ser, x1=ctx(ls[0]).get("canal") == "x1")
    print("\n## O que mudou e quando")
    for s_ in sin:
        fmt = (lambda v: dinheiro(v, m)) if s_["campo"] == "cpm" else pct
        print(f"- {s_['metrica']}: {fmt(s_['base'])} nos 3 primeiros dias → {fmt(s_['depois'])} a partir de {s_['dia']} "
              f"({'+' if s_['var'] > 0 else ''}{s_['var'] * 100:.0f}%)")
    for frase in leitura_sinais(sin):
        print("- Leitura: " + frase)
    perto = []
    for s_ in sin:
        dd = date.fromisoformat(s_["dia"])
        for e in evs:
            de_ = data_evento(e)
            dif = (date.fromisoformat(de_) - dd).days if de_ else None
            if dif is not None and abs(dif) <= 3 and e["tipo"] not in ("leitura", "veiculacao"):
                quando = "no mesmo dia" if dif == 0 else f"{abs(dif)} dia{'s' if abs(dif) > 1 else ''} {'depois' if dif > 0 else 'antes'}"
                perto.append(f"{e['id']} ({de_}, {e['tipo']}, {quando} do sinal de {s_['metrica']}): {e.get('titulo')}")
    perto = [p for p in perto if not any(p.startswith(i["id"] + " ") for i in inc)]
    for i in inc:
        perto.append(f"{i['id']} erro de {i['de']} a {i['ate'] or 'aberto'}: {i['titulo']}")
    if perto:
        print("\nNo histórico da oferta, perto dessas datas:")
        for p in dict.fromkeys(perto):
            print("- " + p)
        print("Isso orienta a investigação; só vira causa com evidência (erro confirmado, conferência no celular, dado da fonte).")
    revs = revisoes("meta_dia", lambda d: d.get("anuncio_id") in {l["anuncio_id"] for l in ls}) + \
        revisoes("venda", lambda d: d.get("anuncio_id") in {l["anuncio_id"] for l in ls})
    if revs:
        print(f"\n{len(revs)} revisões nestes dados (compra atrasada, confirmação, reembolso ou ajuste da plataforma): "
              f"metricas.py abandono {a.item} mostra o antes e o depois.")
    return 0


def cmd_historia(a):
    aid = achar_anuncio(a.item)
    ls = linhas_meta(anuncios={aid})
    if not ls:
        print(f"{a.item}: sem métricas")
        return 1
    l0 = min(ls, key=lambda l: l["data"])
    c = ctx(l0)
    oid = c.get("oferta")
    s, d, r = avaliar(oid, ls, vendas(oid))
    m = l0.get("moeda")
    print(f"# {rotulo(l0)} desde o primeiro dia\n")
    print(f"- Oferta {oid} · mercado {c.get('mercado') or '—'} · canal {c.get('canal') or '—'} · destino {c.get('destino') or '—'} · moeda {m} · fuso {l0.get('fuso') or '—'}")
    print(f"- Conta {l0.get('conta_nome') or ''} ({l0.get('conta_id')}) · campanha {l0.get('campanha_nome')} ({l0.get('campanha_id')}) · "
          f"conjunto {l0.get('conjunto_nome')} ({l0.get('conjunto_id')}) · criativo {(anuncio_reg(aid) or {}).get('criativo_id') or '—'}")
    print(f"- Primeiro dia {l0['data']} · último {max(l['data'] for l in ls)} · {_fmt_periodo(s)}")
    for p in c.get("pecas") or []:
        pr = peca_reg(p) or {}
        print(f"- Peça {p}: `{pr.get('arquivo')}` · {resumo_leitura(pr.get('leitura'))}")
    if len(c.get("pecas") or []) > 1:
        print("  (várias peças: o resultado abaixo é do anúncio inteiro, não de cada peça)")
    if not c.get("pecas"):
        print("- Peça: não vinculada (o agente de criativos registra com 'metricas.py peca registrar' e 'anuncio --peca')")
    ultimo = max(ls, key=lambda l: l["data"])
    print(f"- Versões no 1º dia: {', '.join(c.get('versoes') or []) or 'não registradas'} · no último: "
          f"{', '.join(ctx(ultimo).get('versoes') or []) or 'não registradas'}")
    print(f"- Total: gasto {dinheiro(s['gasto'], m)} · CTR link {pct(d['ctr_link'], 2)} · CPC {dinheiro(d['cpc_link'], m)} · "
          f"{'conversas ' + inteiro(r['conversas']) + ' (' + str(r['fonte_conversas']) + ') · ' if c.get('canal') == 'x1' else 'páginas carregadas ' + inteiro(s['lp_views']) + ' · '}"
          f"compras {inteiro(r['compras_usadas'])} ({r['fonte_compras']}) · CPA {dinheiro(r['cpa'], m)} · receita líquida "
          f"{dinheiro(r['receita_liquida'], m)} · margem {dinheiro(r['margem'], m)}"
          + (f" · pendentes {r['pendentes']}" if r["pendentes"] else ""))
    print()
    cmd_diario(argparse.Namespace(item=aid, de=None, ate=None), mostrar_contexto=True)
    decs = [e for e in eventos_do_anuncio(oid, l0) if e["tipo"] == "decisao"]
    if decs:
        print("\n## Decisões")
        for e in decs:
            print(f"- {e['id']} ({e.get('data')}): {e.get('titulo')}" + (f" · motivo: {e['motivo']}" if e.get("motivo") else ""))
    return 0


def cmd_x1(a):
    oid = resolver_oferta(a.oferta)
    ls = linhas_meta(oid, a.de, a.ate, canal="x1")
    if not ls:
        print(f"{oid}: sem anúncios de X1 com métrica")
        return 1
    grupos, _ = unidades(ls, "anuncio")
    vs = vendas(oid)
    itens = []
    for (k, moeda), g in grupos.items():
        s, d, r = avaliar(oid, g, vs)
        itens.append((g[0], moeda, s, r, div(s["gasto"], r["conversas"]), div(r["compras_usadas"], r["conversas"])))
    tot_g = sum(i[2]["gasto"] or 0 for i in itens)
    tot_c = sum(i[3]["conversas"] or 0 for i in itens)
    tot_b = sum(i[3]["compras_usadas"] or 0 for i in itens)
    mc, mv = div(tot_g, tot_c), div(tot_b, tot_c)  # média ponderada da oferta (somando contagens, não média de taxas)
    print(f"# X1 · {oid}: conversa × compra confirmada\n")
    print(f"Conversa = {itens[0][3]['fonte_conversas'] or 'sem fonte'}. Compra = {itens[0][3]['fonte_compras']}. "
          f"Oferta inteira no período: {dinheiro(mc, itens[0][1])} por conversa, {pct(mv)} das conversas viram comprador "
          f"({inteiro(tot_b)} de {inteiro(tot_c)}).\n")
    linhas = []
    alerta = []
    for l, moeda, s, r, cc, conv in sorted(itens, key=lambda i: (i[4] is None, i[4])):
        flag = ""
        if cc is not None and mc and cc <= mc and (conv is None or (mv and conv <= mv * 0.6)) and (r["conversas"] or 0) >= 20:
            flag = "conversa barata, pouca compra"
            alerta.append(rotulo(l))
        linhas.append([rotulo(l), _fmt_periodo(s), dinheiro(s["gasto"], moeda), inteiro(r["conversas"]), dinheiro(cc, moeda),
                       inteiro(r["compras_usadas"]), pct(conv), dinheiro(r["cpa"], moeda), inteiro(r["pendentes"]), flag])
    print(tabela(["anúncio", "período", "gasto", "conversas", "custo/conversa", "compradores", "conversa→comprador",
                  "custo/comprador", "pendentes", ""], linhas))
    if alerta:
        print(f"\n{', '.join(alerta)}: atrai conversa e não fecha. Antes de culpar o anúncio, confira pendentes dentro da janela "
              "de confirmação (OXXO), a primeira mensagem do flow e o que o anúncio promete × o que a conversa entrega "
              "(aprendizado.py explicar e objecoes).")
    return 0


def cmd_funil(a):
    oid = resolver_oferta(a.oferta)
    ls = linhas_meta(oid, a.de, a.ate, canal="direct")
    if a.anuncio:
        ls = [l for l in ls if l["anuncio_id"] == achar_anuncio(a.anuncio)]
    if not ls:
        print(f"{oid}: sem anúncios Direct com métrica")
        return 1
    grupos, _ = unidades(ls, "anuncio")
    vs = vendas(oid)
    players = atuais("player_dia")
    print(f"# Funil Direct · {oid}: anúncio → página carregada → VSL → checkout → compra\n")
    for (k, moeda), g in grupos.items():
        s, d, r = avaliar(oid, g, vs)
        c = ctx(g[0])
        ds = set(l["data"] for l in g)
        pl = [p for p in players if p.get("oferta") == oid and p.get("data") in ds and (p.get("anuncio_id") in (None, k))]
        pl_ad = [p for p in pl if p.get("anuncio_id") == k]
        pl = pl_ad or pl
        print(f"## {rotulo(g[0])} → {c.get('destino') or '?'} · {_fmt_periodo(s)} · gasto {dinheiro(s['gasto'], moeda)}")
        etapas = [("impressões", s["impressoes"], None, None, "Meta"),
                  ("cliques no link", s["cliques_link"], s["impressoes"], "das impressões", "Meta"),
                  ("página carregada", s["lp_views"], s["cliques_link"], "dos cliques no link",
                   "Meta (visualização da página de destino)")]
        if c.get("destino") == "vsl":
            plays = sum(p.get("plays") or 0 for p in pl) if pl else None
            visitas = sum(p.get("visitas") or 0 for p in pl) if pl else None
            etapas.append(("deu play na VSL", plays, visitas, "das visitas contadas pelo player",
                           "player" + ("" if pl_ad else " (página inteira, não só deste anúncio)")))
        etapas += [("checkout iniciado", s["checkouts"], s["lp_views"], "das páginas carregadas", "Meta (pixel)"),
                   ("compra confirmada", r["compras_usadas"], s["checkouts"], "dos checkouts iniciados", r["fonte_compras"])]
        for nome, v, base, rot, fonte in etapas:
            print(f"- {nome}: {inteiro(v)}" + (f" = {pct(div(v, base))} {rot}" if base else "") + f" · fonte {fonte}"
                  + (" · SEM DADO" if v is None else ""))
        if c.get("destino") == "vsl" and pl:
            print("  VSL no player da página, por versão (base = quem deu play; marcos do histórico da oferta):")
            for vid in sorted({p.get("video") for p in pl}, key=str):
                pv = [p for p in pl if p.get("video") == vid]
                alc = {}
                for p in pv:
                    for seg, n in (p.get("alcance") or {}).items():
                        alc[int(seg)] = alc.get(int(seg), 0) + (n or 0)
                plays_v = sum(p.get("plays") or 0 for p in pv)
                ds_v = sorted(p["data"] for p in pv)
                print(f"  - {vid} ({ds_v[0]} a {ds_v[-1]}): {inteiro(plays_v)} plays de {inteiro(sum(p.get('visitas') or 0 for p in pv))} visitas · "
                      + ", ".join(f"chegaram a {mmss(sg)}: {inteiro(n)} = {pct(div(n, plays_v), 0)}" for sg, n in sorted(alc.items())))
            sem = sum(p.get("compras_sem_play") or 0 for p in pl)
            if sem:
                print(f"  {sem} compras sem play (contam no checkout, não na VSL)")
        quedas = [(nome, div(v, base)) for nome, v, base, _, _ in etapas[2:] if base and v is not None]
        verif = [nome for nome, v, _, _, _ in etapas if v is not None]
        falta = [nome for nome, v, _, _, _ in etapas if v is None]
        inc = incidentes(oid, g[0])
        for i in inc:
            print(f"  ⚠ {i['id']} {i['titulo']} ({i['de']} a {i['ate']}): esses dias não avaliam o anúncio")
        if quedas:
            pior = min(quedas, key=lambda q: q[1])
            print(f"  Menor passagem: {pior[0]} ({pct(pior[1])}). Verificável: {', '.join(verif)}."
                  + (f" Sem como verificar: {', '.join(falta)}." if falta else ""))
        print()
    print("Retenção do vídeo do anúncio (Meta) ≠ retenção da VSL (player) ≠ compra confirmada (checkout). "
          "Página carregada vem do evento da Meta; clique não é carregamento.")
    return 0


def cmd_reuso(a):
    tipo, k = _resolver_itens([a.item])[0]
    if tipo == "anuncio":
        ps = ctx(_ultima_meta(k) or {"anuncio_id": k}).get("pecas") or []
        if not ps:
            print(f"{a.item}: anúncio sem peça vinculada; não dá pra saber onde mais a peça rodou")
            return 1
        k = ps[0]
    pr = peca_reg(k) or {}
    print(f"# Onde a peça {k} rodou\n- Arquivo: `{pr.get('arquivo')}` · {resumo_leitura(pr.get('leitura'))}\n")
    por = {}
    for l in atuais("meta_dia"):
        c = ctx(l)
        if k in (c.get("pecas") or []) or (l.get("nivel") == "asset" and _peca_do_asset(l.get("asset")) == k):
            por.setdefault(l["anuncio_id"], []).append(l)
    linhas = []
    for aid, g in por.items():
        c = ctx(g[0])
        oid = c.get("oferta")
        s, d, r = avaliar(oid, g, vendas(oid))
        m = g[0].get("moeda")
        so_anuncio = len(c.get("pecas") or []) > 1 and g[0].get("nivel") != "asset"
        linhas.append([rotulo(g[0]), oid, c.get("mercado") or "—", g[0].get("conta_nome") or g[0].get("conta_id"), c.get("destino") or "—",
                       _fmt_periodo(s), dinheiro(s["gasto"], m), pct(d["ctr_link"], 2), inteiro(r["compras_usadas"]),
                       dinheiro(r["cpa"], m) if r["compras_usadas"] else "—",
                       "resultado do anúncio inteiro (várias peças)" if so_anuncio else ""])
    print(tabela(["anúncio", "oferta", "mercado", "conta", "destino", "período", "gasto", "CTR link", "compras", "CPA", ""], linhas))
    print("\nMoedas e mercados diferentes não se somam; compare dentro do mesmo destino e conta.")
    return 0


def cmd_abandono(a):
    aid = achar_anuncio(a.item)
    ls_hoje = linhas_meta(anuncios={aid})
    if not ls_hoje:
        print(f"{a.item}: sem métricas")
        return 1
    l0 = ls_hoje[0]
    oid = resolver_oferta(a.oferta) if a.oferta else ctx(l0).get("oferta")
    decs = [e for e in eventos_do_anuncio(oid, l0) if e["tipo"] == "decisao"]
    if not decs:
        print(f"{rotulo(l0)}: nenhuma decisão registrada no histórico de {oid} que cite este anúncio "
              "(aprendizado.py registrar --tipo decisao --anuncio ...)")
        return 1
    dec = decs[0]
    data_dec = dec.get("data")
    reg = dec.get("registrado") or ""
    momento = reg if reg[:10] == data_dec else f"{data_dec}T23:59:59+00:00"
    m = l0.get("moeda")
    print(f"# Por que paramos {rotulo(l0)}\n")
    print(f"- {dec['id']} ({data_dec}): {dec.get('titulo')}" + (f"\n- Motivo na época: {dec['motivo']}" if dec.get("motivo") else ""))
    ate_ = (date.fromisoformat(data_dec) - timedelta(days=1)).isoformat()
    de_ = min(l["data"] for l in ls_hoje)
    ant = linhas_meta(anuncios={aid}, de=de_, ate=ate_, ate_coleta=momento)
    hoj = linhas_meta(anuncios={aid}, de=de_, ate=ate_)
    if not ant:
        print("\nNão havia métrica coletada até a decisão (a base começou depois): só dá pra mostrar o que sabemos hoje.")
    va = [v for v in vendas(oid, de_, ate_, ate_coleta=momento) if v.get("anuncio_id") == aid]
    vh = [v for v in vendas(oid, de_, ate_) if v.get("anuncio_id") == aid]
    tem = tem_vendas_confirmadas(oid)
    sa, sh = somar(ant), somar(hoj)
    ra, rh = resultado(oid, sa, va, ofertas_vendas=tem), resultado(oid, sh, vh, ofertas_vendas=tem)
    print(f"\n## Mesmo período ({de_} a {ate_}): o que tínhamos na decisão × o que sabemos hoje\n")
    linhas = [["gasto", dinheiro(sa["gasto"], m), dinheiro(sh["gasto"], m)],
              ["cliques no link", inteiro(sa["cliques_link"]), inteiro(sh["cliques_link"])],
              ["conversas (Meta)" if ctx(l0).get("canal") == "x1" else "página carregada (Meta)",
               inteiro(sa["conversas"] if ctx(l0).get("canal") == "x1" else sa["lp_views"]),
               inteiro(sh["conversas"] if ctx(l0).get("canal") == "x1" else sh["lp_views"])],
              ["compras confirmadas" if tem else "compras", inteiro(ra["compras_usadas"]), inteiro(rh["compras_usadas"])],
              ["pendentes", inteiro(ra["pendentes"]), inteiro(rh["pendentes"])],
              ["reembolsos", inteiro(ra["reembolsados"]), inteiro(rh["reembolsados"])],
              ["CPA / custo por comprador", dinheiro(ra["cpa"], m), dinheiro(rh["cpa"], m)],
              ["receita líquida", dinheiro(ra["receita_liquida"], m), dinheiro(rh["receita_liquida"], m)]]
    print(tabela(["", f"até {momento[:16].replace('T', ' ')} (coleta da época)", "hoje"], linhas))
    revs = [r for r in revisoes("venda", lambda d: d.get("anuncio_id") == aid and de_ <= (d.get("data") or "") <= ate_)
            if r["coletado_em"] > momento]
    revs += [r for r in revisoes("meta_dia", lambda d: d.get("anuncio_id") == aid and de_ <= d["data"] <= ate_) if r["coletado_em"] > momento]
    novas = [v for v in vh if v["pedido"] not in {x["pedido"] for x in va}]
    print("\n## O que sabemos hoje que não sabíamos na época")
    if novas:
        print(f"- {len(novas)} vendas desse período entraram na base depois da decisão (" +
              ", ".join(sorted({f"{v.get('metodo') or '?'} {v.get('status')}" for v in novas})) + ")")
    if revs:
        print(f"- {len(revs)} revisões de dados desse período depois da decisão: " + "; ".join(
            f"{r['dados'].get('pedido') or r['dados'].get('data')}: " + ", ".join(f"{c} {v[0]}→{v[1]}" for c, v in list(r["mudou"].items())[:2])
            for r in revs[:4]))
    inc = [i for i in incidentes(oid, l0) if i["de"] and i["de"] <= ate_ and (i["ate"] or "9999") >= de_]
    for i in inc:
        print(f"- {i['id']}: {i['titulo']} ({i['de']} a {i['ate']}): parte do período rodou com erro; não avaliava o anúncio")
    try:
        import aprendizado
        cons = aprendizado.consolidado(oid)
    except Exception:
        cons = {}
    for alvo_id in dict.fromkeys([dec["id"], dec.get("ref")]):
        for rel in (cons.get(alvo_id) or {}).get("releituras", []):
            print(f"- releitura {rel.get('id')} ({rel.get('data')}) de {alvo_id}: {rel.get('leitura')}"
                  + (f" · por que a original parecia razoável: {rel['por_que_parecia_razoavel']}" if rel.get("por_que_parecia_razoavel") else ""))
    alvo = cfg(oid).get("cpa_alvo")
    if (sh["impressoes"] or 0) < 5000 or (alvo and (sh["gasto"] or 0) < 3 * alvo):
        print(f"- pouca entrega pra julgar: {inteiro(sh['impressoes'])} impressões, gasto {dinheiro(sh['gasto'], m)}")
    if not (novas or revs or inc):
        print("- nada novo: os números da decisão continuam valendo")
    depois = [l for l in ls_hoje if l["data"] > ate_]
    if depois:
        sd = somar(depois)
        rd = resultado(oid, sd, [v for v in vendas(oid) if v.get("anuncio_id") == aid and v.get("data", "") > ate_], ofertas_vendas=tem)
        print(f"- depois da decisão o anúncio rodou de novo: {_fmt_periodo(sd)}, gasto {dinheiro(sd['gasto'], m)}, "
              f"compras {inteiro(rd['compras_usadas'])}, CPA {dinheiro(rd['cpa'], m)} (versões: {', '.join(ctx(depois[0]).get('versoes') or []) or '—'})")
    return 0


def cmd_para_leitura(a):
    oid = resolver_oferta(a.oferta)
    ls = linhas_meta(oid, a.de, a.ate, destino=a.destino)
    if not ls:
        raise SystemExit("sem métricas no período")
    c = cfg(oid)
    grupos, _ = unidades(ls, "anuncio")
    vs = vendas(oid, a.de, a.ate)
    tem = tem_vendas_confirmadas(oid)
    itens = []
    for (k, moeda), g in grupos.items():
        s, d, r = avaliar(oid, g, vs)
        it = {"nivel": "anuncio", "id": k, "nome": g[0].get("anuncio_nome"), "campanha": g[0].get("campanha_nome"),
              "conjunto": g[0].get("conjunto_nome"), "criativo": ",".join(ctx(g[0]).get("pecas") or []) or None,
              "gasto": s["gasto"], "vendas": {"meta": s["compras"], "checkout": r["compradores"] if tem else None},
              "receita": {"checkout": r["receita_liquida"] if tem else None},
              "compradores_unicos": r["compradores"] if tem else None,
              "financeiro": {"receita_recebida": r["receita_bruta"], "ja_liquida": False, "taxas": r["taxas"],
                             "reembolsos": r["reembolsos"], "pendente": {"qtd": r["pendentes"], "valor": r["pendentes_valor"]}} if tem else None,
              "funil": {"cliques": s["cliques_link"], "visitas": s["lp_views"], "checkout_carregado": s["checkouts"],
                        "compra_aprovada": r["compradores"] if tem else s["compras"]}}
        if ctx(g[0]).get("canal") == "x1":
            it["entradas"] = {"conversas": r["conversas"], "fonte": (r["fonte_conversas"] or "").lower()}
            it["x1"] = {"conversas": r["conversas"], "pagamentos_confirmados": r["compradores"] if tem else None,
                        "pendentes": {"qtd": r["pendentes"], "valor": r["pendentes_valor"]}}
        else:
            it["entradas"] = {"visitas": s["lp_views"], "tipo": "sessao", "fonte": "meta (visualização da página de destino)"}
        itens.append(it)
    sem_anuncio = [v for v in vs if not v.get("anuncio_id") and v.get("status") == "aprovada"]
    saida = {"oferta": oid, "canal": c.get("canal"), "destino": a.destino or c.get("destino"), "mercado": c.get("mercado"),
             "periodo": {"inicio": a.de, "fim": a.ate},
             "moeda": SIMBOLO.get(c.get("moeda") or ls[0].get("moeda"), c.get("moeda") or ls[0].get("moeda")), "fuso": ls[0].get("fuso"),
             "economia": {"cpa_maximo": c.get("cpa_alvo"), "custo_variavel_por_venda": c.get("custo_variavel_por_venda")},
             "janela_confirmacao_h": (c.get("prazo_confirmacao_dias") or 0) * 24 or None,
             "cobertura": {"meta": "ok (metricas.py)", "checkout": "ok" if tem else "sem vendas importadas"},
             "vendas_sem_anuncio": {"compradores": len(sem_anuncio), "receita": sum(v.get("valor") or 0 for v in sem_anuncio),
                                    "origem": "venda sem vínculo com anúncio"} if sem_anuncio else None,
             "itens": itens, "gerado_por": "metricas.py para-leitura"}
    try:
        import oferta
        pasta = oferta.pasta(oid) / "13-resultados"
    except Exception:
        pasta = RAIZ / "ofertas" / oid / "13-resultados"
    pasta.mkdir(parents=True, exist_ok=True)
    arq = pasta / f"{a.de}_{a.ate}{'-' + a.destino if a.destino else ''}-metricas.json"
    if arq.exists() and not a.forcar:
        raise SystemExit(f"{arq} já existe: use --forcar pra regravar (nunca sobrescreve leitura sem pedir)")
    arq.write_text(json.dumps(saida, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"gravado {arq} · próximo: python ferramentas/trafego.py {arq} --salvar --registrar")
    return 0


# ---------------------------------------------------------------- CLI
def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dados")
    sp = p.add_subparsers(dest="cmd")

    s = sp.add_parser("acompanhar"); s.add_argument("oferta"); s.add_argument("--conta"); s.add_argument("--campanha", action="append")
    for x in ("padrao-nome", "mercado", "moeda", "fuso", "canal", "destino", "objetivo", "janela", "desde"):
        s.add_argument(f"--{x}")
    s.add_argument("--destino-campanha", action="append"); s.add_argument("--cpa-alvo", type=float)
    s.add_argument("--custo-variavel", type=float); s.add_argument("--dias-reconsulta", type=int)
    s.add_argument("--prazo-confirmacao-dias", type=int); s.set_defaults(f=cmd_acompanhar)

    s = sp.add_parser("importar-meta"); s.add_argument("arquivo")
    for x in ("conta", "moeda", "fuso", "janela", "coletado-em"):
        s.add_argument(f"--{x}")
    s.set_defaults(f=cmd_importar_meta)
    s = sp.add_parser("importar"); s.add_argument("tipo", choices=["leona", "utmify", "checkout", "player"]); s.add_argument("arquivo")
    s.add_argument("--oferta"); s.add_argument("--fonte"); s.add_argument("--coletado-em"); s.set_defaults(f=cmd_importar, fonte_tipo=None)
    s = sp.add_parser("sincronizar"); s.add_argument("--oferta"); s.add_argument("--desde"); s.add_argument("--ate")
    s.set_defaults(f=cmd_sincronizar)
    s = sp.add_parser("status"); s.add_argument("--oferta"); s.set_defaults(f=cmd_status)

    s = sp.add_parser("peca"); s.add_argument("acao", choices=["registrar", "ler", "ver"]); s.add_argument("id", nargs="?")
    s.add_argument("--arquivo"); s.add_argument("--sha"); s.add_argument("--oferta"); s.add_argument("--versao")
    s.add_argument("--meta-video-id", action="append"); s.add_argument("--image-hash", action="append")
    for x in ("primeiro-frame", "primeira-frase", "gancho", "cta", "por"):
        s.add_argument(f"--{x}")
    for x in ("produto-s", "demonstracao-s", "cta-s"):
        s.add_argument(f"--{x}", type=float)
    s.add_argument("--marco", action="append"); s.add_argument("--corrigir", action="store_true"); s.set_defaults(f=cmd_peca)
    s = sp.add_parser("anuncio"); s.add_argument("id"); s.add_argument("--peca", action="append"); s.add_argument("--destino")
    s.add_argument("--oferta"); s.add_argument("--dinamico", action="store_true"); s.add_argument("--tipo-midia")
    s.set_defaults(f=cmd_anuncio)

    def filtros(s):
        s.add_argument("--de"); s.add_argument("--ate"); s.add_argument("--conta"); s.add_argument("--pais")
        s.add_argument("--canal", choices=["x1", "direct"]); s.add_argument("--destino", choices=["x1", "tsl", "vsl"])
    s = sp.add_parser("contas"); s.add_argument("--oferta", required=True); s.set_defaults(f=cmd_contas)
    s = sp.add_parser("ranking"); s.add_argument("--oferta", required=True); filtros(s)
    s.add_argument("--criterio", default="auto", choices=["auto"] + list(ORDEM)); s.add_argument("--top", type=int, default=4)
    s.add_argument("--por", default="anuncio", choices=["anuncio", "peca"]); s.set_defaults(f=cmd_ranking)
    s = sp.add_parser("comparar"); s.add_argument("itens", nargs="+"); s.add_argument("--de"); s.add_argument("--ate")
    s.set_defaults(f=cmd_comparar)
    s = sp.add_parser("gancho"); s.add_argument("--oferta", required=True); s.add_argument("--de"); s.add_argument("--ate")
    s.add_argument("--por", default="anuncio", choices=["anuncio", "peca"]); s.set_defaults(f=cmd_gancho)
    s = sp.add_parser("diario"); s.add_argument("item"); s.add_argument("--de"); s.add_argument("--ate"); s.set_defaults(f=cmd_diario)
    s = sp.add_parser("historia"); s.add_argument("item"); s.set_defaults(f=cmd_historia)
    s = sp.add_parser("x1-conversas"); s.add_argument("--oferta", required=True); s.add_argument("--de"); s.add_argument("--ate")
    s.set_defaults(f=cmd_x1)
    s = sp.add_parser("funil"); s.add_argument("--oferta", required=True); s.add_argument("--anuncio"); s.add_argument("--de")
    s.add_argument("--ate"); s.set_defaults(f=cmd_funil)
    s = sp.add_parser("reuso"); s.add_argument("item"); s.set_defaults(f=cmd_reuso)
    s = sp.add_parser("abandono"); s.add_argument("item"); s.add_argument("--oferta"); s.set_defaults(f=cmd_abandono)
    s = sp.add_parser("para-leitura"); s.add_argument("--oferta", required=True); s.add_argument("--de", required=True)
    s.add_argument("--ate", required=True); s.add_argument("--destino", choices=["x1", "tsl", "vsl"])
    s.add_argument("--forcar", action="store_true"); s.set_defaults(f=cmd_para_leitura)

    a = p.parse_args(argv)
    if a.dados:
        dados._FORCADO = a.dados
        _CACHE.clear()
    if not getattr(a, "f", None):
        p.print_help()
        return 0
    return a.f(a) or 0


if __name__ == "__main__":
    sys.exit(main())
