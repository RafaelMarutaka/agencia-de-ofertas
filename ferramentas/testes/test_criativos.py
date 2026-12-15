"""Regressões locais. Execute com python -m unittest discover -s ferramentas/testes."""
import json
import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import criativos
import fundos
import oferta
import montagem
import video_hd
import roteiros


class TestCriativos(unittest.TestCase):
    def test_viral_relativo_e_abertura_observada(self):
        base = dict(plataforma="TikTok", views=900000, mediana_views_comparaveis=30000,
                    abertura="Tesoura cortando o tecido")
        dados = [dict(base, url="https://example.org/a"), dict(base, url="https://example.org/b", abertura=""),
                 dict(base, url="https://example.org/c", mediana_views_comparaveis=None),
                 dict(base, url="https://example.org/d", views=30000)]
        lista = criativos.ranking(dados)["plataformas"]["tiktok"]["aberturas_acima_da_mediana"]
        self.assertEqual([v["multiplo_views"] for v in lista], [30])

    def test_banco_tiktok_separa_direitos_e_nao_conta_repeticoes(self):
        busca = dict(termo="bolo", data="2026-12-01", resultado="triagem")
        videos = [dict(url=f"https://www.tiktok.com/@perfil/video/{i}", acao="bolo", angulo="A1",
                       conferido=True, uso_comercial=False) for i in range(50)]
        lote = dict(buscas=[busca], videos=videos)
        videos[0].update(uso_comercial=True, pais_origem="Brasil")
        resumo = fundos.resumir(lote)
        self.assertEqual((resumo["selecionados"], resumo["autorizados"], resumo["faltam"]), (50, 1, 0))
        with self.assertRaisesRegex(ValueError, "repetido"):
            fundos.resumir(dict(lote, videos=videos + [dict(videos[0], url=videos[0]["url"] + "?ref=outro")]))
        for alteracao in ({"url": "https://www.pexels.com/video/1"}, {"pais_origem": ""},
                          {"url": "https://www.tiktok.com.example.org/@x/video/123"}, {"conferido":False}):
            with self.subTest(alteracao=alteracao), self.assertRaises(ValueError):
                fundos.resumir(dict(lote, videos=[dict(videos[0], **alteracao)], lacuna="teste"))
        self.assertEqual(fundos.resumir(dict(lote, videos=videos[:10]))["faltam"], 40)
        with self.assertRaisesRegex(ValueError, "busca"):
            fundos.resumir(dict(lote, buscas=[]))

    def test_gerador_antes_dos_apoios(self):
        self.assertEqual(oferta.PARTES["fundos-tiktok"]["agente"], "criativos")
        self.assertIn("fundos-tiktok", oferta.PARTES["broll"]["deps"])
        self.assertIn("fundos-tiktok", oferta.PARTES["criativos"]["deps"])
        for estado in ("concluida", "em_andamento"):
            o = oferta.normalizar({"partes": {"criativos": {"estado": estado}}})
            self.assertEqual(o["partes"]["fundos-tiktok"]["estado"], "nao_se_aplica")
            oferta.marcar_dependentes(o, "copy-anuncios", "nova copy")
            self.assertEqual(o["partes"]["fundos-tiktok"]["estado"], "pendente")

    def test_geradores_dos_dois_mercados(self):
        base = Path(__file__).resolve().parents[2] / ".claude/skills"
        for n in ("criativos-white", "criativos-black", "producao-de-criativos", "producao-de-criativos-latam"):
            texto = (base / n / "SKILL.md").read_text("utf8")
            self.assertIn("fundos-tiktok.json", texto)
            self.assertIn("50 fundos", texto)
            self.assertIn("primeiro no TikTok", texto)

    def test_excecao_exclusiva_da_geracao_com_creditos(self):
        pago = dict(origem="geracao_creditos", uso_comercial=True, autorizacao_creditos=True,
                    servico="gerador", id_geracao="clipe-01")
        for w, h in ((1080, 1920), (1920, 1080), (2160, 3840)):
            video_hd.exigir_hd(dict(largura=w, altura=h), "vsl")
        for w, h in ((720, 1280), (1280, 720)):
            dados = dict(largura=w, altura=h)
            video_hd.exigir_hd(dados, "gerado", fonte=pago)
            for fonte in (None, dict(pago, origem="TikTok"), dict(pago, autorizacao_creditos=False),
                          dict(pago, id_geracao=""), dict(pago, servico="")):
                with self.assertRaises(ValueError):
                    video_hd.exigir_hd(dados, "fundo", fonte=fonte)
        for w, h in ((540, 960), (1080, 1080), (1920, 800), (900, 1600)):
            with self.assertRaises(ValueError):
                video_hd.exigir_hd(dict(largura=w, altura=h), "clipe", fonte=pago)

    @staticmethod
    def plano(**alterar):
        base = dict(consciencia="problema", sofisticacao=3, principio_hook="identificacao",
                    sinal_publico="Hipótese a partir da dúvida do primeiro uso",
                    sinal_mercado="Hipótese de repetição da promessa",
                    pergunta="Como faço a primeira etapa?", resposta_em="demonstracao",
                    provas=dict(mecanismo="Ficha 2", pos_cta="Ficha 3"))
        return dict(base, **alterar)

    def test_copy_aida_white_black_e_dois_ctas(self):
        o = dict(idioma="es-MX", canal="whatsapp")
        item = dict(peca="A1", voz="white", estrategia=self.plano(), micro_publico="principiantes", angulo="evitar desperdicio",
                    chamada_publico="primer corte", fonte_hook="debate", prova="página 4",
                    duracao_s=60, hook_s=8, produto="Guía", hook="¿Es tu primer corte de tela?", ponte="Mira esto.",
                    dor="La manga quedó corta.", mecanismo="La Guía indica el largo.",
                    demonstracao="Compara las tallas.", futuro="Elige antes de cortar.",
                    botao="Enviar mensaje", cta1="Toca Enviar mensaje.", pos_cta="También verás los puños.",
                    cta_final="Pulsa Enviar mensaje.")
        self.assertEqual(roteiros.conferir(item, o)["narracao"].count("Enviar mensaje"), 2)
        roteiros.conferir(dict(item, voz="black", friccao="Otro corte cuesta tela."), o)
        for alteracao in (dict(voz="black"), dict(hook_s=11), dict(pos_cta="Incluye bonos."),
                          dict(pos_cta=""), dict(cta_final="Más información"), dict(cta1=""),
                          dict(ponte="Enviar mensaje"), dict(prova=""), dict(estrutura="4-blocos")):
            with self.subTest(alteracao=alteracao), self.assertRaises(ValueError):
                roteiros.conferir(dict(item, **alteracao), o)

    def anuncio(self):
        return dict(peca="A1", voz="black", estrategia=self.plano(), micro_publico="gestantes", angulo="organização",
                    chamada_publico="Na gestação", fonte_hook="cena", prova="página 2",
                    duracao_s=60, hook_s=5, produto="Agenda", hook="Na gestação, mais uma lista?",
                    ponte="Listas soltas somem.", dor="É fácil perder prazos.",
                    mecanismo="A Agenda reúne tudo.", demonstracao="Olhe a lista e o calendário.",
                    futuro="Veja a semana.", friccao="Outra lista solta resolve?",
                    botao="Saiba mais", cta1="Toque em Saiba mais para assistir.",
                    pos_cta="O vídeo mostra como dividir tarefas.", cta_final="Toque em Saiba mais.")

    def test_sete_movimentos_ambas_as_vozes(self):
        for voz in ("black", "white"):
            item = dict(self.anuncio(), voz=voz, estrutura="7-movimentos", pedido_estrutura="formulário",
                        objecao="Funciona sem internet.", facilidade="Abra no celular.")
            del item["futuro"]
            texto = roteiros.conferir(item, {"canal":"vsl", "idioma":"pt"})["narracao"]
            self.assertEqual(texto.count("Saiba mais"), 2)
            self.assertEqual("Outra lista" in texto, voz == "black")
            self.assertLess(texto.index("internet"), texto.index("calendário"))
            for k in ("objecao", "facilidade", "chamada_publico", "angulo"):
                with self.assertRaises(ValueError):
                    roteiros.conferir(dict(item, **{k:""}), {})

    def test_vsl_um_hook_por_corpo_e_variacao_controlada(self):
        def conferir(*itens):
            saida = [roteiros.conferir(x, {"canal":"vsl", "idioma":"pt"}) for x in itens]
            roteiros.conferir_matriz(itens, saida)
        a = self.anuncio()
        conferir(a)
        b = dict(a, peca="A2", hook="Na gestação, onde guardar a lista?")
        c = dict(a, peca="A3", hook="No pós-parto, o que delegar?", chamada_publico="pós-parto",
                 micro_publico="puérperas", angulo="dividir tarefas")
        with self.assertRaisesRegex(ValueError, "chamada_publico"):
            conferir(dict(a, chamada_publico="puérperas"))
        with self.assertRaisesRegex(ValueError, "Um hook"):
            conferir(a,c)
        conferir(a, dict(c, ponte="Comece com as tarefas de casa."))
        with self.assertRaisesRegex(ValueError, "repetido"):
            conferir(a,b)
        t = dict(grupo="G1", origem="agente-21", controle="A1")
        conferir(dict(a, teste_abertura=t), dict(b, teste_abertura=t))
        with self.assertRaisesRegex(ValueError, "Preserve"):
            conferir(dict(a, teste_abertura=t), dict(c, teste_abertura=t))
        mesmo_angulo = dict(c, angulo=a["angulo"])
        with self.assertRaisesRegex(ValueError, "Preserve"):
            conferir(dict(a, teste_abertura=t), dict(mesmo_angulo, teste_abertura=t))
        lateral = dict(t, variavel="subpublico")
        conferir(dict(a, teste_abertura=lateral), dict(mesmo_angulo, teste_abertura=lateral))
        with self.assertRaisesRegex(ValueError, "chamada_publico"):
            conferir(dict(a, chamada_publico="Listas soltas"))
        with self.assertRaisesRegex(ValueError, "controle"):
            conferir(dict(a, teste_abertura=dict(t, controle="")))

    def comparar(self, a, b, var="gancho", controle="A1"):
        t = dict(grupo="G1", origem="agente-21", controle=controle, variavel=var)
        itens = [dict(a, teste_abertura=t), dict(b, peca="A2", teste_abertura=t)]
        saida = [roteiros.conferir(i, {"canal":"vsl", "idioma":"pt"}) for i in itens]
        roteiros.conferir_matriz(itens, saida)

    def test_variavel_precisa_mudar(self):
        a = self.anuncio()
        for abertura in (a["hook"], a["hook"].upper() + "!!!"):
            with self.assertRaisesRegex(ValueError, "repetida"):
                self.comparar(a, dict(a, hook=abertura))
        b = dict(a, hook="Na gestação, como planejar a semana?")
        with self.assertRaisesRegex(ValueError, "repetida"):
            self.comparar(a, b, "subpublico")
        with self.assertRaisesRegex(ValueError, "controle"):
            self.comparar(a, b, controle="A9")
        for k in ["duracao_s", "destino", "formato", "motivo", "ponte"]:
            with self.subTest(k=k), self.assertRaisesRegex(ValueError, "Preserve"):
                self.comparar(a, dict(b, **{k: 35 if k == "duracao_s" else "outra versão"}))

    def test_mercado_do_roteiro_precisa_conferir(self):
        for alteracao in (dict(idioma="es"), dict(canal="whatsapp")):
            with self.assertRaises(ValueError):
                roteiros.conferir(dict(self.anuncio(), **alteracao), dict(idioma="pt", canal="vsl"))

    def test_ponte_isolada(self):
        a = self.anuncio()
        b = dict(a, ponte="Veja como fica a segunda-feira.")
        self.comparar(a, b, "ponte")
        with self.assertRaisesRegex(ValueError, "Preserve"):
            self.comparar(a, dict(b, demonstracao="Veja o mês."), "ponte")

    def test_visual_exige_cena_distinta_e_audio_fixo(self):
        a = dict(self.anuncio(), cena_inicial="página em branco", familia_visual="agenda", audio_id="a1")
        b = dict(a, cena_inicial="calendário aberto")
        self.comparar(a, b, "visual")
        for alteracao in (dict(audio_id="a2"), dict(cena_inicial=a["cena_inicial"]), dict(ponte="Outra.")):
            with self.assertRaises(ValueError):
                self.comparar(a, dict(b, **alteracao), "visual")

    def test_controle_historico_da_mesma_oferta(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            arq = pasta / "10-anuncios/variacoes/controles/v1.json"
            arq.parent.mkdir(parents=True)
            o = dict(canal="vsl", idioma="pt")
            t = dict(grupo="g", origem="agente-21", controle="A1", versao="v1")
            b = dict(self.anuncio(), peca="B1", hook="Na gestação, como planejar?", teste_abertura=t)
            lote = pasta / "10-anuncios/roteiros.json"
            lote.write_text(json.dumps([b]), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "pendente"):
                roteiros.lote(pasta, o, exigir_texto=False)
            doc = dict(o, oferta=pasta.name, versao="v1", roteiro=self.anuncio())
            arq.write_text(json.dumps(doc), encoding="utf8")
            self.assertEqual(roteiros.lote(pasta, o, exigir_texto=False)[0]["peca"], "B1")
            legado = dict(doc["roteiro"])
            ficha = legado.pop("estrategia")
            arq.write_text(json.dumps(dict(doc, roteiro=legado)), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "estrategia"):
                roteiros.lote(pasta, o, exigir_texto=False)
            arq.write_text(json.dumps(dict(doc, roteiro=legado, estrategia_legado=ficha)), encoding="utf8")
            self.assertEqual(roteiros.lote(pasta, o, exigir_texto=False)[0]["peca"], "B1")
            for k in ("oferta", "versao", "idioma", "canal"):
                arq.write_text(json.dumps(dict(doc, **{k:"outra"})), encoding="utf8")
                with self.assertRaises(ValueError):
                    roteiros.lote(pasta, o, exigir_texto=False)
            t["versao"] = "../v1"
            lote.write_text(json.dumps([b]), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "versão local"):
                roteiros.lote(pasta, o, exigir_texto=False)

    def test_exemplo_publicado_do_roteiro(self):
        guia = Path(__file__).resolve().parents[2] / "referencias/producao-hd.md"
        exemplo = guia.read_text(encoding="utf8").split("## Validação do lote", 1)[1]
        item, = json.loads(exemplo.split("```json", 1)[1].split("```", 1)[0])
        item.update(fonte_hook="Abertura orgânica 1", prova="Ficha de ponto")
        r = roteiros.conferir(item, dict(canal="whatsapp", idioma="pt"))
        self.assertEqual(r["estrategia"]["resposta_em"], "demonstracao")
        self.assertEqual(r["narracao"].count("Enviar mensagem"), 2)

    def test_classificacao_exige_justificativa_e_provas(self):
        a = self.anuncio()
        for alteracao in (dict(consciencia="quente"), dict(sofisticacao=True), dict(sofisticacao=0),
                          dict(sofisticacao=6), dict(sofisticacao="3"), dict(principio_hook="viral"),
                          dict(sinal_publico=""), dict(sinal_mercado="<pendente>"), dict(pergunta=""),
                          dict(resposta_em="cta_final"), dict(resposta_em="objecao"),
                          dict(provas={"mecanismo":"p. 3"}), dict(principio_hook="historia"),
                          dict(provas={"mecanismo":"p. 3", "pos_cta":"p. 4", "inexistente":"p. 5"})):
            with self.subTest(alteracao=alteracao), self.assertRaises(ValueError):
                roteiros.conferir(dict(a, estrategia=self.plano(**alteracao)), dict(canal="vsl", idioma="pt"))
        with self.assertRaisesRegex(ValueError, "estrategia"):
            roteiros.conferir(dict(a, estrategia=None), dict(canal="vsl", idioma="pt"))

    def test_principios_e_revisao_fora_da_fala(self):
        a = self.anuncio()
        for nome in roteiros.PRINCIPIOS:
            plano = self.plano(principio_hook=nome)
            plano["provas"]["hook"] = "Exemplo autorizado na ficha 1"
            r = roteiros.conferir(dict(a, estrategia=plano, ponte="Olha aqui. Viu a data?"), dict(canal="vsl", idioma="pt"))
            self.assertEqual([x["frase"] for x in r["revisar"] if x["bloco"] == "ponte"],
                             ["Olha aqui.", "Viu a data?"])
            self.assertNotIn("Hipótese", r["narracao"])
            self.assertNotIn("ficha 1", r["narracao"])
            self.assertEqual(r["narracao"], " ".join(x["frase"] for x in r["revisar"]))

    def test_consciencia_exige_abertura_diferente_e_mercado_fixo(self):
        a = self.anuncio()
        b = dict(a, hook="Na gestação, qual agenda usar?", estrategia=self.plano(consciencia="solucao"))
        self.comparar(a, b, "consciencia")
        with self.assertRaisesRegex(ValueError, "Preserve"):
            self.comparar(a, b, "gancho")
        for alteracao in (dict(hook=a["hook"]), dict(estrategia=a["estrategia"]),
                          dict(estrategia=self.plano(consciencia="produto", sofisticacao=4)),
                          dict(ponte="Mudou a ligação."), dict(chamada_publico="gestação")):
            with self.subTest(alteracao=alteracao), self.assertRaises(ValueError):
                self.comparar(a, dict(b, **alteracao), "consciencia")

    def test_matriz_de_descoberta_por_estagio(self):
        a = self.anuncio()
        b = dict(a, peca="A2", hook="Na gestação, qual agenda usar?", ponte="Veja o calendário.")
        def conferir(plano):
            itens = [a, dict(b, estrategia=plano)]
            roteiros.conferir_matriz(itens, [roteiros.conferir(x, dict(canal="vsl", idioma="pt")) for x in itens])
        conferir(self.plano(consciencia="solucao"))
        conferir(self.plano(sofisticacao=4))
        with self.assertRaisesRegex(ValueError, "repetido"):
            conferir(self.plano(principio_hook="curiosidade"))

    def test_classificacao_organica_preserva_sinal_original(self):
        video = dict(plataforma="TikTok", url="https://example.org/um", views=30,
                     mediana_views_comparaveis=10, abertura="Uma tela", principio_hook="contraste")
        with self.assertRaisesRegex(ValueError, "hipotese_hook"):
            criativos.ranking([video])
        recebido = criativos.ranking([dict(video, hipotese_hook="Mostra a diferença")])
        self.assertIn("contraste", json.dumps(recebido))
        with self.assertRaisesRegex(ValueError, "principio_hook"):
            criativos.ranking([dict(video, principio_hook="viral")])

    def test_legado_so_na_releitura_explicita(self):
        from tempfile import TemporaryDirectory
        antigo = self.anuncio()
        del antigo["estrategia"]
        with TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            arq = pasta / "10-anuncios/roteiros.json"
            arq.parent.mkdir()
            arq.write_text(json.dumps([antigo]), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "estrategia"):
                roteiros.lote(pasta, dict(canal="vsl", idioma="pt"), exigir_texto=False)
            r = roteiros.lote(pasta, dict(canal="vsl", idioma="pt"), exigir_texto=False, aceitar_legado=True)
            self.assertIsNone(r[0]["estrategia"])
            arq.write_text(json.dumps([antigo, self.anuncio()]), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "estrategia"):
                roteiros.lote(pasta, dict(canal="vsl", idioma="pt"), exigir_texto=False, aceitar_legado=True)

    def test_minimo_50_arquivos_validos_distintos(self):
        raiz = Path(__file__).resolve().parent
        banco = dict(buscas=[dict(termo="molde", data="2026-12-01", resultado="simulação")],
            videos=[dict(url=f"https://www.tiktok.com/@teste/video/{i}", acao="corte", angulo="A",
                conferido=True, uso_comercial=True, pais_origem="Brasil", limpo=True, qualidade_aprovada=True,
                arquivo=f"biblioteca-cenas/{i}.mp4", inicio_s=0, fim_s=1) for i in range(50)])
        def medir(f):
            return dict(sha256=f.name, largura=1080, altura=1920, duracao_s=2)
        with patch.object(Path, "is_file", return_value=True), patch.object(Path, "read_text",
                side_effect=lambda *a, **kw: json.dumps(banco)), patch.object(video_hd, "analisar", side_effect=medir):
            self.assertEqual(fundos.exigir_banco(raiz)["sem_familia"], 50)
            for v in banco["videos"]:
                v["familia_visual"] = "Corte"
            resumo = fundos.exigir_banco(raiz)
            self.assertEqual((resumo["aprovados"], resumo["familias_visuais"], resumo["sem_familia"]), (50, 1, 0))
            for alteracao in (dict(uso_comercial=False), dict(limpo=False), dict(qualidade_aprovada=False),
                              dict(arquivo="biblioteca-cenas/1.mp4"), dict(fim_s=3)):
                original = banco["videos"][0]
                banco["videos"][0] = dict(original, **alteracao)
                with self.subTest(alteracao=alteracao), self.assertRaisesRegex(ValueError, "49/50"):
                    fundos.exigir_banco(raiz)
                banco["videos"][0] = original

    def test_buscas(self):
        urls = criativos.buscar(" mão & tecido ")
        self.assertEqual(list(urls), ["TikTok", "Pexels", "Pixabay", "Mixkit"])
        self.assertEqual(urls["TikTok"], "https://www.tiktok.com/search?q=m%C3%A3o%20%26%20tecido")
        self.assertTrue(all("%26" in v and " " not in v for v in urls.values()))
        with self.assertRaises(ValueError):
            criativos.buscar(" ")

    def test_montagem_recusa_arquivo_de_imagem(self):
        base = Path(__file__).resolve().parent
        with patch.object(video_hd, "analisar", return_value=dict(largura=1080, altura=1920)), patch.object(oferta, "carregar", return_value={}), patch.object(
            oferta, "pasta", return_value=base
        ), patch.object(Path, "exists", return_value=True), patch.object(
            Path, "is_file", return_value=True
        ), patch.object(Path, "write_text"), patch.object(Path, "read_text") as ler:
            for arquivo, recusar in [("foto.JPG", True), ("animacao.gif", True),
                                     ("capa.png", True), ("corte.mp4", False)]:
                ler.return_value = json.dumps({"anuncios": [{"id": "A1", "arquivo": arquivo}]})
                with patch.object(Path, "stat", return_value=Path(__file__).stat()):
                    erros = montagem.montar("teste")[2]
                self.assertEqual(any("entregue vídeo" in e for e in erros), recusar)

    def test_abertura_em_ambos_os_mercados(self):
        raiz = Path(__file__).resolve().parents[2]
        for d in ("producao-de-criativos", "producao-de-criativos-latam"):
            ref = raiz / ".claude" / "skills" / d / "references"
            guia = (ref / "etapa-materiais.md").read_text(encoding="utf-8")
            self.assertIn("ação visível desde 0 s", guia)
            self.assertIn("primeiro no TikTok", guia)
            self.assertNotIn("cena de abertura quando nenhum fundo", guia)
            self.assertIn("0 s", (ref / "etapa-conferencia.md").read_text(encoding="utf-8"))

    def test_rankings_independentes(self):
        a = dict(plataforma="TikTok", url="https://example.org/1", views=1000,
                 likes=10, comentarios=4, compartilhamentos=1, seguidores=20)
        b = dict(plataforma="TikTok", url="https://example.org/2", views=400, likes=60)
        c = dict(plataforma="Reels", url="https://example.org/3", views=0)
        r = criativos.ranking([b, a, dict(a, url=a["url"] + "?src=feed"), c])
        self.assertEqual(len(r["repetidos"]), 1)
        tt = r["plataformas"]["tiktok"]
        self.assertEqual(tt["amostra"], 2)
        self.assertEqual(tt["views"][0]["views_por_seguidor"], 50)
        self.assertEqual(tt["views"][0]["interacao_pct"], 1.5)
        self.assertEqual(tt["likes"][0]["curtidas_pct"], 15)
        self.assertIsNone(tt["likes"][0]["interacao_pct"])
        self.assertEqual(r["plataformas"]["reels"]["likes"], [])
        self.assertIsNone(r["plataformas"]["reels"]["views"][0]["curtidas_pct"])

    def test_contagem_e_limite(self):
        video = dict(plataforma="Shorts", url="https://www.youtube.com/watch?v=")
        r = criativos.ranking([dict(video, url=video["url"] + str(i), views=i) for i in range(12)])
        self.assertEqual([x["views"] for x in r["plataformas"]["shorts"]["views"]], list(range(11, 1, -1)))
        for v in (-1, "2k", True, 2.5):
            with self.assertRaises(ValueError):
                criativos.ranking([dict(video, views=v)])

    def test_compatibilidade(self):
        for estado in ("pendente", "concluida", "em_andamento"):
            o = oferta.normalizar({"partes": {"criativos": {"estado": estado}}})
            parte = o["partes"]["broll"]
            self.assertEqual(parte["agente"], "diretor-de-brolls")
            self.assertEqual(parte["estado"], "pendente" if estado == "pendente" else "nao_se_aplica")
            self.assertIn("broll", oferta.dependentes("copy-anuncios"))
            self.assertIn("criativos", oferta.dependentes("broll"))
            self.assertEqual(oferta.normalizar(o)["partes"]["criativos"]["estado"], estado)

    def test_manifesto(self):
        raiz = Path(__file__).resolve().parent
        pasta = raiz / "ofertas" / "teste"
        a = dict(peca="A1", fala="agulha", arquivo="biblioteca-cenas/a.mp4", autor="Equipe",
                 origem="próprio", pais_origem="Brasil", uso_comercial=True,
                 conferido_em="2026-12-01", inicio_s=1, fim_s=4)
        with patch.object(Path, "is_file", return_value=True), patch.object(
            video_hd, "analisar", return_value=dict(sha256="x", duracao_s=4, largura=1080, altura=1920)
        ):
            r = criativos.conferir([a, dict(a, arquivo="biblioteca-cenas/b.mp4")], raiz, pasta)
            self.assertEqual(r["arquivos_unicos"], 1)
            self.assertTrue(r["cortes"][1]["duplicado_de"])
            for mod in (dict(arquivo="../a.mp4"), dict(arquivo="ofertas/outra/a.mp4"),
                        dict(uso_comercial=False), dict(pais_origem=""), dict(inicio_s=4),
                        dict(fim_s=4.1), dict(inicio_s=-1), dict(fim_s=float("nan"))):
                with self.assertRaises(ValueError):
                    criativos.conferir([dict(a, **mod)], raiz, pasta)


if __name__ == "__main__":
    unittest.main()
