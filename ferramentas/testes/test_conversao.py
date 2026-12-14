"""Regressões da leitura de funil e dos contratos de comparação."""
from pathlib import Path
import json
import re
import sys
import unittest
from xml.etree import ElementTree

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "ferramentas"))
from diagnostico import avaliar
from operacao import variar


class TestConversao(unittest.TestCase):
    def test_prioridade_da_ponte(self):
        p = dict(id="A", comparavel=True, ponte=.32, retencao=.15,
                 referencia=dict(grupo="coorte", ponte=.5, retencao=.3))
        self.assertEqual(variar(p)["metrica"], "ponte")
        p["ponte"] = None
        self.assertEqual(variar(p)["metrica"], "retencao")

    def test_vsl_curta_e_oferta_antecipada(self):
        dados = dict(tipo="vsl", duracao_s=95, visitas=100, plays=80, minuto_1=30,
                     oferta=60, checkout=12, pagas=6)
        r = avaliar(dados)
        self.assertNotIn("minuto_5", r["bases"])
        self.assertEqual(r["por_play"]["oferta"], .75)
        self.assertIsNone(r["por_play"]["cta"])
        self.assertEqual(r["pagas_por_visita"], .06)
        self.assertIsNone(avaliar(dict(dados, checkout=None))["pagas_por_checkout"])
        with self.assertRaises(ValueError):
            avaliar(dict(dados, pagas=13))

    def test_quiz_com_lacuna_e_sem_inicio(self):
        r = avaliar(dict(tipo="quiz", etapas=[100, 80, None, 40], pagas=10))
        self.assertAlmostEqual(r["abandono"][0], .2)
        self.assertEqual(r["abandono"][1:], [None, None])
        self.assertEqual(r["pagas_por_inicio"], .1)
        self.assertIsNone(avaliar(dict(tipo="quiz", etapas=[0,0], pagas=0))["pagas_por_inicio"])
        with self.assertRaises(ValueError):
            avaliar(dict(tipo="quiz", etapas=[50,3,None], pagas=4))

    def test_checkout_ticket_maior_margem_menor(self):
        a = dict(elegiveis=100, pagas=20, com_adicional=0, recebido=24000, estornos=1000, custos=2000)
        b = dict(a, pagas=16, com_adicional=5, recebido=23000, estornos=1300)
        d = dict(tipo="checkout", comparaveis=True, controle=a, variante=b)
        r = avaliar(d)
        self.assertEqual(r["incremento"], -13)
        self.assertEqual(r["variante_taxas"], {"aprovacao": .16, "adesao": 5/16})
        with self.assertRaises(ValueError):
            avaliar(dict(d, comparaveis=False))

    def test_estado_do_x1_sem_envio(self):
        for estado, rota in (("conversa_nova","atendimento"), ("visita","sem_cobranca"),
                             ("abandono","duvida"), ("pendente","aguardar"),
                             ("recusado","metodo"), ("pago","encerrar")):
            d = dict(tipo="recuperacao", estado=estado, conciliado=True, consentimento=True,
                     janela=True, desistiu=False, duplicado=False, acesso=True)
            self.assertEqual(avaliar(d), {"rota":rota, "enviar":False})

    def test_exemplos_publicados(self):
        s = (BASE / "referencias/conversao.md").read_text("utf8")
        exemplos = re.findall(r'```json\s+(.*?)\s+```', s, re.S)
        self.assertEqual(len(exemplos), 3)
        for exemplo in exemplos:
            avaliar(json.loads(exemplo))

    def test_clientes_com_icones_locais(self):
        s = (BASE / "README.md").read_text("utf8")
        for cliente, link in (("claudecode", "CLAUDE.md"), ("codex","docs/codex.md"),
                              ("antigravity","GEMINI.md")):
            path = "docs/icones/" + cliente + ".svg"
            self.assertIn(f'href="{link}"><img src="{path}"', s)
            self.assertTrue((BASE / link).is_file())
            ElementTree.parse(BASE / path)
