#!/usr/bin/env python3
"""Estado e base de conhecimento do pesquisador-de-mercado (conhecimento/).

Tudo que o pesquisador sabe e onde parou fica no repositório, pra qualquer sessão (de preferência no
Claude Desktop, com o navegador integrado) retomar de onde a anterior parou.

Uso (na raiz do repositório):
  python ferramentas/pesquisa.py painel                       # resumo: VTurb, fontes novas, edição, pendências, rotinas
  python ferramentas/pesquisa.py rotinas                      # frequência, última execução, próxima, se está operacional
  python ferramentas/pesquisa.py agendada vturb --tarefa <id da tarefa no Claude Desktop> [--cron "7 */3 * * *"]
  python ferramentas/pesquisa.py execucao vturb inicio --origem agendador
  python ferramentas/pesquisa.py execucao vturb fim --origem agendador --nota "2 blocos do #184"
  python ferramentas/pesquisa.py execucao novidades falhou --origem agendador --nota "navegador fechado"

  python ferramentas/pesquisa.py vturb-importar inventario.json [--shorts 3569] [--playlists p.json] [--sem-transmissoes]
  python ferramentas/pesquisa.py vturb-proximo                # episódio e minuto de onde continuar
  python ferramentas/pesquisa.py vturb-bloco <yt_id> --de 0:00 --ate 12:30 --qualidade boa --texto legenda-auto [--nota "..."]
  python ferramentas/pesquisa.py vturb-lacuna <yt_id> --de 40:00 --ate 42:10 --motivo "áudio cortado"
  python ferramentas/pesquisa.py vturb-data <yt_id> [<yt_id> ...] --data 2026-10-21   # data de publicação (janela de 6 meses)
  python ferramentas/pesquisa.py vturb-concluir <yt_id> --ligacoes "min 15 x min 80: ..." --notas "marketing/x.md; ..."
  python ferramentas/pesquisa.py vturb-status <yt_id> bloqueado|pendente [--motivo "..."]
  python ferramentas/pesquisa.py vturb-cobertura [--episodio <yt_id>]

  python ferramentas/pesquisa.py fonte-nova <id> --nome "..." --url ... --area marketing|edicao --mercado BR \
        --especialidade "..." --descoberta "..." --justificativa "<conteúdo concreto + link>" [--modo continua|pontual] [--pendente-confirmar]
  python ferramentas/pesquisa.py fontes [--desde 7] [--area edicao]
  python ferramentas/pesquisa.py visto <fonte> <item>         # já processado? (sai 0 = novo, 1 = já visto)
  python ferramentas/pesquisa.py cursor <fonte> <item> [--titulo "..."] [--rotina novidades]

  python ferramentas/pesquisa.py nota-nova --area edicao --titulo "..." --tarefas "mostrar ficha no celular; mockup de pdf"
  python ferramentas/pesquisa.py buscar "mostrar ficha no celular" [--area edicao]
  python ferramentas/pesquisa.py novidades [--desde 7]       # notas criadas ou atualizadas no período

  python ferramentas/pesquisa.py termos [--extras 6]   # termos da execução, cada um com o link de busca de TODAS as plataformas
  python ferramentas/pesquisa.py termo-usado "claude motion" --plataforma x --achados 30 --novos 4
  python ferramentas/pesquisa.py termo-novo "claude edita meus vídeos" --grupo pt --origem "título de vídeo achado"
  python ferramentas/pesquisa.py referencia --url ... --titulo ... --autor ... --plataforma youtube --porte pequeno \
        --idioma pt --termo "..." --tarefas "..." [--efeito "..." --segundo "0:12" --examinada --nota edicao-de-video/x.md]
  python ferramentas/pesquisa.py referencias [--buscar "legenda"] [--desde 7] [--a-examinar]

  python ferramentas/pesquisa.py navegador --fonte x:franklimgui --etapa "ler thread" --usado claude-desktop \
        --resultado ok|falhou|pendente [--bloqueio "..."] [--alternativa "..."]
  python ferramentas/pesquisa.py alerta <chave> --texto "..." [--canal ...]   # não repete alerta já enviado
  python ferramentas/pesquisa.py pendencia "..." [--fonte ...] | --resolver <n>
"""
import argparse
import json
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
AGENTE = "pesquisador-de-mercado"

try:
    sys.path.insert(0, str(RAIZ / "escritorio"))
    from evento import registrar as _registrar_evento  # noqa: E402
except Exception:  # pragma: no cover
    _registrar_evento = None

ROTINAS_PADRAO = {
    "vturb": "Acervo VTurb",
    "novidades": "Novidades das fontes acompanhadas",
    "edicao": "Inteligência de edição de vídeo",
    "descoberta": "Descoberta de novos players e fontes",
}

# sinônimos pra achar nota pela tarefa, em PT, ES e EN
SINONIMOS = [
    {"celular", "telefone", "smartphone", "phone", "iphone", "android", "mobile", "tela", "device", "aparelho", "tablet", "ipad"},
    {"ficha", "fichas", "pdf", "documento", "apostila", "molde", "moldes", "pagina", "paginas", "ebook", "atlas", "guia", "kit", "produto"},
    {"mostrar", "mostra", "exibir", "apresentar", "demonstrar", "demonstracao", "demo", "mockup", "show", "mostrando"},
    {"legenda", "legendas", "caption", "captions", "subtitle", "subtitles", "subtitulo", "subtitulos", "karaoke"},
    {"sincronizada", "sincronizar", "sincronia", "sync", "sincronizado", "timing", "tempo"},
    {"destaque", "destacar", "highlight", "realce", "palavra", "word"},
    {"corte", "cortes", "cut", "cuts", "recorte", "pausa", "pausas", "silencio"},
    {"zoom", "zooms", "aproximar", "camera", "push"},
    {"transicao", "transicoes", "transition", "transitions"},
    {"sfx", "som", "sons", "efeito", "efeitos", "sound", "audio"},
    {"gancho", "ganchos", "hook", "hooks", "abertura", "inicio"},
    {"fundo", "background", "recortar", "cutout", "remover", "atras", "behind"},
    {"render", "renderizar", "renderizacao", "exportar", "preview", "previa"},
    {"whatsapp", "x1", "conversa", "conversas", "zap"},
    {"pagamento", "pagamentos", "pix", "pagar", "checkout", "conversao"},
    {"criativo", "criativos", "anuncio", "anuncios", "ad", "ads", "video", "videos"},
    {"vsl", "carta", "videocarta"},
    {"publico", "avatar", "persona", "gps", "pesquisa"},
    {"escala", "escalar", "scale", "orcamento"},
]
PARADAS = {"de", "da", "do", "das", "dos", "a", "o", "as", "os", "e", "em", "no", "na", "nos", "nas", "um", "uma",
           "pra", "para", "por", "com", "que", "se", "the", "of", "to", "in", "and", "como", "fazer", "sobre", "ja"}


# ---------------------------------------------------------------- utilidades

def raiz_conhecimento():
    return RAIZ / "conhecimento"


def fuso():
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(ler_json(raiz_conhecimento() / "rotinas.json", {}).get("fuso") or "America/Sao_Paulo")
    except Exception:  # pragma: no cover
        return None


def agora():
    f = fuso()
    return datetime.now(f) if f else datetime.now().astimezone()


def janela_meses():
    return int(ler_json(raiz_conhecimento() / "rotinas.json", {}).get("janela_meses") or 6)


def corte_da_janela(momento=None):
    """Data mais antiga que ainda vale (hoje menos N meses). Antes disso o conteúdo está desatualizado."""
    hoje = (momento or agora()).date()
    m = hoje.month - janela_meses()
    ano = hoje.year + (m - 1) // 12
    mes = (m - 1) % 12 + 1
    dia = min(hoje.day, [31, 29 if ano % 4 == 0 and (ano % 100 or ano % 400 == 0) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mes - 1])
    return hoje.replace(year=ano, month=mes, day=dia)


def data_normal(txt):
    """'20261103', '2026-11-03', '2026-11-03T10:00' → '2026-11-03'; vazio ou inválido → ''."""
    t = str(txt or "").strip()
    if re.fullmatch(r"\d{8}", t):
        t = f"{t[:4]}-{t[4:6]}-{t[6:]}"
    m = re.match(r"(\d{4}-\d{2}-\d{2})", t)
    if not m:
        return ""
    try:
        datetime.fromisoformat(m.group(1))
    except ValueError:
        return ""
    return m.group(1)


def na_janela(data, momento=None):
    """True dentro dos últimos N meses, False se mais antigo, None se a data não é conhecida."""
    d = data_normal(data)
    if not d:
        return None
    return datetime.fromisoformat(d).date() >= corte_da_janela(momento)


def _campo_cron(txt, menor, maior):
    valores = set()
    for parte in txt.split(","):
        passo = 1
        if "/" in parte:
            parte, passo = parte.split("/")
            passo = int(passo)
        if parte == "*":
            ini, fim = menor, maior
        elif "-" in parte:
            ini, fim = (int(x) for x in parte.split("-"))
        else:
            ini = fim = int(parte)
        valores |= set(range(ini, fim + 1, passo))
    return valores


def proxima_do_cron(expr, depois):
    """Próximo horário (no fuso de `depois`) que bate com um cron de 5 campos."""
    mi, ho, dm, me, ds = expr.split()
    mins, horas = _campo_cron(mi, 0, 59), _campo_cron(ho, 0, 23)
    dias, meses = _campo_cron(dm, 1, 31), _campo_cron(me, 1, 12)
    semana = {d % 7 for d in _campo_cron(ds, 0, 7)}
    t = depois.replace(second=0, microsecond=0) + timedelta(minutes=1)
    for _ in range(60 * 24 * 370):
        dow = (t.weekday() + 1) % 7
        dia_ok = (t.day in dias if dm != "*" else True) and (dow in semana if ds != "*" else True)
        if dm != "*" and ds != "*":
            dia_ok = t.day in dias or dow in semana
        if t.month in meses and dia_ok and t.hour in horas and t.minute in mins:
            return t
        t += timedelta(minutes=1)
    return None


def agora_iso():
    return agora().isoformat(timespec="seconds")


def ler_json(caminho, padrao):
    p = Path(caminho)
    if not p.exists():
        return padrao
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return padrao


def gravar_json(caminho, dados):
    p = Path(caminho)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def ler_jsonl(caminho):
    p = Path(caminho)
    if not p.exists():
        return []
    saida = []
    for linha in p.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha:
            try:
                saida.append(json.loads(linha))
            except json.JSONDecodeError:
                continue
    return saida


def anexar_jsonl(caminho, obj):
    p = Path(caminho)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


def evento(tipo, msg):
    if _registrar_evento and RAIZ == Path(__file__).resolve().parent.parent:
        try:
            _registrar_evento(AGENTE, tipo, msg)
        except Exception:
            pass


def sem_acento(txt):
    return "".join(c for c in unicodedata.normalize("NFD", str(txt).lower()) if unicodedata.category(c) != "Mn")


def tokens(txt):
    return [t for t in re.findall(r"[a-z0-9]+", sem_acento(txt)) if t not in PARADAS and len(t) > 1]


def expandir(tok):
    grupo = {tok}
    for g in SINONIMOS:
        if tok in g:
            grupo |= g
    return grupo


def para_segundos(txt):
    if txt is None:
        return None
    if isinstance(txt, (int, float)):
        return int(txt)
    partes = [int(p) for p in str(txt).strip().split(":")]
    s = 0
    for p in partes:
        s = s * 60 + p
    return s


def hms(seg):
    seg = int(seg or 0)
    h, r = divmod(seg, 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def _quando(txt):
    try:
        d = datetime.fromisoformat(str(txt))
        return d if d.tzinfo else d.astimezone()
    except Exception:
        return None


# ---------------------------------------------------------------- caminhos

def P():
    c = raiz_conhecimento()
    return {
        "rotinas": c / "rotinas.json",
        "fontes": c / "fontes.json",
        "inventario": c / "vturb" / "inventario.json",
        "cursores": c / "estado" / "cursores.json",
        "execucoes": c / "estado" / "execucoes.jsonl",
        "navegador": c / "estado" / "navegador.jsonl",
        "alertas": c / "estado" / "alertas.jsonl",
        "pendencias": c / "estado" / "pendencias.json",
        "painel_md": c / "PAINEL.md",
        "painel_json": c / "painel.json",
        "cobertura_md": c / "vturb" / "COBERTURA.md",
    }


# ---------------------------------------------------------------- rotinas e execuções

def carregar_rotinas():
    cfg = ler_json(P()["rotinas"], {})
    rot = cfg.get("rotinas") or {}
    for k, nome in ROTINAS_PADRAO.items():
        rot.setdefault(k, {"nome": nome, "frequencia_horas": None, "ativa": True})
    return cfg, rot


def estado_rotinas(momento=None):
    momento = momento or agora()
    _, rot = carregar_rotinas()
    execs = ler_jsonl(P()["execucoes"])
    saida = {}
    for k, r in rot.items():
        minhas = [e for e in execs if e.get("rotina") == k]
        fins = [e for e in minhas if e.get("evento") == "fim"]
        ultima_ok = fins[-1] if fins else None
        pelo_agendador = [e for e in fins if e.get("origem") == "agendador"]
        ultima_falha = next((e for e in reversed(minhas) if e.get("evento") == "falhou"), None)
        em_andamento = bool(minhas) and minhas[-1].get("evento") == "inicio"
        freq = r.get("frequencia_horas")
        proxima = ""
        if r.get("cron") and r.get("ativa", True):
            prox = proxima_do_cron(r["cron"], momento)
            proxima = prox.isoformat(timespec="minutes") if prox else ""
        elif freq and ultima_ok and _quando(ultima_ok["t"]):
            proxima = (_quando(ultima_ok["t"]) + timedelta(hours=float(freq))).isoformat(timespec="minutes")
        if not r.get("ativa", True):
            situacao = "desligada"
        elif pelo_agendador:
            situacao = "operacional"
        elif r.get("agendada_em"):
            situacao = "agendada, esperando a primeira execução disparada pelo agendador"
        else:
            situacao = "não agendada"
        saida[k] = {
            "nome": r.get("nome", k),
            "frequencia": r.get("frequencia_texto") or (f"a cada {freq} h" if freq else ""),
            "onde_roda": r.get("onde_roda", ""),
            "ultima_ok": ultima_ok["t"] if ultima_ok else "",
            "ultima_ok_origem": ultima_ok.get("origem", "") if ultima_ok else "",
            "ultima_falha": (ultima_falha or {}).get("t", ""),
            "ultima_falha_nota": (ultima_falha or {}).get("nota", ""),
            "em_andamento": em_andamento,
            "proxima": proxima if r.get("agendada_em") else "",
            "prevista_pelo_cron": proxima,
            "agendada_em": r.get("agendada_em", ""),
            "situacao": situacao,
        }
    return saida


def cmd_execucao(a):
    if a.rotina not in carregar_rotinas()[1]:
        sys.exit(f"rotina desconhecida: {a.rotina} (use {', '.join(ROTINAS_PADRAO)})")
    ev = {"t": agora_iso(), "rotina": a.rotina, "evento": a.evento, "origem": a.origem}
    if a.nota:
        ev["nota"] = a.nota[:300]
    anexar_jsonl(P()["execucoes"], ev)
    nome = carregar_rotinas()[1][a.rotina].get("nome", a.rotina)
    tipo = {"inicio": "inicio", "fim": "fim", "falhou": "erro"}[a.evento]
    evento(tipo, f"{nome}: {a.nota or a.evento}"[:200])
    gerar_painel()
    print(f"{a.rotina} {a.evento} ({a.origem}) registrado")


def cmd_agendada(a):
    """Registra que a rotina foi agendada no Claude Desktop (id da tarefa agendada e o cron usado)."""
    cfg, rot = carregar_rotinas()
    if a.rotina not in rot:
        sys.exit(f"rotina desconhecida: {a.rotina}")
    r = cfg.setdefault("rotinas", rot)[a.rotina]
    if a.desfazer:
        for k in ("agendada_em", "tarefa_agendada", "agendador"):
            r.pop(k, None)
    else:
        r["agendada_em"] = agora_iso()
        r["agendador"] = a.agendador
        if a.tarefa:
            r["tarefa_agendada"] = a.tarefa
        if a.cron:
            r["cron"] = a.cron
    gravar_json(P()["rotinas"], cfg)
    gerar_painel()
    print(f"{a.rotina}: {'agendamento removido' if a.desfazer else 'agendada em ' + a.agendador}")


def cmd_rotinas(a):
    for k, r in estado_rotinas().items():
        print(f"- {r['nome']} [{k}]: {r['frequencia']} | {r['situacao']}")
        print(f"    última ok: {r['ultima_ok'] or 'nunca'} {('(' + r['ultima_ok_origem'] + ')') if r['ultima_ok_origem'] else ''}"
              + (f" | próxima: {r['proxima']}" if r['proxima'] else f" | ainda não agendada (pelo cron seria {r['prevista_pelo_cron'] or '-'})") + (" | rodando agora" if r["em_andamento"] else ""))
        if r["ultima_falha"]:
            print(f"    última falha: {r['ultima_falha']} {r['ultima_falha_nota']}")


# ---------------------------------------------------------------- VTurb

PARTE_RE = re.compile(r"\b(?:parte|part|pt\.?|ep\.?)\s*(\d+)\b|\((\d+)\s*/\s*\d+\)|\b(\d+)\s*/\s*\d+\b", re.I)
NUM_RE = re.compile(r"#\s*(\d{1,4})\b")


def _convidado(titulo):
    partes = [p.strip() for p in re.split(r"\s[|\-–]\s", titulo) if p.strip()]
    cand = [p for p in partes[1:] if not NUM_RE.search(p) and not re.search(r"segredos da escala|vturb|podcast", p, re.I)]
    return cand[-1] if cand else ""


def carregar_inventario():
    return ler_json(P()["inventario"], {"canal": "https://www.youtube.com/@vturb", "episodios": {}, "playlists": [],
                                         "shorts": None, "aba_transmissoes": None, "atualizado": ""})


def importar_vturb(itens, shorts=None, playlists=None, sem_transmissoes=False):
    inv = carregar_inventario()
    eps = inv["episodios"]
    novos = 0
    for it in itens:
        vid = it.get("id")
        if not vid:
            continue
        titulo = it.get("title") or it.get("titulo") or ""
        dur = it.get("duration") or it.get("duracao_s")
        data = data_normal(it.get("upload_date") or it.get("data") or it.get("timestamp_data") or "")
        if vid in eps:  # dedup por id do YouTube: só completa o que faltava
            e = eps[vid]
            e["titulo"] = e.get("titulo") or titulo
            e["duracao_s"] = e.get("duracao_s") or (int(dur) if dur else None)
            e["data"] = e.get("data") or data
            continue
        novos += 1
        num = NUM_RE.search(titulo)
        parte = PARTE_RE.search(titulo)
        eps[vid] = {
            "titulo": titulo,
            "numero": int(num.group(1)) if num else None,
            "convidado": it.get("convidado") or _convidado(titulo),
            "data": data,
            "link": f"https://www.youtube.com/watch?v={vid}",
            "duracao_s": int(dur) if dur else None,
            "tipo": "parte" if parte else "episodio",
            "parte": int(next(g for g in parte.groups() if g)) if parte else None,
            "relacionados": [],
            "status": "pendente",
            "blocos": [],
            "lacunas": [],
            "retomar_em": 0,
            "ordem": it.get("ordem"),
        }
    # episódios em várias partes e cortes: mesmo número de episódio ou mesmo convidado
    por_num = {}
    for vid, e in eps.items():
        if e.get("numero"):
            por_num.setdefault(e["numero"], []).append(vid)
    for num, vids in por_num.items():
        if len(vids) > 1:
            for v in vids:
                eps[v]["relacionados"] = sorted(set(eps[v].get("relacionados", [])) | (set(vids) - {v}))
                if eps[v]["tipo"] == "episodio":
                    eps[v]["tipo"] = "parte"
    if shorts is not None:
        inv["shorts"] = shorts
    if playlists is not None:
        inv["playlists"] = playlists
    if sem_transmissoes:
        inv["aba_transmissoes"] = False
    inv["atualizado"] = agora_iso()
    gravar_json(P()["inventario"], inv)
    return novos, len(eps)


def cmd_vturb_importar(a):
    itens = ler_json(a.arquivo, [])
    if isinstance(itens, dict):
        itens = itens.get("entries") or itens.get("episodios") or []
    playlists = ler_json(a.playlists, None) if a.playlists else None
    novos, total = importar_vturb(itens, a.shorts, playlists, a.sem_transmissoes)
    gerar_painel()
    print(f"{novos} novos, {total} no inventário (repetidos pelo id do YouTube foram ignorados)")


def _intervalos_unidos(blocos):
    iv = sorted((b["de"], b["ate"]) for b in blocos)
    unidos = []
    for de, ate in iv:
        if unidos and de <= unidos[-1][1]:
            unidos[-1][1] = max(unidos[-1][1], ate)
        else:
            unidos.append([de, ate])
    return unidos


def cobertura_episodio(e):
    dur = e.get("duracao_s") or 0
    analisado = sum(b - a for a, b in _intervalos_unidos(e.get("blocos", [])))
    inacessivel = sum(b - a for a, b in _intervalos_unidos(e.get("lacunas", [])))
    qual = {}
    for b in e.get("blocos", []):
        qual[b.get("qualidade", "?")] = qual.get(b.get("qualidade", "?"), 0) + (b["ate"] - b["de"])
    # buracos: trechos nem analisados nem registrados como inacessíveis
    feitos = _intervalos_unidos(e.get("blocos", []) + e.get("lacunas", []))
    buracos, cursor = [], 0
    for de, ate in feitos:
        if de > cursor:
            buracos.append([cursor, de])
        cursor = max(cursor, ate)
    if dur and cursor < dur:
        buracos.append([cursor, dur])
    return {"duracao_s": dur, "analisado_s": analisado, "inacessivel_s": inacessivel,
            "pct": round(100 * analisado / dur, 1) if dur else 0.0, "qualidade_s": qual, "nao_visto": buracos}


def proximo_episodio(inv=None):
    """Próximo episódio a estudar, só entre os publicados nos últimos N meses (o mais antigo está desatualizado).
    Termina o que está em andamento antes de abrir outro; entre os pendentes, do mais novo pro mais antigo."""
    inv = inv or carregar_inventario()
    eps = inv["episodios"]
    vale = {k: e for k, e in eps.items() if na_janela(e.get("data")) and e.get("tipo") != "corte"}
    andamento = [(k, e) for k, e in vale.items() if e["status"] == "revisao_final"]
    andamento += [(k, e) for k, e in vale.items() if e["status"] == "em_andamento"]
    if andamento:
        return andamento[0]
    pend = [(k, e) for k, e in vale.items() if e["status"] == "pendente"]
    pend.sort(key=lambda kv: kv[1]["data"], reverse=True)
    return pend[0] if pend else (None, None)


def cmd_vturb_proximo(a):
    inv = carregar_inventario()
    vid, e = proximo_episodio(inv)
    if not vid:
        sem_data = [k for k, x in inv["episodios"].items() if na_janela(x.get("data")) is None]
        if sem_data:
            print(f"{len(sem_data)} episódios sem data de publicação: confirme as datas antes de estudar "
                  f"(vídeos com mais de {janela_meses()} meses estão desatualizados e ficam de fora). "
                  "Use 'pesquisa.py vturb-data <id> AAAA-MM-DD' ou reimporte com upload_date.")
        else:
            print(f"nenhum episódio pendente publicado nos últimos {janela_meses()} meses (desde {corte_da_janela()})")
        return
    if e["status"] == "revisao_final":
        print(f"{vid} | {e['titulo']} | coberto inteiro: falta a passada final (ligar trechos distantes) e vturb-concluir")
        return
    print(f"{vid} | {e['titulo']} | {hms(e.get('duracao_s'))} | status {e['status']} | continuar em {hms(e.get('retomar_em'))}")
    print(e["link"] + (f"&t={int(e.get('retomar_em') or 0)}s" if e.get("retomar_em") else ""))


def _ep(inv, vid):
    if vid not in inv["episodios"]:
        sys.exit(f"episódio {vid} não está no inventário (rode vturb-importar antes)")
    return inv["episodios"][vid]


def cmd_vturb_bloco(a):
    inv = carregar_inventario()
    e = _ep(inv, a.id)
    de, ate = para_segundos(a.de), para_segundos(a.ate)
    if ate <= de:
        sys.exit("--ate tem que ser depois de --de")
    if any(b["de"] == de and b["ate"] == ate for b in e["blocos"]):
        print("bloco já registrado (nada mudou)")
        return
    e["blocos"].append({"de": de, "ate": ate, "qualidade": a.qualidade, "texto": a.texto, "nota": a.nota or "", "t": agora_iso()})
    e["retomar_em"] = max(e.get("retomar_em") or 0, ate)
    dur = e.get("duracao_s") or 0
    e["status"] = "revisao_final" if dur and not cobertura_episodio(e)["nao_visto"] else "em_andamento"
    gravar_json(P()["inventario"], inv)
    gerar_painel()
    c = cobertura_episodio(e)
    print(f"{a.id}: {hms(de)}-{hms(ate)} registrado; analisado {c['pct']}%; continuar em {hms(e['retomar_em'])}; status {e['status']}")


def cmd_vturb_lacuna(a):
    inv = carregar_inventario()
    e = _ep(inv, a.id)
    de, ate = para_segundos(a.de), para_segundos(a.ate)
    e["lacunas"].append({"de": de, "ate": ate, "motivo": a.motivo, "t": agora_iso()})
    e["retomar_em"] = max(e.get("retomar_em") or 0, ate)
    if e.get("duracao_s") and not cobertura_episodio(e)["nao_visto"]:
        e["status"] = "revisao_final"
    gravar_json(P()["inventario"], inv)
    gerar_painel()
    print(f"{a.id}: trecho inacessível {hms(de)}-{hms(ate)} registrado ({a.motivo})")


def cmd_vturb_data(a):
    inv = carregar_inventario()
    d = data_normal(a.data)
    if not d:
        sys.exit("data inválida: use AAAA-MM-DD")
    for vid in a.ids:
        _ep(inv, vid)["data"] = d
    gravar_json(P()["inventario"], inv)
    gerar_painel()
    situacao = "dentro da janela" if na_janela(d) else f"fora da janela de {janela_meses()} meses (desatualizado, não entra na fila)"
    print(f"{len(a.ids)} episódio(s) com data {d}: {situacao}")


def cmd_vturb_concluir(a):
    """Fecha o episódio: só depois de cobrir a duração inteira e da passada final que liga trechos distantes."""
    inv = carregar_inventario()
    e = _ep(inv, a.id)
    c = cobertura_episodio(e)
    if c["nao_visto"]:
        faltam = ", ".join(f"{hms(x)}-{hms(y)}" for x, y in c["nao_visto"])
        sys.exit(f"{a.id} ainda tem trecho não visto: {faltam}. Estude ou registre como lacuna antes de concluir.")
    if not a.ligacoes.strip():
        sys.exit("--ligacoes é obrigatório: o que um trecho muda em outro distante (ex.: 'min 15 promessa x min 80 condição') ou 'nenhuma ligação relevante'")
    if not a.notas.strip():
        sys.exit("--notas é obrigatório: as notas de conhecimento/ que saíram do episódio (ou 'nenhuma: só opinião sem aplicação')")
    e["status"] = "concluido"
    e["ligacoes"] = a.ligacoes
    e["notas"] = [n.strip() for n in a.notas.split(";") if n.strip()]
    e["concluido_em"] = agora_iso()
    gravar_json(P()["inventario"], inv)
    evento("fim", f"VTurb: episódio {e.get('numero') or a.id} estudado inteiro")
    gerar_painel()
    print(f"{a.id}: concluído ({c['pct']}% analisado, {hms(c['inacessivel_s'])} inacessível)")


def cmd_vturb_status(a):
    inv = carregar_inventario()
    e = _ep(inv, a.id)
    e["status"] = a.status
    if a.motivo:
        e["motivo_status"] = a.motivo
    gravar_json(P()["inventario"], inv)
    gerar_painel()
    print(f"{a.id}: {a.status}")


def resumo_vturb(inv=None):
    """Cobertura medida só sobre o que está na janela (publicado nos últimos N meses)."""
    inv = inv or carregar_inventario()
    todos = inv["episodios"]
    eps = {k: e for k, e in todos.items() if na_janela(e.get("data"))}
    total_s = sum(e.get("duracao_s") or 0 for e in eps.values())
    tot = {"analisado_s": 0, "inacessivel_s": 0, "qualidade_s": {}}
    por_status = {}
    for e in eps.values():
        por_status[e["status"]] = por_status.get(e["status"], 0) + 1
        c = cobertura_episodio(e)
        tot["analisado_s"] += c["analisado_s"]
        tot["inacessivel_s"] += c["inacessivel_s"]
        for q, s in c["qualidade_s"].items():
            tot["qualidade_s"][q] = tot["qualidade_s"].get(q, 0) + s
    vid, prox = proximo_episodio(inv)
    return {
        "janela_meses": janela_meses(), "desde": corte_da_janela().isoformat(),
        "episodios": len(eps), "horas_total": round(total_s / 3600, 1),
        "horas_analisadas": round(tot["analisado_s"] / 3600, 2),
        "pct": round(100 * tot["analisado_s"] / total_s, 2) if total_s else 0.0,
        "horas_inacessiveis": round(tot["inacessivel_s"] / 3600, 2),
        "qualidade_horas": {q: round(s / 3600, 2) for q, s in tot["qualidade_s"].items()},
        "por_status": por_status,
        "no_inventario": len(todos),
        "desatualizados": sum(1 for e in todos.values() if na_janela(e.get("data")) is False),
        "sem_data": sum(1 for e in todos.values() if na_janela(e.get("data")) is None),
        "shorts": inv.get("shorts"), "playlists": len(inv.get("playlists") or []),
        "aba_transmissoes": inv.get("aba_transmissoes"),
        "proximo": {"id": vid, "titulo": prox["titulo"], "retomar_em": hms(prox.get("retomar_em"))} if vid else None,
    }


def escrever_cobertura():
    inv = carregar_inventario()
    r = resumo_vturb(inv)
    linhas = [
        "# Cobertura do acervo VTurb", "",
        "Gerado por `python ferramentas/pesquisa.py vturb-cobertura`. Não edite à mão.", "",
        f"- Canal: {inv.get('canal')}",
        f"- Janela: só conteúdo publicado nos últimos {r['janela_meses']} meses (desde {r['desde']}); o mais antigo está desatualizado",
        f"- Vídeos longos no inventário: {r['no_inventario']}; na janela: {r['episodios']} ({r['horas_total']} h); "
        f"desatualizados: {r['desatualizados']}; sem data confirmada: {r['sem_data']}",
        f"- Shorts (cortes, fora da fila de estudo): {r['shorts'] if r['shorts'] is not None else 'não contado'}",
        f"- Playlists: {r['playlists']} | Aba de transmissões: {'não existe no canal' if r['aba_transmissoes'] is False else 'a verificar'}",
        "", "## Separado", "",
        f"- **Cobertura** (tempo analisado ÷ tempo total): {r['horas_analisadas']} h de {r['horas_total']} h = {r['pct']}%",
        f"- **Qualidade do texto usado** (horas): {r['qualidade_horas'] or 'nada analisado ainda'}",
        f"- **Lacunas** (minutos inacessíveis registrados): {r['horas_inacessiveis']} h",
        f"- Episódios por status: {r['por_status']}",
        f"- Próximo: {r['proximo']['id'] + ' | ' + r['proximo']['titulo'] + ' | continuar em ' + r['proximo']['retomar_em'] if r['proximo'] else 'nenhum'}",
        "", "## Episódios com estudo começado", "",
        "| Episódio | Duração | Analisado | Inacessível | Ainda não visto | Status |", "|---|---|---|---|---|---|",
    ]
    for vid, e in inv["episodios"].items():
        if not e["blocos"] and not e["lacunas"]:
            continue
        c = cobertura_episodio(e)
        nv = ", ".join(f"{hms(x)}-{hms(y)}" for x, y in c["nao_visto"]) or "nada"
        linhas.append(f"| [{e['titulo'][:60]}]({e['link']}) | {hms(c['duracao_s'])} | {c['pct']}% | {hms(c['inacessivel_s'])} | {nv} | {e['status']} |")
    P()["cobertura_md"].parent.mkdir(parents=True, exist_ok=True)
    P()["cobertura_md"].write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return r


def cmd_vturb_cobertura(a):
    if a.episodio:
        e = _ep(carregar_inventario(), a.episodio)
        c = cobertura_episodio(e)
        print(json.dumps({"titulo": e["titulo"], **c, "lacunas": e["lacunas"], "retomar_em": hms(e.get("retomar_em"))},
                         ensure_ascii=False, indent=2))
        return
    r = escrever_cobertura()
    print(f"Janela: últimos {r['janela_meses']} meses (desde {r['desde']}). {r['no_inventario']} vídeos no inventário: "
          f"{r['episodios']} na janela, {r['desatualizados']} desatualizados, {r['sem_data']} sem data confirmada")
    print(f"VTurb: {r['horas_analisadas']} h de {r['horas_total']} h ({r['pct']}%) em {r['episodios']} vídeos longos da janela; "
          f"qualidade {r['qualidade_horas'] or '-'}; inacessível {r['horas_inacessiveis']} h; status {r['por_status']}")
    if r["proximo"]:
        print(f"próximo: {r['proximo']['id']} {r['proximo']['titulo']} (continuar em {r['proximo']['retomar_em']})")


# ---------------------------------------------------------------- fontes e cursores

def carregar_fontes():
    return ler_json(P()["fontes"], {})


def cmd_fonte_nova(a):
    fontes = carregar_fontes()
    if a.id in fontes:
        f = fontes[a.id]
        for campo in ("nome", "url", "mercado", "especialidade", "modo", "area"):
            v = getattr(a, campo, None)
            if v:
                f[campo] = v
        if a.justificativa:
            f.setdefault("conteudos_que_justificam", []).append(a.justificativa)
        print(f"fonte {a.id} já existia: atualizada (sem duplicar)")
    else:
        if not a.justificativa:
            sys.exit("--justificativa é obrigatória: o conteúdo concreto (com link) que justifica estudar essa fonte")
        fontes[a.id] = {
            "nome": a.nome, "url": a.url, "area": a.area, "mercado": a.mercado, "especialidade": a.especialidade,
            "como_descobri": a.descoberta, "conteudos_que_justificam": [a.justificativa], "modo": a.modo,
            "identidade": "a confirmar" if a.pendente_confirmar else "confirmada", "idioma": a.idioma,
            "registrada_em": agora_iso(), "indicada_pelo_rafael": a.indicada,
        }
        evento("info", f"Fonte nova: {a.nome} ({a.especialidade})"[:200])
        print(f"fonte {a.id} registrada")
    gravar_json(P()["fontes"], fontes)
    gerar_painel()


def cmd_fontes(a):
    fontes = carregar_fontes()
    limite = agora() - timedelta(days=a.desde) if a.desde else None
    for k, f in fontes.items():
        if a.area and f.get("area") != a.area:
            continue
        t = _quando(f.get("registrada_em"))
        if limite and (not t or t < limite or f.get("indicada_pelo_rafael")):
            continue
        print(f"- {f.get('nome')} [{k}] {f.get('url')} | {f.get('area')} {f.get('mercado')} | {f.get('especialidade')} | {f.get('identidade')} | {f.get('modo')}")
        print(f"    como achei: {f.get('como_descobri')}")
        for j in f.get("conteudos_que_justificam", [])[:3]:
            print(f"    por quê: {j}")


def carregar_cursores():
    return ler_json(P()["cursores"], {})


def ja_visto(fonte, item):
    return item in (carregar_cursores().get(fonte, {}).get("vistos") or [])


def cmd_visto(a):
    if ja_visto(a.fonte, a.item):
        print("já processado")
        sys.exit(1)
    print("novo")


def cmd_cursor(a):
    cur = carregar_cursores()
    c = cur.setdefault(a.fonte, {"vistos": []})
    if a.item in c["vistos"]:
        print("já processado (nada mudou)")
        return
    c["vistos"] = (c["vistos"] + [a.item])[-500:]
    c["ultimo_item"] = a.item
    c["ultimo_titulo"] = a.titulo or ""
    c["ultima_leitura"] = agora_iso()
    c["rotina"] = a.rotina or c.get("rotina", "")
    gravar_json(P()["cursores"], cur)
    print(f"{a.fonte}: último item processado = {a.item}")


# ---------------------------------------------------------------- notas

def ler_nota(caminho):
    txt = Path(caminho).read_text(encoding="utf-8")
    meta, corpo = {}, txt
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", txt, re.S)
    if m:
        corpo = m.group(2)
        for linha in m.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                meta[k.strip()] = v.strip()
    titulo = re.search(r"^#\s+(.+)$", corpo, re.M)
    meta.setdefault("titulo", titulo.group(1).strip() if titulo else Path(caminho).stem)
    return meta, corpo


def todas_as_notas(area=None):
    pastas = {"marketing": "marketing", "edicao": "edicao-de-video"}
    for k, pasta in pastas.items():
        if area and area != k:
            continue
        for p in sorted((raiz_conhecimento() / pasta).glob("*.md")):
            if p.name.startswith("_") or p.name == "README.md":
                continue
            yield k, p


def buscar(consulta, area=None, limite=8):
    qt = tokens(consulta)
    if not qt:
        return []
    grupos = [expandir(t) for t in qt]
    resultados = []
    for ar, p in todas_as_notas(area):
        meta, corpo = ler_nota(p)
        campos = {
            "tarefas": set(tokens(meta.get("tarefas", ""))),
            "titulo": set(tokens(meta.get("titulo", "")) + tokens(p.stem)),
            "meta": set(tokens(" ".join(v for k, v in meta.items() if k not in ("tarefas", "titulo")))),
            "corpo": set(tokens(corpo)),
        }
        pontos, cobertos, no_cabecalho = 0, 0, False
        for g in grupos:
            achou = False
            for campo, peso in (("tarefas", 5), ("titulo", 3), ("meta", 2), ("corpo", 1)):
                if g & campos[campo]:
                    pontos += peso
                    achou = True
                    no_cabecalho = no_cabecalho or campo != "corpo"
            cobertos += achou
        # relevante = acerta o cabeçalho (tarefas, título, tema) e cobre pelo menos metade do que foi pedido
        if no_cabecalho and cobertos * 2 >= len(grupos):
            pontos += 4 * cobertos * cobertos  # prioriza nota que cobre a tarefa inteira
            if na_janela(meta.get("publicado")) is False:
                pontos -= 100  # fonte fora da janela: aparece por último, marcada como desatualizada
            resultados.append((pontos, cobertos, ar, p, meta))
    resultados.sort(key=lambda r: (-r[0], str(r[3])))
    return resultados[:limite]


def cmd_buscar(a):
    res = buscar(a.consulta, a.area)
    refs = buscar_refs(a.consulta, 5) if a.area in (None, "edicao") else []
    if not res and not refs:
        print("nada na base sobre isso ainda (vale pedir pra rotina de edição ou de novidades procurar)")
        return
    for r in refs if not res else []:
        print(f"- [referência {'examinada' if r.get('examinada') else 'a examinar'}] {r.get('titulo')} ({r.get('autor')}) → {r['url']}")
    for pontos, cob, ar, p, meta in res:
        rel = p.relative_to(RAIZ)
        venc = na_janela(meta.get("publicado"))
        selo = f" [DESATUALIZADA: fonte de {meta.get('publicado')}, mais de {janela_meses()} meses]" if venc is False else ""
        print(f"- {meta.get('titulo')} ({ar}) → {rel}{selo}")
        if meta.get("tarefas"):
            print(f"    resolve: {meta['tarefas']}")
        if meta.get("verificacao"):
            print(f"    verificação: {meta['verificacao']}")
        if meta.get("fonte"):
            print(f"    fonte: {meta['fonte']}")
    if res and refs:
        print("referências ainda sem nota (olhe o exemplo antes de usar):")
        for r in refs:
            print(f"  - [{'examinada' if r.get('examinada') else 'a examinar'}] {r.get('titulo')} ({r.get('autor')}) → {r['url']}")


def slug(txt):
    s = re.sub(r"[^a-z0-9]+", "-", sem_acento(txt)).strip("-")
    return s[:70] or "nota"


def cmd_nota_nova(a):
    pasta = raiz_conhecimento() / ("marketing" if a.area == "marketing" else "edicao-de-video")
    modelo = pasta / "_modelo.md"
    destino = pasta / f"{slug(a.titulo)}.md"
    if destino.exists():
        print(f"já existe: {destino.relative_to(RAIZ)} (junte a ideia nova nessa nota, com o exemplo ou a divergência)")
        return
    corpo = modelo.read_text(encoding="utf-8") if modelo.exists() else "---\n---\n# {titulo}\n"
    hoje = agora().date().isoformat()
    corpo = corpo.replace("{titulo}", a.titulo).replace("{tarefas}", a.tarefas or "").replace("{hoje}", hoje)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(corpo, encoding="utf-8")
    print(destino.relative_to(RAIZ))


def cmd_novidades(a):
    limite = agora().date() - timedelta(days=a.desde)
    achou = False
    for ar, p in todas_as_notas():
        meta, _ = ler_nota(p)
        datas = [meta.get("atualizado", ""), meta.get("criado", "")]
        ok = [d for d in datas if re.match(r"\d{4}-\d{2}-\d{2}", d or "") and datetime.fromisoformat(d[:10]).date() >= limite]
        if ok:
            achou = True
            print(f"- [{ar}] {meta.get('titulo')} ({max(ok)}) → {p.relative_to(RAIZ)}")
            if meta.get("resumo"):
                print(f"    {meta['resumo']}")
    if not achou:
        print(f"nenhuma nota nova ou atualizada nos últimos {a.desde} dias")


# ---------------------------------------------------------------- palavras-chave (rodízio) e referências de edição

def arq_termos():
    return raiz_conhecimento() / "edicao-de-video" / "palavras-chave.json"


def arq_uso_termos():
    return raiz_conhecimento() / "estado" / "termos.json"


def arq_refs():
    return raiz_conhecimento() / "edicao-de-video" / "referencias.jsonl"


def todos_os_termos():
    banco = ler_json(arq_termos(), {"grupos": {}})
    saida = []
    for grupo, info in banco.get("grupos", {}).items():
        for t in info.get("termos", []):
            saida.append({"termo": t, "grupo": grupo})
    return banco, saida


def plataformas_do_banco(banco):
    plats = list(banco.get("plataformas", ["x", "youtube"]))
    principal = banco.get("plataforma_principal")
    if principal in plats:  # a principal vem primeiro em cada termo
        plats.remove(principal)
        plats.insert(0, principal)
    return plats


def proximos_termos(extras=None, momento=None):
    """Termos da próxima execução; cada um é pesquisado em TODAS as plataformas.
    Primeiro os prioritários (toda execução), depois os `extras` do banco usados há mais tempo, variando o grupo."""
    banco, termos = todos_os_termos()
    uso = ler_json(arq_uso_termos(), {})
    extras = banco.get("extras_por_execucao", 6) if extras is None else extras
    por_termo = {t["termo"]: t for t in termos}
    escolhidos = [por_termo.get(t, {"termo": t, "grupo": "prioritario"}) for t in banco.get("prioritarios", [])]
    ja = {t["termo"] for t in escolhidos}

    def chave(t):  # a busca mais antiga em qualquer plataforma decide
        datas = [u.get("ultima", "") for u in uso.get(t["termo"], {}).values()] or [""]
        return (min(datas) if len(datas) == len(plataformas_do_banco(banco)) else "", t["termo"])

    resto = sorted((t for t in termos if t["termo"] not in ja), key=chave)
    grupos = set()
    for volta in (True, False):
        for t in resto:
            if extras <= 0 or len(escolhidos) >= len(ja) + extras:
                break
            if t in escolhidos or (volta and t["grupo"] in grupos):
                continue
            escolhidos.append(t)
            grupos.add(t["grupo"])
    return [(t, plataformas_do_banco(banco)) for t in escolhidos]


def _desde(ultima):
    desde = (ultima or "")[:10] or corte_da_janela().isoformat()
    if datetime.fromisoformat(desde).date() < corte_da_janela():
        desde = corte_da_janela().isoformat()
    return desde


def link_de_busca(plataforma, termo, ultima=""):
    """Link pronto da busca do termo na plataforma, só com o que é novo (desde a última busca, nunca antes da janela)."""
    from urllib.parse import quote
    desde = _desde(ultima)
    frase = termo if termo.startswith("#") else f'"{termo}"'
    q = quote(termo)
    return {
        "x": f"https://x.com/search?q={quote(frase + ' since:' + desde)}&f=live",
        "youtube": f"https://www.youtube.com/results?search_query={q}&sp=CAI%253D",  # ordenado por data de envio
        "tiktok": f"https://www.tiktok.com/search/video?q={q}",
        "instagram": f"https://www.instagram.com/explore/search/keyword/?q={q}",
        "github": f"https://github.com/search?q={quote(termo + ' pushed:>' + desde)}&type=repositories&s=updated&o=desc",
        "reddit": f"https://www.reddit.com/search/?q={q}&sort=new&t=year",
        "linkedin": f"https://www.linkedin.com/search/results/content/?keywords={q}&sortBy=%22date_posted%22",
        "google": f"https://www.google.com/search?q={quote(frase + ' after:' + desde)}",
    }.get(plataforma, f"https://www.google.com/search?q={quote(frase + ' site:' + plataforma)}"), desde


def busca_x(termo, ultima=""):
    link, desde = link_de_busca("x", termo, ultima)
    frase = termo if termo.startswith("#") else f'"{termo}"'
    return f"{frase} since:{desde}", link


def cmd_termos(a):
    uso = ler_json(arq_uso_termos(), {})
    for t, plats in proximos_termos(a.extras):
        print(f"- {t['termo']}  ({t['grupo']})")
        for p in plats:
            u = uso.get(t["termo"], {}).get(p, {})
            link, desde = link_de_busca(p, t["termo"], u.get("ultima", ""))
            print(f"    [{p}] desde {desde} · {u.get('novos_total', 0)} novas até hoje → {link}")
    print("Depois de cada busca: pesquisa.py termo-usado \"<termo>\" --plataforma <p> --achados N --novos M")


def cmd_termo_usado(a):
    uso = ler_json(arq_uso_termos(), {})
    u = uso.setdefault(a.termo, {}).setdefault(a.plataforma, {"vezes": 0, "novos_total": 0})
    u["vezes"] += 1
    u["ultima"] = agora_iso()
    u["ultimos_achados"] = a.achados
    u["novos_total"] = u.get("novos_total", 0) + a.novos
    gravar_json(arq_uso_termos(), uso)
    print(f"'{a.termo}' em {a.plataforma}: {a.achados} vistos, {a.novos} referências novas")


def cmd_termo_novo(a):
    banco = ler_json(arq_termos(), {"grupos": {}})
    g = banco.setdefault("grupos", {}).setdefault(a.grupo, {"descricao": "", "termos": []})
    existentes = {sem_acento(t) for info in banco["grupos"].values() for t in info.get("termos", [])}
    if sem_acento(a.termo) in existentes:
        print("termo já está no banco")
        return
    g["termos"].append(a.termo)
    banco.setdefault("origem_dos_termos_novos", []).append({"termo": a.termo, "grupo": a.grupo, "origem": a.origem, "t": agora_iso()})
    gravar_json(arq_termos(), banco)
    print(f"termo novo em {a.grupo}: {a.termo}")


def _url_normal(url):
    u = re.sub(r"^https?://(www\.|m\.|mobile\.)?", "", url.strip()).rstrip("/")
    u = re.sub(r"[?&](utm_[^&]+|si=[^&]+|s=\d+)", "", u)
    return u.lower()


def ler_refs(incluir_desatualizadas=False):
    refs = ler_jsonl(arq_refs())
    if incluir_desatualizadas:
        return refs
    return [r for r in refs if na_janela(r.get("publicado")) is not False]


def cmd_referencia(a):
    refs = ler_refs(incluir_desatualizadas=True)
    alvo = _url_normal(a.url)
    for r in refs:
        if _url_normal(r["url"]) == alvo:
            print("referência já registrada (dedupe pelo link): atualize a nota ou use --examinada pra marcar o exame")
            if a.data:
                r["publicado"] = data_normal(a.data) or r.get("publicado", "a confirmar")
                if na_janela(r["publicado"]) is False:
                    print(f"publicado em {r['publicado']}: desatualizada (mais de {janela_meses()} meses), sai das buscas")
            if a.examinada and not r.get("examinada"):
                r.update({"examinada": True, "efeito": a.efeito or r.get("efeito", ""), "segundo": a.segundo or r.get("segundo", ""),
                          "nota": a.nota or r.get("nota", "")})
                print("marcada como examinada")
            Path(arq_refs()).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in refs), encoding="utf-8")
            sys.exit(1)
    publicado = data_normal(a.data)
    if publicado and not na_janela(publicado):
        print(f"publicado em {publicado}: mais de {janela_meses()} meses, está desatualizado. Não registrado.")
        sys.exit(2)
    ref = {"t": agora_iso(), "publicado": publicado or "a confirmar", "url": a.url, "titulo": a.titulo, "autor": a.autor, "plataforma": a.plataforma,
           "porte": a.porte, "idioma": a.idioma, "termo": a.termo, "tarefas": a.tarefas, "efeito": a.efeito,
           "segundo": a.segundo, "ferramenta": a.ferramenta, "examinada": a.examinada, "nota": a.nota}
    anexar_jsonl(arq_refs(), ref)
    print("referência registrada")


def buscar_refs(consulta, limite=8):
    grupos = [expandir(t) for t in tokens(consulta)]
    if not grupos:
        return []
    saida = []
    for r in ler_refs():
        campos = set(tokens(" ".join(str(r.get(k, "")) for k in ("titulo", "tarefas", "efeito", "ferramenta", "termo"))))
        cob = sum(1 for g in grupos if g & campos)
        if cob and cob * 2 >= len(grupos):
            saida.append((cob, r))
    saida.sort(key=lambda x: (-x[0], not x[1].get("examinada"), x[1].get("titulo", "")))
    return [r for _, r in saida[:limite]]


def cmd_referencias(a):
    refs = buscar_refs(a.buscar) if a.buscar else ler_refs()
    if a.desde:
        limite = agora() - timedelta(days=a.desde)
        refs = [r for r in refs if (_quando(r.get("t")) or agora()) >= limite]
    if a.a_examinar:
        refs = [r for r in refs if not r.get("examinada")]
    for r in refs:
        marca = "examinada" if r.get("examinada") else "a examinar"
        print(f"- {r.get('titulo') or r['url']} | {r.get('autor', '')} ({r.get('porte', '')}, {r.get('plataforma', '')}, {r.get('idioma', '')}) | {marca}")
        print(f"    {r['url']} · publicado {r.get('publicado', 'a confirmar')}" + (f" · efeito: {r['efeito']} ({r.get('segundo', '')})" if r.get("efeito") else ""))
    if not refs:
        print("nenhuma referência")


# ---------------------------------------------------------------- navegador, alertas, pendências

def cmd_navegador(a):
    reg = {"t": agora_iso(), "fonte": a.fonte, "etapa": a.etapa, "usado": a.usado, "resultado": a.resultado}
    for campo in ("bloqueio", "alternativa"):
        v = getattr(a, campo)
        if v:
            reg[campo] = v[:300]
    if a.usado == "pessoal" and not a.bloqueio:
        sys.exit("navegador pessoal exige --bloqueio: o impedimento concreto do Claude Desktop nesta etapa")
    anexar_jsonl(P()["navegador"], reg)
    print("registrado (sem dado de sessão)")


def cmd_alerta(a):
    enviados = {x.get("chave") for x in ler_jsonl(P()["alertas"])}
    if a.chave in enviados:
        print("alerta já enviado antes: não repetir")
        sys.exit(1)
    if a.checar:
        print("ainda não enviado")
        return
    anexar_jsonl(P()["alertas"], {"t": agora_iso(), "chave": a.chave, "canal": a.canal or "", "texto": a.texto[:800]})
    evento("info", f"Alerta pro Rafael: {a.texto.splitlines()[0]}"[:200])
    print("alerta registrado")


def carregar_pendencias():
    return ler_json(P()["pendencias"], [])


def cmd_pendencia(a):
    pend = carregar_pendencias()
    if a.resolver is not None:
        pend[a.resolver]["resolvida_em"] = agora_iso()
        print("resolvida")
    elif a.texto:
        if any(p["texto"] == a.texto and not p.get("resolvida_em") for p in pend):
            print("pendência já registrada")
            return
        pend.append({"t": agora_iso(), "texto": a.texto, "fonte": a.fonte or ""})
        print(f"pendência {len(pend) - 1} registrada")
    else:
        for i, p in enumerate(pend):
            if not p.get("resolvida_em"):
                print(f"{i}. {p['texto']} ({p.get('fonte', '')}, desde {p['t'][:10]})")
        return
    gravar_json(P()["pendencias"], pend)
    gerar_painel()


# ---------------------------------------------------------------- painel (escritório e resumo)

def gerar_painel():
    vt = escrever_cobertura() if P()["inventario"].exists() else resumo_vturb()
    fontes = carregar_fontes()
    semana = agora() - timedelta(days=7)
    novas = [f.get("nome") for f in fontes.values()
             if not f.get("indicada_pelo_rafael") and (_quando(f.get("registrada_em")) or agora()) >= semana]
    edicao = [ler_nota(p)[0].get("titulo") for ar, p in todas_as_notas("edicao")]
    marketing = [ler_nota(p)[0].get("titulo") for ar, p in todas_as_notas("marketing")]
    pend = [p["texto"] for p in carregar_pendencias() if not p.get("resolvida_em")]
    rot = estado_rotinas()
    oks = [r["ultima_ok"] for r in rot.values() if r["ultima_ok"]]
    proximas = sorted(r["proxima"] for r in rot.values() if r["proxima"])
    painel = {
        "atualizado": agora_iso(),
        "vturb": {k: vt[k] for k in ("episodios", "horas_total", "horas_analisadas", "pct", "horas_inacessiveis", "por_status",
                                      "janela_meses", "desde", "no_inventario", "desatualizados", "sem_data")},
        "fontes_total": len(fontes), "fontes_novas_semana": novas,
        "notas_edicao": len(edicao), "ultimas_edicao": edicao[-3:],
        "notas_marketing": len(marketing),
        "referencias_edicao": len(ler_refs()),
        "referencias_a_examinar": sum(1 for r in ler_refs() if not r.get("examinada")),
        "pendencias": pend,
        "ultima_execucao_ok": max(oks) if oks else "",
        "proxima_execucao": proximas[0] if proximas else "",
        "rotinas": {k: {"nome": r["nome"], "situacao": r["situacao"], "ultima_ok": r["ultima_ok"], "proxima": r["proxima"]}
                    for k, r in rot.items()},
    }
    gravar_json(P()["painel_json"], painel)
    linhas = ["# Painel do pesquisador de mercado", "", "Gerado por `python ferramentas/pesquisa.py painel`. Não edite à mão.", "",
              f"- Janela da pesquisa: últimos {vt['janela_meses']} meses (desde {vt['desde']}); mais antigo que isso está desatualizado",
              f"- VTurb na janela: {vt['episodios']} vídeos; {vt['desatualizados']} desatualizados e {vt['sem_data']} sem data confirmada",
              f"- VTurb: {vt['horas_analisadas']} h de {vt['horas_total']} h estudadas ({vt['pct']}%), "
              f"{vt['horas_inacessiveis']} h inacessíveis registradas, status {vt['por_status']}",
              f"- Fontes: {len(fontes)} no total; novas na semana: {', '.join(novas) or 'nenhuma'}",
              f"- Notas: {len(marketing)} de marketing, {len(edicao)} de edição de vídeo",
              f"- Referências de edição: {painel['referencias_edicao']} ({painel['referencias_a_examinar']} a examinar)",
              f"- Pendências: {len(pend)}" + "".join(f"\n  - {x}" for x in pend),
              f"- Última execução ok: {painel['ultima_execucao_ok'] or 'nenhuma'} | próxima: {painel['proxima_execucao'] or 'sem previsão'}",
              "", "## Rotinas", ""]
    for k, r in rot.items():
        linhas.append(f"- **{r['nome']}** ({r['frequencia']}): {r['situacao']}; última ok {r['ultima_ok'] or 'nunca'}"
                      f"{' (' + r['ultima_ok_origem'] + ')' if r['ultima_ok_origem'] else ''}; próxima {r['proxima'] or 'sem previsão'}")
    P()["painel_md"].write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return painel


def cmd_painel(a):
    p = gerar_painel()
    print(P()["painel_md"].read_text(encoding="utf-8"))
    if a.json:
        print(json.dumps(p, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("painel"); s.add_argument("--json", action="store_true"); s.set_defaults(f=cmd_painel)
    s = sub.add_parser("rotinas"); s.set_defaults(f=cmd_rotinas)
    s = sub.add_parser("execucao"); s.add_argument("rotina"); s.add_argument("evento", choices=["inicio", "fim", "falhou"])
    s.add_argument("--origem", choices=["agendador", "manual"], default="manual"); s.add_argument("--nota", default="")
    s.set_defaults(f=cmd_execucao)

    s = sub.add_parser("agendada"); s.add_argument("rotina"); s.add_argument("--tarefa", default="")
    s.add_argument("--cron", default=""); s.add_argument("--agendador", default="Claude Desktop (tarefas agendadas)")
    s.add_argument("--desfazer", action="store_true"); s.set_defaults(f=cmd_agendada)
    s = sub.add_parser("vturb-importar"); s.add_argument("arquivo"); s.add_argument("--shorts", type=int)
    s.add_argument("--playlists"); s.add_argument("--sem-transmissoes", action="store_true"); s.set_defaults(f=cmd_vturb_importar)
    s = sub.add_parser("vturb-proximo"); s.set_defaults(f=cmd_vturb_proximo)
    s = sub.add_parser("vturb-bloco"); s.add_argument("id"); s.add_argument("--de", required=True); s.add_argument("--ate", required=True)
    s.add_argument("--qualidade", choices=["boa", "media", "ruim"], required=True)
    s.add_argument("--texto", choices=["legenda-manual", "legenda-auto", "transcricao-propria", "audio"], required=True)
    s.add_argument("--nota", default=""); s.set_defaults(f=cmd_vturb_bloco)
    s = sub.add_parser("vturb-lacuna"); s.add_argument("id"); s.add_argument("--de", required=True); s.add_argument("--ate", required=True)
    s.add_argument("--motivo", required=True); s.set_defaults(f=cmd_vturb_lacuna)
    s = sub.add_parser("vturb-status"); s.add_argument("id"); s.add_argument("status", choices=["pendente", "em_andamento", "revisao_final", "bloqueado"])
    s.add_argument("--motivo", default=""); s.set_defaults(f=cmd_vturb_status)
    s = sub.add_parser("vturb-data"); s.add_argument("ids", nargs="+"); s.add_argument("--data", required=True)
    s.set_defaults(f=cmd_vturb_data)
    s = sub.add_parser("vturb-concluir"); s.add_argument("id"); s.add_argument("--ligacoes", default="")
    s.add_argument("--notas", default=""); s.set_defaults(f=cmd_vturb_concluir)
    s = sub.add_parser("vturb-cobertura"); s.add_argument("--episodio"); s.set_defaults(f=cmd_vturb_cobertura)

    s = sub.add_parser("fonte-nova"); s.add_argument("id"); s.add_argument("--nome", required=True); s.add_argument("--url", default="")
    s.add_argument("--area", choices=["marketing", "edicao"], required=True); s.add_argument("--mercado", default="")
    s.add_argument("--especialidade", default=""); s.add_argument("--descoberta", default="")
    s.add_argument("--justificativa", default=""); s.add_argument("--modo", choices=["continua", "pontual"], default="continua")
    s.add_argument("--idioma", default="pt"); s.add_argument("--pendente-confirmar", action="store_true")
    s.add_argument("--indicada", action="store_true", help="fonte da lista inicial do Rafael"); s.set_defaults(f=cmd_fonte_nova)
    s = sub.add_parser("fontes"); s.add_argument("--desde", type=int); s.add_argument("--area"); s.set_defaults(f=cmd_fontes)
    s = sub.add_parser("visto"); s.add_argument("fonte"); s.add_argument("item"); s.set_defaults(f=cmd_visto)
    s = sub.add_parser("cursor"); s.add_argument("fonte"); s.add_argument("item"); s.add_argument("--titulo", default="")
    s.add_argument("--rotina", default=""); s.set_defaults(f=cmd_cursor)

    s = sub.add_parser("nota-nova"); s.add_argument("--area", choices=["marketing", "edicao"], required=True)
    s.add_argument("--titulo", required=True); s.add_argument("--tarefas", default=""); s.set_defaults(f=cmd_nota_nova)
    s = sub.add_parser("buscar"); s.add_argument("consulta"); s.add_argument("--area", choices=["marketing", "edicao"])
    s.set_defaults(f=cmd_buscar)
    s = sub.add_parser("novidades"); s.add_argument("--desde", type=int, default=7); s.set_defaults(f=cmd_novidades)

    s = sub.add_parser("termos"); s.add_argument("--extras", type=int, help="quantos termos do banco além dos prioritários")
    s.set_defaults(f=cmd_termos)
    s = sub.add_parser("termo-usado"); s.add_argument("termo"); s.add_argument("--plataforma", required=True)
    s.add_argument("--achados", type=int, default=0); s.add_argument("--novos", type=int, default=0); s.set_defaults(f=cmd_termo_usado)
    s = sub.add_parser("termo-novo"); s.add_argument("termo"); s.add_argument("--grupo", required=True)
    s.add_argument("--origem", default=""); s.set_defaults(f=cmd_termo_novo)
    s = sub.add_parser("referencia"); s.add_argument("--url", required=True); s.add_argument("--titulo", default="")
    s.add_argument("--autor", default=""); s.add_argument("--plataforma", default="")
    s.add_argument("--porte", choices=["pequeno", "medio", "grande", "?"], default="?"); s.add_argument("--idioma", default="")
    s.add_argument("--termo", default=""); s.add_argument("--tarefas", default=""); s.add_argument("--efeito", default="")
    s.add_argument("--segundo", default=""); s.add_argument("--ferramenta", default="")
    s.add_argument("--examinada", action="store_true"); s.add_argument("--nota", default="")
    s.add_argument("--data", default="", help="data de publicação (AAAA-MM-DD); mais antigo que a janela é recusado")
    s.set_defaults(f=cmd_referencia)
    s = sub.add_parser("referencias"); s.add_argument("--buscar"); s.add_argument("--desde", type=int)
    s.add_argument("--a-examinar", action="store_true"); s.set_defaults(f=cmd_referencias)
    s = sub.add_parser("navegador"); s.add_argument("--fonte", required=True); s.add_argument("--etapa", required=True)
    s.add_argument("--usado", choices=["claude-desktop", "pessoal", "nenhum"], required=True)
    s.add_argument("--resultado", choices=["ok", "falhou", "pendente"], required=True)
    s.add_argument("--bloqueio", default=""); s.add_argument("--alternativa", default=""); s.set_defaults(f=cmd_navegador)
    s = sub.add_parser("alerta"); s.add_argument("chave"); s.add_argument("--texto", default=""); s.add_argument("--canal", default="")
    s.add_argument("--checar", action="store_true"); s.set_defaults(f=cmd_alerta)
    s = sub.add_parser("pendencia"); s.add_argument("texto", nargs="?"); s.add_argument("--fonte", default="")
    s.add_argument("--resolver", type=int); s.set_defaults(f=cmd_pendencia)

    a = ap.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
