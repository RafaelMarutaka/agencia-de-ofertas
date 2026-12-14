"""Gera os formatos locais do Codex sem modificar o projeto do Claude."""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib
import uuid
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parents[1]
FONTE = BASE / ".claude"
GUIAS = ".agents/agencia"
INDICE = GUIAS + "/manifesto.json"
NOME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FORMATOS = """# Decisões no chat principal

Use os controles interativos da sessão quando disponíveis. Preserve os rótulos, os
valores do campo e as escolhas múltiplas dos guias de cada etapa. Mostre no máximo
quatro perguntas por rodada. Divida listas compridas ou permita escolher pelo número
sem ocultar alternativas. Aceite texto livre. Sem controles, use opções numeradas.
Não mostre código HTML. Não envie dados para formulários externos.

Mostre todas as perguntas e opções do formulário da skill, na ordem dela, sem pular
nenhuma. Dados já recebidos entram como sugestão preenchida, nunca como pergunta omitida.
Após a escolha registre os detalhes do lote em 00-gestao, incluindo país, idioma,
canal e versão. Reutilize o registro no roteiro e na produção. Na rodada inicial
de criativos ofereça White, Black ou ambos. Explique a diferença de tom. Registre
a decisão com oferta.py decisao <id> --tema voz-criativos --valor white|black|os-dois.
Se o operador quiser ambos, reaproveite os campos comuns e guarde as diferenças.
Na variação validada o formulário abre no modo de variar e depois
segue referencias/variacoes.md. Para campanha use os ativos disponíveis na conta
autorizada e confira os respectivos IDs. Uma escolha de formulário não autoriza
gasto, gravação em conta, ativação, envio ou publicação.
"""
IMAGENS = """Use a geração nativa de imagens disponível na sessão, a partir das amostras
reais autorizadas. Mostre quantidade, estimativa de consumo e limite de refações.
Espere a aprovação antes de gerar. Se o custo for desconhecido ou o recurso estiver
indisponível, entregue o plano e os prompts. Não inicie um segundo cliente, não
procure credenciais nem abra outra conta. Verifique as imagens e registre o arquivo
de cada uma na pasta privada da oferta. Não publique nada automaticamente."""
CONTEXTO = """Use AGENTS.md e as permissões da sessão. Decisões, formulários e aprovações
ficam no chat principal. Na tarefa delegada, devolva pendências ao chat principal e não
delegue novamente. Use caminhos privados absolutos para as ofertas. Nas referências
compartilhadas, interprete instruções de ferramentas conforme docs/codex.md.
"""


def texto(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig")


def cabecalho(p: Path):
    """Lê apenas o contrato de duas chaves usado pelos arquivos deste projeto."""
    inicio, bloco, corpo = texto(p).split("---\n", 2)
    dados = {}
    for linha in bloco.strip().splitlines():
        k, sep, v = linha.partition(":")
        if not sep or k in dados or k not in ("name", "description"):
            raise ValueError(f"Cabeçalho fora do formato em {p}. Revise o conversor.")
        v = v.strip()
        if v.startswith('"'):
            v = json.loads(v)
        elif v.startswith("'") and v.endswith("'"):
            v = v[1:-1].replace("''", "'")
        dados[k] = v
    nome, desc = dados.get("name", ""), dados.get("description", "")
    if inicio or not NOME.fullmatch(nome) or not desc or not corpo.strip():
        raise ValueError(f"Definição incompleta em {p}")
    return nome, desc, corpo.strip()


def entre(s, a, b, valor):
    if a not in s or b not in s.split(a, 1)[1]:
        raise ValueError(f"Revise a adaptação do trecho {a!r}.")
    return s.split(a, 1)[0] + valor + "\n\n" + b + s.split(a, 1)[1].split(b, 1)[1]


def formulario(s, nome):
    """Obtém alternativas e campos do modelo atual, sem executar HTML ou JavaScript."""
    antes, resto = s.split("```html", 1)
    modelo, fim = resto.split("```", 1)
    titulo = antes.splitlines()[0].split(" (passar")[0]
    regras = [titulo, "", "Use .agents/agencia/formularios.md e estas opções reais.", ""]
    if nome.startswith("criativos-"):
        regras.append("Parada obrigatória antes de qualquer copy, inclusive para variar criativo validado. "
                      "País específico para LATAM ou outro mercado. "
                      "Pergunte o provedor de IA apenas no modo de geração.")
    elif nome == "minerador-de-oferta":
        regras.append("Com filtros parciais, ofereça usar os valores atuais ou ajustar. "
                      "Compare canais em listas separadas. No X1 aplique referencias/whatsapp.md.")
    pergunta, campos = "", []
    for linha in modelo.split("<script", 1)[0].splitlines():
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', linha))
        if "elicit-question" in linha:
            pergunta = html.unescape(re.sub("<[^>]+>", "", linha).strip())
        if "data-name" in attrs:
            k = attrs["data-name"]
            rotulo = pergunta or attrs.get("placeholder") or k
            campos.append([k, html.unescape(rotulo), attrs.get("data-multi") == "true", []])
            pergunta = ""
        if "data-value" in attrs:
            campos[-1][3].append(html.unescape(attrs["data-value"]))
    if not campos:
        raise ValueError(f"Sem campos no formulário de {nome}")
    for k, rotulo, multi, opcoes in campos:
        tipo = "múltipla" if multi else ("única" if opcoes else "texto")
        regras.append((f"- **{rotulo}** ({k}, {tipo}) " + " · ".join(opcoes)).rstrip())
    return "\n".join(regras) + "\n" + fim


def adaptar(s, caminho):
    nome = caminho.split("/")[0]
    if caminho.endswith("etapa-formulario.md") and "```html" in s:
        s = formulario(s, nome)
    if nome.startswith("criativos-") and caminho.endswith("/SKILL.md") and "```html" in s:
        a, b = s.index("## Formulário obrigatório"), s.index("## Consulta por tarefa")
        sec = s[a:b]
        s = s[:a] + sec.split("```html")[0] + formulario(sec, nome).split("\n", 1)[1] + "\n" + s[b:]
    if caminho.endswith("etapa-entrada.md") and "mcp__visualize" in s:
        s = entre(s, "1. Chamar", "## 1.", "Use references/etapa-formulario.md no chat principal.")
    if caminho.endswith("/etapa-materiais.md"):
        s = entre(s, "## Imagens complementares", "**Quando:**",
                  "## Imagens de apoio após o gancho, sem substituir vídeo\n\n" + IMAGENS)
        s = entre(s, "**Caminho 1: Codex CLI", "**Conferência:**",
                  "Use o recurso de imagem da própria sessão conforme a regra acima.")
        s = re.sub(r"(?m)^- \*\*Onde roda:.*", "- Use arquivos locais autorizados e mídia com direito de uso.", s)
        s = s.replace("leia a skill `built-in-browser`, ", "")
    if caminho == "pagina-de-vendas/references/imagens-chatgpt.md":
        s = entre(s, "## Como gerar", "## Prompts", "## Como gerar\n\n" + IMAGENS +
                  "\nRegistre os caminhos no JSON da página e confira a prévia local.")
        s = s.replace("texto da imagem sempre em português", "texto no idioma da ficha")
    if caminho == "pagina-de-vendas/SKILL.md":
        s = entre(s, "4. **Imagens no ChatGPT", "5. Gerar e conferir",
                  "4. Para imagens, consulte `references/imagens-chatgpt.md`. "
                  "Mostre custos e aguarde aprovação. Use CSS se o operador preferir.")
        s = entre(s, "6. Entregar: a pasta", "## Regras fixas",
                  "6. Entregue o ZIP local com index.html e img/, pendências de links, "
                  "rastreio e imagens. Publicação exige autorização específica.")
    if caminho == "aprender/SKILL.md":
        s = s.split("3. **Regra geral:**", 1)[0] + (
            "3. Regra geral requer proposta de diff na fonte mantida, escopo e aprovação. "
            "Use o índice de .agents/agencia/regras.md. Não edite cópias geradas "
            "nem modifique fontes do Claude sem solicitação de manutenção. Não faça push automático. "
            "Dados privados permanecem fora do código.\n")
    if caminho == "regras.md":
        s = s.replace("edita a fonte única e registra em",
                      "propõe a mudança e, após aprovação, atualiza a fonte e registra em")
    if caminho == "coordenacao.md":
        s = re.sub(r"(?m)^Abra o Claude Code.*",
                   "Abra a pasta do projeto no Codex local. O chat coordena pelo AGENTS.md.", s)
    if caminho == "imagens-chatgpt.md":
        s = entre(s, "## Como", "## Prompt", "## Como gerar\n\n" + IMAGENS)
    s = s.replace("Não faz o trabalho dos especialistas (`.claude/agents/`)",
                  "Com delegação disponível e autorizada, use os especialistas")
    s = re.sub(r"\.claude/agents/\d+-(.+?)\.md", r".codex/agents/\1.toml", s)
    s = re.sub(r"(?m)^.*Claude_Browser__.*$", "Use a pesquisa e o navegador integrados, "
               "perfil do operador apenas para login ou bloqueio autorizado.", s)
    s = re.sub(r"(?m)^- \*\*Baixar:\*\* o workspace.*",
               "- Use mídia autorizada. Registre arquivo, autor, fonte e direitos de uso.", s)
    s = re.sub(r"(?m)^.*mcp__remote-devices.*$", "Use a pasta local autorizada da oferta.", s)
    s = re.sub(r"(?i)Claude desktop|Claude Code|(?<!\.)\bClaude\b(?!\.md)", "Codex", s)
    for a, b in [
        (".claude/skills/", ".agents/skills/"), (".claude/agents/", ".codex/agents/"),
        ("CLAUDE.md", GUIAS + "/regras.md"),
        ("(passar este HTML exatamente como está pro `show_widget`)", "(campos nativos no chat)"),
        ("AskUserQuestion", "seletor disponível no chat principal ou lista numerada"),
        ("ferramenta Skill", "habilidade local do projeto"),
        ("ferramenta Agent", "delegação nativa disponível e autorizada"),
        ("`device_stage_files`", "a pasta local autorizada"),
        ("SendUserFile", "entrega de arquivo local"),
        ("referencias/formularios.md", GUIAS + "/formularios.md"),
        ("referencias/coordenacao.md", GUIAS + "/coordenacao.md"),
        ("referencias/imagens-chatgpt.md", GUIAS + "/imagens-chatgpt.md"),
    ]:
        s = s.replace(a, b)
    return s


def compilar():
    arquivos = {}

    def incluir(nome, conteudo):
        if nome in arquivos:
            raise ValueError(f"Saída duplicada em {nome}")
        arquivos[nome] = conteudo if isinstance(conteudo, bytes) else conteudo.encode("utf-8")

    guia = texto(BASE / "referencias/formularios.md")
    vozes = guia.split("## 4. White ou black (antes de qualquer criativo)", 1)
    if len(vozes) != 2:
        raise ValueError("Revise a seção de vozes do formulário.")
    tons = [l for l in vozes[1].splitlines() if l.startswith("- **Criativos ")]
    if len(tons) != 2:
        raise ValueError("Revise as opções de voz no formulário.")
    incluir(GUIAS + "/formularios.md", FORMATOS + "\n" + "\n".join(tons) + "\n")
    incluir(GUIAS + "/regras.md", adaptar(texto(BASE / "CLAUDE.md"), "regras.md"))
    for arq in ("coordenacao.md", "imagens-chatgpt.md"):
        incluir(GUIAS + "/" + arq, adaptar(texto(BASE / "referencias" / arq), arq))
    agentes, skills = [], []
    for p in sorted((FONTE / "agents").glob("*.md")):
        nome, desc, corpo = cabecalho(p)
        agentes.append(nome)
        attrs = dict(name=nome, description=adaptar(desc, p.name),
                     developer_instructions=CONTEXTO + "\n" + adaptar(corpo, p.name))
        toml = "".join(f"{k} = {json.dumps(v, ensure_ascii=False)}\n" for k, v in attrs.items())
        if tomllib.loads(toml) != attrs:
            raise ValueError(p)
        incluir(".codex/agents/" + nome + ".toml", toml)
    for p in sorted((FONTE / "skills").glob("*/SKILL.md")):
        nome, desc, corpo = cabecalho(p)
        if nome != p.parent.name:
            raise ValueError(f"Nome e pasta não coincidem em {p}")
        skills.append(nome)
        if nome in ("criativos-white", "criativos-black"):
            desc = ("Criar anúncios " + nome.split("-")[1] +
                    " pelo método Bia Feldman. Reutilize o briefing. "
                    "Variação de peça validada recebe somente o material e dispensa formulário.")
        desc = json.dumps(adaptar(desc, nome), ensure_ascii=False)
        corpo = adaptar(corpo, nome + "/SKILL.md")
        incluir(f".agents/skills/{nome}/SKILL.md",
                f"---\nname: {nome}\ndescription: {desc}\n---\n\n{CONTEXTO}\n{corpo}\n")
        for f in sorted(p.parent.rglob("*")):
            if f == p or not f.is_file() or f.name == "baixar_chatgpt.js":
                continue
            if "__pycache__" in f.parts or f.suffix not in {".md", ".py", ".json", ".woff2", ".jpg"}:
                continue
            rel = f.relative_to(FONTE / "skills").as_posix()
            if f.suffix == ".md":
                dados = adaptar(texto(f), rel)
            elif rel == "pagina-de-vendas/scripts/da_oferta.py":
                dados = texto(f).replace(".claude/skills/", ".agents/skills/").replace(
                    "CLAUDE.md", "AGENTS.md")
            else:
                dados = f.read_bytes()
            incluir(".agents/skills/" + rel, dados)
    if "nova-oferta" not in skills:
        raise ValueError("Falta a rota inicial.")
    return arquivos, agentes, skills


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def seguro(rel):
    p = BASE / rel
    if not rel.startswith((".agents/skills/", ".agents/agencia/", ".codex/agents/")):
        raise ValueError("Saída fora dos diretórios gerenciados.")
    if ".." in p.parts or p.resolve() != p or not p.is_relative_to(BASE):
        raise ValueError(f"Revise o caminho ou link em {rel}")
    for d in (p, *p.parents):
        if d == BASE:
            break
        if d.is_symlink() or d.is_junction():
            raise ValueError(f"Link não gerenciado em {rel}")
    return p


def escrever(p, buf):
    p.parent.mkdir(parents=True, exist_ok=True)
    temp = p.with_name("." + uuid.uuid4().hex + ".tmp")
    try:
        temp.write_bytes(buf)
        temp.replace(p)
    finally:
        temp.unlink(missing_ok=True)


def planejar(arquivos):
    registro = seguro(INDICE)
    antigo = json.loads(texto(registro)) if registro.exists() else {}
    hashes = {k: digest(v) for k, v in arquivos.items()}
    mudancas, conflitos = [], []
    for rel, h in hashes.items():
        p = seguro(rel)
        if not p.exists():
            mudancas.append(rel)
            continue
        atual = digest(p.read_bytes())
        if h != atual:
            if atual != antigo.get(rel):
                conflitos.append(rel)
            else:
                mudancas.append(rel)
    for rel in antigo.keys() - hashes.keys():
        if seguro(rel).exists():
            conflitos.append(rel + " (fonte removida, arquive a cópia obsoleta)")
    if conflitos:
        raise ValueError("Arquivos locais preservados. Revise antes de sincronizar:\n" +
                         "\n".join(conflitos))
    if not registro.exists() or antigo != hashes:
        mudancas.append(INDICE)
    return mudancas, hashes


def sincronizar(arquivos, mudancas, hashes):
    if not mudancas:
        return
    backup = BASE / "_backup" / ("codex-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
                                 + "-" + uuid.uuid4().hex[:8])
    if backup.resolve() != backup:
        raise ValueError("Revise o caminho de backup.")
    copia, novos = {}, []
    for rel in mudancas:
        p = seguro(rel)
        if p.exists():
            copia[rel] = p.read_bytes()
            escrever(backup / rel, copia[rel])
    if copia:
        print("Backup das versões anteriores:", backup)
    try:
        for rel in mudancas:
            p = seguro(rel)
            if rel not in copia:
                novos.append(p)
            dados = (json.dumps(hashes, ensure_ascii=False, indent=2).encode()
                     if rel == INDICE else arquivos[rel])
            escrever(p, dados)
        if planejar(arquivos)[0]:
            raise ValueError("Verificação após gravação falhou.")
    except BaseException:
        for rel, anterior in copia.items():
            escrever(seguro(rel), anterior)
        for p in novos:
            p.unlink(missing_ok=True)
        raise


def ambiente():
    return BASE / ".venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def preparar_dependencias():
    python = ambiente()
    if not python.exists():
        subprocess.run([sys.executable, "-m", "venv", str(BASE / ".venv")], check=True)
    subprocess.run([str(python), "-m", "pip", "install", "-r",
                    str(BASE / "ferramentas/requirements.txt")], check=True)
    subprocess.run([str(python), "-m", "playwright", "install", "chromium"], check=True)


def diagnostico():
    python = ambiente() if ambiente().is_file() else Path(sys.executable)
    codigo = """import importlib.util
from zoneinfo import ZoneInfo
from pathlib import Path
for nome in ['PIL', 'playwright']:
    if not importlib.util.find_spec(nome):
        print('Falta', nome)
try:
    ZoneInfo('Asia/Tokyo')
except Exception:
    print('Falta base de fusos (tzdata)')
if importlib.util.find_spec('playwright'):
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            if not Path(p.chromium.executable_path).is_file():
                print('Falta Chromium do Playwright')
    except Exception:
        print('Não foi possível verificar o Chromium')
"""
    print("Python para a agência:", python, flush=True)
    subprocess.run([str(python), "-B", "-c", codigo], check=True)
    print("Serviços externos e permissões devem ser conferidos na sessão.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("acao", choices=("instalar", "sincronizar", "verificar"))
    parser.add_argument("--dependencias", action="store_true",
                        help="Prepara .venv, pacotes e Chromium. Usa a rede.")
    parser.add_argument("--iniciar-dados", action="store_true",
                        help="Cria configuração privada ausente na pasta escolhida.")
    args = parser.parse_args()
    if sys.version_info < (3, 12):
        parser.error("Use Python 3.12 ou superior.")
    if args.acao == "verificar" and (args.dependencias or args.iniciar_dados):
        parser.error("A verificação não instala nem cria dados.")
    if (BASE / "AGENTS.override.md").is_file():
        raise ValueError("AGENTS.override.md tem precedência. Revise o arquivo local primeiro.")
    if not (BASE / "AGENTS.md").is_file():
        raise ValueError("Falta AGENTS.md na raiz.")
    arquivos, agentes, skills = compilar()
    if args.acao == "verificar":
        faltam, _ = planejar(arquivos)
        if faltam:
            raise ValueError(f"{len(faltam)} arquivos ausentes ou desatualizados. "
                             "Execute python ferramentas/codex_agencia.py sincronizar")
    else:
        lock = BASE / ".agencia-codex.lock"
        try:
            lock.touch(exist_ok=False)
        except FileExistsError:
            raise ValueError("Instalação em andamento. Confira o bloqueio local antes de repetir.")
        try:
            alterados, hashes = planejar(arquivos)
            sincronizar(arquivos, alterados, hashes)
            print(f"{len(alterados)} arquivos gravados, incluindo o índice se mudou.")
        finally:
            lock.unlink(missing_ok=True)
    print(f"Definições locais verificadas: {len(agentes)} agentes e {len(skills)} habilidades.", flush=True)
    if args.iniciar_dados:
        subprocess.run([sys.executable, "-B", str(BASE / "ferramentas/config.py"), "iniciar"], check=True)
    if args.dependencias:
        preparar_dependencias()
    diagnostico()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as erro:
        raise SystemExit(f"Agência: {erro}")
