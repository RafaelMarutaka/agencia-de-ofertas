"""Passagens de estado em um diretório privado temporário."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "ferramentas"))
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

    def test_material_tardio_e_plano_de_cenas(self):
        self.preparar()
        self.gravar("05-ficha/ficha.md")
        self.cmd("aprovar", "ficha")
        self.concluir("organico", "10-anuncios/organico.md")
        self.concluir("copy-anuncios", "10-anuncios/copy-anuncios.md")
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
        self.concluir("copy-anuncios", "10-anuncios/copy-anuncios.md")
        self.cmd("fase", "broll", "nao_se_aplica", "--nota", "Vídeo próprio")
        self.concluir("criativos", "10-anuncios/criativos/criativos.md")
        with self.assertRaisesRegex(SystemExit, "plano-de-midia"):
            self.concluir("revisao", "12-revisao/revisao.md")
        self.concluir("plano-de-midia", "11-campanha/plano-de-midia.md")
        self.cmd("fase", "revisao", "concluida")
        self.cmd("versao", "plano-de-midia", "--motivo", "novo orçamento")
        self.assertEqual(oferta.carregar("local")["partes"]["revisao"]["estado"], "desatualizada")
