"""Passagens de estado em um diretório privado temporário."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import os
import re
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "ferramentas"))
import criativos
import codex_agencia
import roteiros
import video_hd
import jornada
import montagem
import oferta


class Fluxo(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        env = patch.dict(os.environ, AGENCIA_DADOS=tmp.name)
        env.start()
        self.addCleanup(env.stop)
        self.enterContext(redirect_stdout(StringIO()))
        self.enterContext(redirect_stderr(StringIO()))
        self.cmd("nova")
        self.base = oferta.pasta("local")

    def cmd(self, acao, *args):
        oferta.main([acao, "local", *args])

    def gravar(self, caminho, valor="exemplo"):
        (self.base / caminho).write_text(valor, encoding="utf8")

    def concluir(self, parte, caminho):
        self.gravar(caminho)
        self.cmd("fase", parte, "concluida")

    def preparar(self):
        self.cmd("escolha", "referencia", "primeira")
        self.concluir("raio-x", "02-raio-x/raio-x.md")
        self.concluir("modelagens", "03-modelagens/modelagens.md")
        self.cmd("escolha", "modelagem", "10")
        self.gravar("03-modelagens/escolhida.md", "dez")
        self.concluir("gps", "04-gps/gps.md")

    def test_windows(self):
        for nome in ("NUL", "con.txt", "COM1", "lpt2.md"):
            with self.assertRaises(SystemExit):
                oferta.pasta(nome)
        self.assertEqual(self.base.name, "local")

    def test_barreiras_com_e_sem_canal(self):
        for canal in ("direct", "tsl", "vsl", "whatsapp"):
            oferta.main(["nova", canal, "--canal", canal])
            antes = oferta.carregar(canal)
            for acao, *args in [
                ("aprovar", "ficha"), ("aprovar", "modelagem-escolhida"),
                ("fase", "raio-x", "nao_se_aplica"), ("fase", "referencia", "concluida"),
                ("fase", "checkout", "bloqueada"), ("fase", "pagina", "em_andamento"),
                ("fase", "gps", "concluida"), ("versao", "copy-anuncios", "--motivo", "teste"),
                ("escolha", "modelagem", "3"), ("escolha", "referencia", " "),
                ("escolha", "referencia", "A", "--delegada", "--motivo", " "),
                ("aprovar", "inexistente"), ("campanha", "--id", " "),
            ]:
                with self.subTest(canal=canal, acao=acao, args=args), self.assertRaises(SystemExit):
                    oferta.main([acao, canal, *args])
            self.assertEqual(oferta.carregar(canal), antes)

    def test_escolha_delegada_limites_e_arquivo_anterior(self):
        self.preparar()
        for n in ("0", "-1", "11", "x"):
            with self.assertRaisesRegex(SystemExit, "1 a 10"):
                self.cmd("escolha", "modelagem", n)
        self.cmd("escolha", "modelagem", "1", "--delegada", "--motivo", "Demonstração simples")
        self.gravar("03-modelagens/escolhida.md", "um")
        o = oferta.carregar("local")
        self.assertEqual(o["decisoes"]["modelagem"]["motivo"], "Demonstração simples")
        self.assertEqual(o["partes"]["gps"]["estado"], "desatualizada")
        antigo = self.base / "_versoes/modelagem-escolhida/v1/03-modelagens/escolhida.md"
        self.assertEqual(antigo.read_text("utf8"), "dez")
        self.gravar("01-referencia/referencia.md", "primeira")
        self.cmd("escolha", "referencia", "segunda")
        self.assertEqual((self.base / "_versoes/referencia/v1/01-referencia/referencia.md").read_text("utf8"), "primeira")

    def test_paralelismo_e_reabertura(self):
        self.preparar()
        with self.assertRaisesRegex(SystemExit, "ficha.md"):
            self.cmd("aprovar", "ficha")
        self.gravar("05-ficha/ficha.md")
        with self.assertRaisesRegex(SystemExit, "aprovar"):
            self.cmd("fase", "ficha", "aprovada")
        self.cmd("aprovar", "ficha")
        self.cmd("fase", "checkout", "bloqueada", "--bloqueio", "falta checkout.plataforma_padrao")
        self.cmd("fase", "pagina", "em_andamento")
        self.concluir("plano-de-midia", "11-campanha/plano-de-midia.md")
        with self.assertRaisesRegex(SystemExit, "organico"):
            self.cmd("fase", "copy-anuncios", "concluida")
        self.concluir("checkout", "08-checkout/checkout.md")
        with self.assertRaisesRegex(SystemExit, "index.html"):
            self.cmd("fase", "pagina", "concluida")
        self.cmd("fase", "gps", "em_andamento")
        self.assertEqual(oferta.carregar("local")["partes"]["ficha"]["estado"], "desatualizada")

    def test_pacote_nao_escrito_antes_da_revisao(self):
        with self.assertRaisesRegex(SystemExit, "revisao"):
            montagem.main(["local", "--registrar"])
        self.assertFalse((self.base / "11-campanha/montagem-manual.md").exists())
        self.cmd("campanha", "--id", "99", "--rascunho")
        o = oferta.carregar("local")
        self.assertFalse(oferta.campanhas_vinculadas(o))
        self.assertEqual(o["rascunhos"]["99"]["estado"], "DRAFT")

    def test_instrucoes_de_troca_e_rascunho(self):
        guia = (BASE / ".claude/skills/nova-oferta/SKILL.md").read_text("utf8")
        self.assertIn("antes de substituir o arquivo", guia)
        self.assertIn("Ativar exige ordem explícita", guia)
        agente = (BASE / ".claude/agents/03-gerador-de-ideias.md").read_text("utf8")
        self.assertLess(agente.index("modelagens concluida"), agente.index("modelagem-escolhida aguardando"))
        self.assertIn("Só depois do sucesso copie", agente)

    def test_jornada_so_libera_itens_confirmados(self):
        self.preparar()
        self.gravar("03-modelagens/escolhida.md", "### Bônus\n1. Guia descartado")
        self.gravar("05-ficha/ficha.md", "### Bônus\n1. Guia de linhas\n2. Calendário\n3. Tabela de medidas\n"
                    "## Escada\n- Order bump:\n- Upsell: Aula extra\n- Downsell:")
        self.cmd("preco", "--plano", "completo", "--valor", "R$ 20")
        jornada.main(["carregar", "local"])
        with self.assertRaisesRegex(SystemExit, "não foi aprovada"):
            jornada.main(["para-checkout", "local"])
        self.cmd("aprovar", "ficha")
        for rodada in range(2):
            with redirect_stdout(StringIO()) as out:
                jornada.main(["para-checkout", "local"])
            for nome in ("Guia de linhas", "Calendário", "Tabela de medidas", "Aula extra"):
                self.assertIn(nome, out.getvalue())
            self.assertNotIn("Guia descartado", out.getvalue())
            jornada.main(["carregar", "local"])
        self.cmd("preco", "--plano", "completo", "--valor", "R$ 25")
        with self.assertRaises(SystemExit):
            jornada.main(["para-checkout", "local"])

    def test_acesso_nao_sobrevive_a_troca(self):
        self.cmd("material", "--tipo", "produto", "--link", "https://example.invalid/v1")
        for args in [("--link", "inválido", "--acesso-testado"), ("--link", "https://example.invalid")]:
            with self.assertRaises(SystemExit):
                self.cmd("entrega", "verificada", *args)
        for mudanca in [("material", "--tipo", "produto", "--link", "https://example.invalid/v2"),
                        ("link", "--nome", "entrega", "--status", "inativo"), ("entrega", "final")]:
            self.cmd("entrega", "verificada", "--link", "https://example.invalid/acesso", "--acesso-testado")
            self.cmd(*mudanca)
            o = oferta.carregar("local")
            self.assertNotIn("entrega_verificada", o["entrega"])
            self.assertFalse(any(l["nome"] == "entrega" and l["status"] == "ativo" for l in o["links"]))

    def copy_pronta(self):
        item = dict(peca="A1", voz="white", micro_publico="primeiro lote", angulo="teste do ponto",
                    chamada_publico="primeiro lote", fonte_hook="amostra local",
                    prova="página 3", botao="Saiba mais", botao_confirmado_na_ficha="teste",
                    duracao_s=45, hook_s=6, hook="O doce do primeiro lote endureceu?", ponte="Olhe a colher.",
                    dor="O doce já passou do ponto.", produto="Guia", mecanismo="O Guia mostra o ponto.",
                    demonstracao="Compare as duas fotos.", futuro="Veja a hora de tirar a panela do fogo.",
                    cta1="Toque em Saiba mais.", pos_cta="Confira também o rendimento.", cta_final="Saiba mais.")
        item["estrategia"] = dict(consciencia="problema", sofisticacao=3, principio_hook="identificacao",
            sinal_publico="Hipótese de dúvida no primeiro lote", sinal_mercado="Hipótese de promessas repetidas",
            pergunta="Como reconhecer o ponto?", resposta_em="demonstracao",
            provas=dict(mecanismo="página 3", pos_cta="página 4"))
        self.gravar("10-anuncios/roteiros.json", json.dumps([item]))
        self.gravar("10-anuncios/copy-anuncios.md", "A1 " + roteiros.conferir(item, {})["narracao"])
        self.cmd("fase", "copy-anuncios", "concluida")
        self.assertTrue(oferta.carregar("local")["partes"]["copy-anuncios"]["exige_estrategia"])

    def fundos_prontos(self):
        banco = dict(buscas=[dict(data="2026-12-01", termo="doce", resultado="simulação")],
                     videos=[], lacuna="TikTok indisponível na simulação")
        self.gravar("10-anuncios/fundos-tiktok.json", json.dumps(banco))
        self.cmd("fase", "fundos-tiktok", "concluida")
        self.assertEqual(oferta.carregar("local")["partes"]["fundos-tiktok"]["estado"], "em_andamento")
        self.enterContext(patch.object(video_hd, "analisar", side_effect=lambda f: dict(
            sha256=f.name, largura=1080, altura=1920, duracao_s=5)))
        for i in range(50):
            rel = f"10-anuncios/clip-{i}.mp4"
            self.gravar(rel)
            banco["videos"].append(dict(url=f"https://www.tiktok.com/@exemplo/video/{i}", acao="cozinha",
                angulo="A1", conferido=True, uso_comercial=True, licenca="simulação", limpo=True,
                qualidade_aprovada=True, arquivo=f"ofertas/local/{rel}", inicio_s=0, fim_s=3))
        self.gravar("10-anuncios/fundos-tiktok.json", json.dumps(banco))
        self.cmd("fase", "fundos-tiktok", "concluida")
        self.gravar("10-anuncios/broll/manifesto.json", json.dumps([dict(banco["videos"][0], peca="A1",
                    fala="doce", origem="TikTok", autor="teste", conferido_em="2026-12-01")]))
        self.gravar("10-anuncios/criativos/entregas.json", json.dumps([dict(peca="A1", arquivo=rel)]))

    def test_busca_continua_ate_50_sem_perder_aprovados(self):
        self.preparar()
        self.gravar("05-ficha/ficha.md")
        self.cmd("aprovar", "ficha")
        self.concluir("organico", "10-anuncios/organico.md")
        self.concluir("plano-de-midia", "11-campanha/plano-de-midia.md")
        self.copy_pronta()
        self.cmd("fase", "fundos-tiktok", "em_andamento")
        self.enterContext(patch.object(video_hd, "analisar", side_effect=lambda f: dict(
            sha256=f.name, largura=720 if f.name == "49.mp4" else 1080, altura=1920, duracao_s=5)))
        def video(i):
            rel = f"10-anuncios/{i}.mp4"
            self.gravar(rel)
            return dict(url=f"https://www.tiktok.com/@exemplo/video/{i}", acao="preparo",
                angulo="A1", conferido=True, uso_comercial=True, licenca="simulação", limpo=True,
                qualidade_aprovada=True, arquivo=f"ofertas/local/{rel}", inicio_s=0, fim_s=3)
        def rodada(termo, videos):
            self.gravar("10-anuncios/rodada-fundos.json", json.dumps(dict(
                buscas=[dict(termo=termo, data="2026-12-01", resultado="simulado")], videos=videos)))
            return criativos.executar("rodada-fundos", "local")
        r = rodada("doce", [video(i) for i in range(49)])
        self.assertEqual((r["acao"], r["aprovados"], r["faltam"]), ("continuar_busca", 49, 1))
        self.cmd("fase", "fundos-tiktok", "concluida")
        fase = oferta.carregar("local")["partes"]["fundos-tiktok"]
        self.assertEqual((fase["estado"], fase["bloqueio"]), ("em_andamento", ""))
        self.assertIn("49/50", fase["nota"])
        with self.assertRaisesRegex(SystemExit, "fundos-tiktok"):
            self.cmd("fase", "broll", "concluida")
        repetido = video(1)
        repetido["url"] += "?outro=1"
        r2 = rodada("cozinha", [repetido, video(49), dict(video(50), uso_comercial=False),
                               dict(video(51), arquivo=video(1)["arquivo"])])
        self.assertEqual((r2["repetidos"], r2["novos"], r2["aprovados"]), (1, 0, 49))
        self.assertNotEqual(r["proxima_busca"], r2["proxima_busca"])
        self.assertEqual(criativos.executar("rodada-fundos", "local")["rodadas"], 2)
        self.assertEqual(rodada("sweet", [])["acao"], "continuar_busca")
        with self.assertRaises(ValueError):
            rodada("erro", [{"url": "invalida"}])
        self.assertEqual(criativos.executar("fundos", "local")["aprovados"], 49)
        final = rodada("dulce", [video(50)])
        self.assertEqual((final["acao"], final["aprovados"], final["faltam"]), ("concluir", 50, 0))
        self.cmd("fase", "fundos-tiktok", "concluida")
        self.concluir("broll", "10-anuncios/broll/plano.md")

    def test_material_tardio_e_plano_de_cenas(self):
        self.preparar()
        self.gravar("05-ficha/ficha.md")
        self.cmd("aprovar", "ficha")
        self.concluir("organico", "10-anuncios/organico.md")
        self.concluir("plano-de-midia", "11-campanha/plano-de-midia.md")
        self.copy_pronta()
        with self.assertRaisesRegex(SystemExit, "fundos-tiktok"):
            self.cmd("fase", "broll", "concluida")
        with self.assertRaisesRegex(SystemExit, "fundos-tiktok.json"):
            self.cmd("fase", "fundos-tiktok", "concluida")
        self.fundos_prontos()
        with self.assertRaisesRegex(SystemExit, "broll/plano.md"):
            self.cmd("fase", "broll", "concluida")
        self.concluir("broll", "10-anuncios/broll/plano.md")
        for _ in range(2):
            self.concluir("criativos", "10-anuncios/criativos/criativos.md")
        self.assertEqual(len(oferta.carregar("local")["pendencias"]), 1)
        self.cmd("material", "--tipo", "amostra", "--link", "https://example.invalid/amostra")
        o = oferta.carregar("local")
        self.assertEqual(o["partes"]["criativos"]["estado"], "desatualizada")
        self.assertFalse(o["pendencias"][0].get("resolvida"))
        self.cmd("fase", "criativos", "concluida")
        o = oferta.carregar("local")
        self.assertTrue(o["pendencias"][0]["resolvida"])
        self.assertNotIn("revisar:", o["partes"]["criativos"]["nota"])

    def test_plano_inicial_antes_da_edicao(self):
        for nome in ("12-criativos", "17-gestor-de-trafego"):
            guia = (BASE / ".claude/agents" / (nome + ".md")).read_text("utf8")
            self.assertIn("plano inicial", guia)

    def test_gerar_sem_registrar_tambem_exige_revisao(self):
        with self.assertRaisesRegex(SystemExit, "revisao"):
            montagem.main(["local"])
        self.assertFalse((self.base / "11-campanha/montagem-manual.md").exists())

    def test_troca_nao_reutiliza_modelagem_antiga_no_gps(self):
        self.preparar()
        self.cmd("escolha", "modelagem", "2")
        with self.assertRaisesRegex(SystemExit, "escolhida.md"):
            self.cmd("fase", "gps", "em_andamento")
        self.gravar("03-modelagens/escolhida.md", "segunda")
        self.cmd("fase", "gps", "em_andamento")

    def test_ficha_prevalece_sobre_bonus_com_nome_parecido(self):
        self.preparar()
        self.gravar("03-modelagens/escolhida.md", "### Bônus\n1. Tabela de medidas")
        self.gravar("05-ficha/ficha.md", "### Bônus\n1. Tabela de medidas para bolos")
        jornada.main(["carregar", "local"])
        self.cmd("aprovar", "ficha")
        with redirect_stdout(StringIO()) as out:
            jornada.main(["para-checkout", "local"])
        self.assertIn("Tabela de medidas para bolos", out.getvalue())
        self.assertEqual(out.getvalue().count("Tabela de medidas"), 1)

    def test_ficha_editada_precisa_de_nova_aprovacao(self):
        self.preparar()
        self.gravar("05-ficha/ficha.md", "### Bônus\n1. Tabela")
        jornada.main(["carregar", "local"])
        self.cmd("aprovar", "ficha")
        self.gravar("05-ficha/ficha.md", "### Bônus\n1. Outro material")
        with self.assertRaisesRegex(SystemExit, "ficha"):
            jornada.main(["para-checkout", "local"])
        with self.assertRaisesRegex(SystemExit, "ficha"):
            self.cmd("fase", "pagina", "em_andamento")

    def test_pacote_nao_aceita_revisao_sem_plano(self):
        self.preparar()
        self.gravar("05-ficha/ficha.md")
        self.cmd("aprovar", "ficha")
        self.concluir("checkout", "08-checkout/checkout.md")
        (self.base / "07-pagina/site").mkdir()
        self.concluir("pagina", "07-pagina/site/index.html")
        self.concluir("organico", "10-anuncios/organico.md")
        self.concluir("plano-de-midia", "11-campanha/plano-de-midia.md")
        self.copy_pronta()
        self.fundos_prontos()
        self.cmd("fase", "broll", "nao_se_aplica", "--nota", "Vídeo próprio")
        self.concluir("criativos", "10-anuncios/criativos/criativos.md")
        # Oferta produzida no fluxo anterior, em que a copy podia vir antes do plano.
        antiga = oferta.carregar("local")
        antiga["partes"]["plano-de-midia"]["estado"] = "pendente"
        oferta.salvar(antiga)
        with self.assertRaisesRegex(SystemExit, "plano-de-midia"):
            self.concluir("revisao", "12-revisao/revisao.md")
        self.concluir("plano-de-midia", "11-campanha/plano-de-midia.md")
        self.cmd("fase", "revisao", "concluida")
        self.cmd("versao", "plano-de-midia", "--motivo", "novo orçamento")
        self.assertEqual(oferta.carregar("local")["partes"]["revisao"]["estado"], "desatualizada")

    def test_matriz_cobre_agentes_do_claude_e_codex(self):
        texto = (BASE / "referencias/rotas.md").read_text("utf8")
        linhas = [l.split("|")[1:-1] for l in texto.splitlines() if re.match(r"^\| (?:\d\d|—) `", l)]
        arquivos, agentes, _ = codex_agencia.compilar()
        self.assertCountEqual([l[0].split("`")[1] for l in linhas], agentes)
        for linha in linhas:
            self.assertEqual(len(linha), 5)
            self.assertTrue(all(c.strip() for c in linha))
        for caminho in (".agents/agencia/coordenacao.md", ".codex/agents/ceo.toml"):
            self.assertIn("referencias/rotas.md", arquivos[caminho].decode())

    def test_mercados_locais_e_link_nao_abrem_comparacao(self):
        for pais in ("BR", "AR", "MX"):
            oid = pais.lower()
            oferta.main(["nova", oid, "--mercado", pais, "--entrada", "nicho", "costura"])
            self.assertEqual(oferta.proxima(oferta.carregar(oid)), "referencia")
            oferta.main(["escolha", oid, "referencia", "A"])
            (oferta.pasta(oid) / "02-raio-x/raio-x.md").write_text("análise", "utf8")
            oferta.main(["fase", oid, "raio-x", "concluida"])
            self.assertEqual(oferta.resumo_para_indice(oferta.carregar(oid))["agente"], "gerador-de-ideias")
        oferta.main(["nova", "link", "--entrada", "link", "https://example.invalid", "--mercado", "AR"])
        self.assertEqual(oferta.proxima(oferta.carregar("link")), "raio-x")

    def test_destino_fixo_so_localiza_apos_raio_x(self):
        for oid, args in (("fora", ["--origem", "BR", "--mercado", "MX"]),
                          ("localizar", ["--mercado", "CA", "--localizar"])):
            oferta.main(["nova", oid, "--entrada", "material", "prints", *args])
            base = oferta.pasta(oid)
            self.assertIsNone(oferta.passagem_mercado(oferta.carregar(oid)))
            (base / "02-raio-x/raio-x.md").write_text("análise", "utf8")
            oferta.main(["fase", oid, "raio-x", "concluida"])
            (base / "03-modelagens/modelagens.md").write_text("dez", "utf8")
            with self.assertRaisesRegex(SystemExit, "expansao-internacional"):
                oferta.main(["fase", oid, "modelagens", "concluida"])
            (base / "00-gestao/mercado.md").write_text("termos locais", "utf8")
            oferta.main(["fase", oid, "modelagens", "concluida"])
            self.assertEqual(oferta.proxima(oferta.carregar(oid)), "modelagem-escolhida")

    def test_comparacao_apenas_a_pedido_e_retomada(self):
        with self.assertRaises(SystemExit):
            oferta.main(["nova", "conflito", "--origem", "BR", "--mercado", "MX", "--comparar-destinos"])
        oferta.main(["nova", "aberta", "--origem", "BR", "--comparar-destinos"])
        base = oferta.pasta("aberta")
        def dono(esperado):
            oferta.main(["estado", "aberta"])
            resumo = oferta.resumo_para_indice(oferta.carregar("aberta"))
            self.assertEqual(resumo["agente"], esperado)
            self.assertIn("dono: `" + esperado + "`", (base / "OFERTA.md").read_text("utf8"))
        dono("minerador")
        oferta.main(["escolha", "aberta", "referencia", "A"])
        dono("analista-de-oferta")
        (base / "02-raio-x/raio-x.md").write_text("análise", "utf8")
        oferta.main(["fase", "aberta", "raio-x", "concluida"])
        dono("cacador-de-oportunidades-internacionais")
        (base / "01-referencia/arbitragem.md").write_text("destinos", "utf8")
        dono("operador")
        oferta.main(["dados", "aberta", "--mercado", "MX", "--idioma", "es-MX"])
        dono("expansao-internacional")
        (base / "00-gestao/mercado.md").write_text("adaptação", "utf8")
        dono("gerador-de-ideias")
        oferta.main(["escolha", "aberta", "referencia", "B"])
        dono("analista-de-oferta")
        (base / "02-raio-x/raio-x.md").write_text("análise B", "utf8")
        oferta.main(["fase", "aberta", "raio-x", "concluida"])
        dono("expansao-internacional")

    def test_plano_antes_de_fechar_copy_e_bloqueios_independentes(self):
        self.preparar()
        self.gravar("05-ficha/ficha.md")
        self.cmd("aprovar", "ficha")
        self.assertEqual(oferta.proxima(oferta.carregar("local")), "plano-de-midia")
        self.cmd("fase", "checkout", "bloqueada", "--bloqueio", "indisponível")
        self.cmd("fase", "plano-de-midia", "aguardando_operador", "--bloqueio", "orçamento")
        self.assertEqual(oferta.proxima(oferta.carregar("local")), "organico")
        self.concluir("organico", "10-anuncios/organico.md")
        self.cmd("fase", "copy-anuncios", "em_andamento")
        with self.assertRaisesRegex(SystemExit, "plano-de-midia"):
            self.concluir("copy-anuncios", "10-anuncios/copy-anuncios.md")
        self.assertEqual(oferta.proxima(oferta.carregar("local")), "plano-de-midia")
        self.concluir("plano-de-midia", "11-campanha/plano-de-midia.md")
        self.copy_pronta()
        self.assertEqual(oferta.proxima(oferta.carregar("local")), "fundos-tiktok")
        self.fundos_prontos()
        self.assertEqual(oferta.proxima(oferta.carregar("local")), "broll")

    def test_escolha_internacional_depois_da_mineracao(self):
        for oid in ("decidida", "comparar"):
            oferta.main(["nova", oid, "--mercado", "BR"])
            oferta.main(["escolha", oid, "referencia", "A"])
            (oferta.pasta(oid) / "02-raio-x/raio-x.md").write_text("análise", "utf8")
            oferta.main(["fase", oid, "raio-x", "concluida"])
        oferta.main(["dados", "decidida", "--origem", "BR", "--mercado", "MX"])
        o = oferta.carregar("decidida")
        self.assertEqual(o["idioma"], "es-MX")
        self.assertEqual(oferta.passagem_mercado(o)[0], "expansao-internacional")
        self.assertEqual(o["decisoes"]["referencia"]["valor"], "A")
        oferta.main(["dados", "comparar", "--origem", "BR", "--comparar-destinos"])
        self.assertEqual(oferta.passagem_mercado(oferta.carregar("comparar"))[0],
                         "cacador-de-oportunidades-internacionais")
        oferta.main(["dados", "comparar", "--mercado", "BR"])
        self.assertIsNone(oferta.passagem_mercado(oferta.carregar("comparar")))

    def test_oferta_antiga_sem_parametros_internacionais(self):
        self.preparar()
        o = oferta.carregar("local")
        for chave in ("origem", "localizar", "comparar_destinos"):
            o.pop(chave)
        oferta.salvar(o)
        self.gravar("05-ficha/ficha.md")
        self.cmd("aprovar", "ficha")
        self.assertEqual(oferta.proxima(oferta.carregar("local")), "plano-de-midia")
        with self.assertRaisesRegex(SystemExit, "ficha aprovada"):
            self.cmd("dados", "--origem", "BR", "--mercado", "MX")
        self.assertEqual(oferta.carregar("local")["partes"]["ficha"]["estado"], "aprovada")
