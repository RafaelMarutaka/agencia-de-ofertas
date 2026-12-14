"""Contrato da narração de anúncios. A revisão factual e a leitura em voz alta são do 30."""
import json
import re


def campo(obj, chave):
    s = obj.get(chave)
    if not isinstance(s, str) or not s.strip() or s.strip().startswith("<"):
        raise ValueError(f"Preencha {chave} no roteiro.")
    return " ".join(s.split())


def botao_padrao(o):
    idioma = (o.get("idioma") or "").lower().split("-")[0]
    x1 = o.get("canal") == "whatsapp"
    if idioma == "es":
        return "Enviar mensaje" if x1 else "Más información"
    if idioma == "pt":
        return "Enviar mensagem" if x1 else "Saiba mais"
    return None


CONSCIENCIAS = ("inconsciente", "problema", "solucao", "produto", "decisao")
PRINCIPIOS = (
    "interesse", "novidade", "curiosidade", "identificacao", "beneficio",
    "demonstracao", "facilidade", "contraste", "descoberta", "historia",
)


def principio(dados):
    nome = campo(dados, "principio_hook")
    if nome not in PRINCIPIOS:
        raise ValueError("Escolha principio_hook entre " + ", ".join(PRINCIPIOS))
    return nome


def estrategia(item, blocos):
    """Valida a ficha fora do áudio. O revisor ainda precisa abrir cada evidência."""
    plano = item.get("estrategia")
    if not isinstance(plano, dict):
        raise ValueError("Preencha estrategia conforme referencias/cinco-classicos.md.")
    nivel = campo(plano, "consciencia")
    if nivel not in CONSCIENCIAS:
        raise ValueError("Escolha consciencia entre " + ", ".join(CONSCIENCIAS))
    etapa = plano.get("sofisticacao")
    if type(etapa) is not int or not 1 <= etapa <= 5:
        raise ValueError("sofisticacao deve ser um inteiro de 1 a 5.")
    dados = {"consciencia": nivel, "sofisticacao": etapa, "principio_hook": principio(plano)}
    for k in ("sinal_publico", "sinal_mercado", "pergunta", "resposta_em"):
        dados[k] = campo(plano, k)
    ordem = list(blocos)
    if dados["resposta_em"] not in ordem[1:ordem.index("cta1")]:
        raise ValueError("Indique em resposta_em o bloco que resolve o gancho antes do CTA 1.")
    provas = plano.get("provas")
    if not isinstance(provas, dict) or not {"mecanismo", "pos_cta"} <= provas.keys():
        raise ValueError("Ligue mecanismo e pos_cta às fontes em estrategia.provas.")
    if set(provas) - blocos.keys():
        raise ValueError("Há provas para blocos ausentes nesta narração.")
    dados["provas"] = {k: campo(provas, k) for k in provas}
    if dados["principio_hook"] in ("novidade", "historia") and "hook" not in provas:
        raise ValueError("Inclua em provas.hook a fonte da novidade ou da história real.")
    return dados


def frases_para_revisar(blocos):
    """A segmentação é auxiliar. A revisão humana resolve abreviaturas e pausas."""
    return [{"bloco": nome, "frase": frase} for nome, texto in blocos.items()
            for frase in re.split(r"(?<=[.!?…])\s+", texto)]


def conferir(item, o, *, aceitar_legado=False):
    voz = campo(item, "voz").lower()
    if voz not in ("white", "black"):
        raise ValueError("Escolha White ou Black.")
    estilo = item.get("estrutura", "aida")
    if estilo not in ("aida", "4-blocos", "7-movimentos", "anuncio-vsl"):
        raise ValueError("Estrutura de anúncio desconhecida.")
    if estilo in ("4-blocos", "7-movimentos"):
        campo(item, "pedido_estrutura")
    publico = campo(item, "micro_publico")
    angulo = campo(item, "angulo")
    chamada = campo(item, "chamada_publico")
    if publico.casefold() == angulo.casefold():
        raise ValueError("Separe subpúblico (quem) de ângulo (por que interessa).")
    abertura = campo(item, "hook")
    if not re.search(r"(?<!\w)" + re.escape(chamada) + r"(?!\w)", abertura, re.I):
        raise ValueError("Cite o subpúblico ou a situação no hook e registre o trecho em chamada_publico.")
    campo(item, "fonte_hook")
    campo(item, "prova")
    botao = campo(item, "botao")
    padrao = botao_padrao(o)
    if not padrao or padrao.casefold() != botao.casefold():
        campo(item, "botao_confirmado_na_ficha")
    for k in ("idioma", "canal"):
        if k in item and o.get(k) and campo(item, k) != o[k]:
            raise ValueError(f"Confira {k} do roteiro com a oferta.")
    duracao = item.get("duracao_s")
    tempo = item.get("hook_s")
    if type(duracao) not in (int, float) or not 0 < duracao <= 180:
        raise ValueError("Indique duração do anúncio em segundos, até 180.")
    if type(tempo) not in (int, float) or not 0 < tempo <= 10 or tempo >= duracao:
        raise ValueError("Hook precisa caber nos primeiros 10 segundos.")
    nomes = ["hook", "ponte", "dor", "mecanismo", "demonstracao", "futuro"]
    if estilo == "7-movimentos":
        # Ponte e dor formam a conexão. CTA, descoberta e CTA final formam o fechamento.
        nomes = ["hook", "ponte", "dor", "mecanismo", "objecao", "demonstracao", "facilidade"]
    if voz == "black":
        nomes.append("friccao")
    nomes.extend(["cta1", "pos_cta", "cta_final"])
    blocos = {nome: campo(item, nome) for nome in nomes}
    produto = campo(item, "produto")
    if produto.casefold() not in blocos["mecanismo"].casefold():
        raise ValueError("Diga o nome do produto no mecanismo.")
    if re.search(r"\b(b[oôó]nus|bonos?|brindes?|pre[çc]o|precio|price|upsell)\b|[$€£]", blocos["pos_cta"], re.I):
        raise ValueError("Pós-CTA deve trazer outro uso do produto principal, sem bônus ou preço.")
    if blocos["pos_cta"].casefold() in {blocos[k].casefold() for k in nomes[:-3]}:
        raise ValueError("O pós-CTA deve revelar algo novo.")
    for k, bloco in blocos.items():
        if bloco.casefold().count(botao.casefold()) != int(k in ("cta1", "cta_final")):
            raise ValueError(f"Use o botão {botao} uma vez em cada um dos dois CTAs. Confira {k}.")
    narracao = " ".join(blocos.values())
    plano = None if aceitar_legado and "estrategia" not in item else estrategia(item, blocos)
    return {"peca": campo(item, "peca"), "narracao": narracao, "palavras": len(narracao.split()),
            "micro_publico": publico, "angulo": angulo, "chamada_publico": chamada,
            "estrutura": estilo, "voz": voz, "duracao_s": duracao, "estrategia": plano,
            "prova": campo(item, "prova"), "revisar": frases_para_revisar(blocos)}


def _chave(texto):
    """Uma troca de pontuação, caixa ou espaço não cria uma nova hipótese."""
    return " ".join(re.findall(r"[^\W_]+", texto.casefold()))


def _historico(pasta, oferta, versao, controle):
    if pasta is None or not re.fullmatch(r"[a-zA-Z0-9_-]{1,80}", versao):
        raise ValueError("Informe uma versão local válida do controle.")
    arq = (pasta / "10-anuncios" / "variacoes" / "controles" / (versao + ".json")).resolve()
    if not arq.is_relative_to(pasta.resolve()) or not arq.is_file():
        raise ValueError("Comparação pendente. Controle histórico indisponível.")
    doc = json.loads(arq.read_text("utf-8-sig"))
    if (not isinstance(doc, dict) or doc.get("oferta") != pasta.name
            or doc.get("versao") != versao or not isinstance(doc.get("roteiro"), dict)
            or any(campo(doc, k) != campo(oferta, k) for k in ("canal", "idioma"))):
        raise ValueError("Confira oferta, versão, canal e idioma do controle.")
    item = doc["roteiro"]
    if "estrategia" not in item:
        # Classificação retrospectiva no registro, sem reescrever a fala do controle.
        item = dict(item, estrategia=doc.get("estrategia_legado"))
    r = conferir(item, oferta)
    if r["peca"] != controle:
        raise ValueError("ID do controle histórico divergente.")
    return item, r


def _assinatura(item, r, variavel):
    # Compare blocos completos. Recortar a narração pelo tamanho do hook perde
    # fronteiras e impediria testar apenas a ponte.
    campos = ["hook", "ponte", "dor", "mecanismo", "demonstracao", "cta1", "pos_cta", "cta_final"]
    campos += ["objecao", "facilidade"] if r["estrutura"] == "7-movimentos" else ["futuro"]
    if r["voz"] == "black":
        campos.append("friccao")
    livre = {"ponte": "ponte", "visual": "cena_inicial"}.get(variavel, "hook")
    fixos = [r["voz"], r["estrutura"], r["duracao_s"], r["angulo"].casefold()]
    fixos += [campo(item, k).casefold() for k in campos + ["botao", "produto"] if k != livre]
    for k in ("canal", "idioma", "formato", "destino", "motivo", "cena_inicial", "familia_visual", "audio_id"):
        if variavel == "visual" and k in ("cena_inicial", "familia_visual"):
            continue
        fixos.append(campo(item, k).casefold() if k in item else None)
    if variavel == "visual":
        campo(item, "audio_id")
        campo(item, "familia_visual")
    plano = r["estrategia"]
    if plano:
        fixos.append(plano["sofisticacao"])
        if variavel != "consciencia":
            fixos.append(plano["consciencia"])
        if variavel != "gancho":
            fixos.append(plano["principio_hook"])
    if variavel != "subpublico":
        fixos.append(_chave(r["micro_publico"]))
    if variavel in ("ponte", "visual", "consciencia"):
        fixos.append(r["chamada_publico"].casefold())
    mudancas = [_chave(campo(item, livre))]
    if variavel == "subpublico":
        mudancas.extend([_chave(r["micro_publico"]), _chave(r["chamada_publico"])])
    if variavel == "consciencia":
        if not plano:
            raise ValueError("Um teste de consciencia requer estratégia por peça.")
        mudancas.append(plano["consciencia"])
    return fixos, mudancas


def conferir_matriz(itens, saida, *, pasta=None, oferta=None):
    """Separe descoberta, pedido de versões e comparação com controle identificado."""
    conceitos, corpos, grupos = set(), {}, {}
    for item, r in zip(itens, saida, strict=True):
        publico = _chave(r["micro_publico"])
        angulo = _chave(r["angulo"])
        corpo = r["narracao"][len(campo(item, "hook")):].strip().casefold()
        teste = item.get("teste_abertura")
        grupo = None
        if teste is None:
            plano = r["estrategia"] or {}
            conceito = (publico, angulo, r["voz"], plano.get("consciencia"), plano.get("sofisticacao"))
            if conceito in conceitos:
                raise ValueError("Conceito repetido. Confira público, ângulo, voz e estágio ou registre o teste.")
            conceitos.add(conceito)
        else:
            if not isinstance(teste, dict):
                raise ValueError("Indique o grupo do teste e sua origem.")
            grupo = campo(teste, "grupo")
            origem = campo(teste, "origem")
            if origem not in ("pedido", "agente-21"):
                raise ValueError("Variações exigem pedido explícito ou teste do agente 21.")
            ref = campo(teste, "controle" if origem == "agente-21" else "pedido")
            variavel = teste.get("variavel", "gancho")
            if variavel not in ("gancho", "subpublico", "consciencia", "ponte", "visual"):
                raise ValueError("Escolha gancho, subpublico, consciencia, ponte ou visual.")
            versao = campo(teste, "versao") if "versao" in teste else None
            if versao and origem != "agente-21":
                raise ValueError("A versão histórica requer controle do agente 21.")
            chave = (origem, ref, variavel, versao)
            contrato, membros = grupos.setdefault(grupo, (chave, []))
            if contrato != chave:
                raise ValueError("Preserve origem, controle, versão e variável no grupo.")
            membros.append((item, r))
        if corpo in corpos and (grupo is None or corpos[corpo] != grupo):
            raise ValueError("Um hook por corpo na criação inicial, inclusive para VSL.")
        corpos[corpo] = grupo

    for (origem, ref, variavel, versao), membros in grupos.values():
        if origem == "agente-21":
            if versao:
                if any(r["peca"] == ref for r in saida):
                    raise ValueError("Não reutilize o ID do controle histórico no lote.")
                membros.insert(0, _historico(pasta, oferta or {}, versao, ref))
            elif sum(r["peca"] == ref for _, r in membros) != 1:
                raise ValueError("Comparação pendente. Identifique o controle no grupo ou informe sua versão.")
        if len(membros) < 2:
            raise ValueError("Inclua ao menos uma variação além da referência.")
        base = None
        vistos = set()
        for item, r in membros:
            fixos, mudancas = _assinatura(item, r, variavel)
            if base is not None and fixos != base:
                raise ValueError("Preserve os campos fixos, inclusive a duração, ou registre novo conceito.")
            base = fixos
            for indice, valor in enumerate(mudancas):
                if not valor or (indice, valor) in vistos:
                    raise ValueError(f"Variação de {variavel} repetida. Mude de fato a variável e sua chamada.")
                vistos.add((indice, valor))


def lote(pasta, o, *, exigir_texto=True, aceitar_legado=False):
    raiz = pasta / "10-anuncios"
    arq = raiz / "roteiros.json"
    if not arq.resolve().is_relative_to(pasta.resolve()) or not arq.is_file():
        raise ValueError("Falta 10-anuncios/roteiros.json.")
    itens = json.loads(arq.read_text("utf-8-sig"))
    if not isinstance(itens, list) or not itens or not all(isinstance(x, dict) for x in itens):
        raise ValueError("Informe uma lista de roteiros.")
    # Só a conferência final de lotes antigos inteiros pode ler o formato anterior.
    legado = aceitar_legado and not any("estrategia" in x for x in itens)
    saida = [conferir(x, o, aceitar_legado=legado) for x in itens]
    if len({x["peca"] for x in saida}) != len(saida):
        raise ValueError("ID de roteiro repetido.")
    conferir_matriz(itens, saida, pasta=pasta, oferta=o)
    if exigir_texto:
        texto = " ".join((raiz / "copy-anuncios.md").read_text("utf-8-sig").split())
        for r in saida:
            if r["peca"] not in texto or r["narracao"] not in texto:
                raise ValueError(f"Confira ID e narração de {r['peca']} em copy-anuncios.md.")
    return saida
