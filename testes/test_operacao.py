"""Contratos da operação local. Não acessa contas reais."""
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from decimal import Decimal

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"ferramentas"))
sys.path.insert(0,str(ROOT/".claude/skills/pagina-de-vendas/scripts"))
import oferta, montagem, metricas, dados, trafego
from valores import numero, formatar
from da_oferta import validar

class Operacao(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name)
        self.enterContext(patch.dict(os.environ,AGENCIA_DADOS=str(self.base)))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def criar(self,canal="whatsapp"):
        oferta.main(["nova","teste","--mercado","JP","--idioma","ja-JP","--moeda","JPY",
                     "--moeda-midia","USD","--moeda-recebimento","EUR","--canal",canal])
        return self.base/"ofertas"/"teste"

    def test_pasta_independente(self):
        d=self.criar()
        o=oferta.carregar("teste")
        self.assertEqual(o["moeda_midia"],"USD")
        self.assertEqual(o["moeda_recebimento"],"EUR")
        self.assertEqual(o["idioma"],"ja-JP")
        self.assertTrue((d/"09-whatsapp").is_dir())
        self.assertEqual(o["partes"]["pagina"]["estado"],"nao_se_aplica")
        self.assertTrue((d/"11-campanha/anuncios.json").is_file())

    def test_sem_gravacao_no_git(self):
        with patch.dict(os.environ,AGENCIA_DADOS=str(ROOT/"privado")):
            with self.assertRaises(SystemExit):
                dados.raiz()
        with self.assertRaises(SystemExit):
            oferta.pasta("../outra")

    def test_concorrencia(self):
        with dados.edicao(self.base):
            with self.assertRaises(SystemExit), dados.edicao(self.base):
                pass

    def test_rascunho_nao_ativa(self):
        self.criar()
        oferta.main(["campanha","teste","--id","abc","--rascunho"])
        o=oferta.carregar("teste")
        self.assertFalse(oferta.campanhas_vinculadas(o))
        self.assertEqual(o["rascunhos"]["abc"]["estado"],"DRAFT")
        self.assertEqual(o["partes"]["resultados"]["estado"],"pendente")

    def test_dependencias_de_canal(self):
        self.criar()
        with self.assertRaises(SystemExit):
            oferta.main(["fase","teste","montagem","concluida"])

    def test_pacote_x1(self):
        d=self.criar()
        (d/"a.mp4").write_bytes(b"video")
        (d/"11-campanha/anuncios.json").write_text(json.dumps(dict(whatsapp_id="test",
            anuncios=[dict(id="a",arquivo="a.mp4",texto_principal="Olá",titulo="T",botao="WhatsApp",
                            mensagem_inicial="Quero ver",destino="whatsapp")])),encoding="utf8")
        saida,_,erros,_=montagem.montar("teste")
        self.assertEqual(erros,[])
        self.assertIn("Quero ver",saida.read_text(encoding="utf8"))
        self.assertNotIn("utm_source=",saida.read_text(encoding="utf8"))

    def test_linha_invalida_diretorio_e_fragmento(self):
        d=self.criar("tsl")
        (d/"11-campanha/anuncios.json").write_text(json.dumps(dict(utm="utm_source=teste",
            anuncios=[{},dict(id="ok",arquivo="07-pagina",titulo="T",texto_principal="A",
                              botao="Saiba mais",destino="https://example.org/oferta?x=1#valor")])),encoding="utf8")
        saida,_,faltas,_=montagem.montar("teste")
        self.assertEqual(len(faltas),2)
        self.assertIn("?x=1&utm_source=teste#valor",saida.read_text(encoding="utf8"))

    def test_dinheiro(self):
        self.assertEqual(numero("MX$ 1,200.59"),numero("R$ 1.200,59"))
        self.assertNotEqual(numero("MX$ 19.99"),numero("MX$ 19.01"))
        self.assertEqual(formatar(Decimal(1350),"JPY","ja"),"JPY 1,350")
        self.assertIsNone(numero("indefinido"))

    def test_pagina_precos_links_bonus(self):
        o={"moeda":"USD","planos":{},"links":[]}
        cfg={"planos":{},"bonus":{"itens":[{"valor":"USD 4.99"}]}}
        for plano,preco in [("basico","USD 5.01"),("completo","USD 9.10")]:
            url="https://example.org/"+plano
            o["planos"][plano]={"preco":preco}
            o["links"].append(dict(nome="checkout-"+plano,status="ativo",url=url))
            cfg["planos"][plano]=dict(preco=preco,link=url)
        cfg["idioma"]="en-US"
        self.assertEqual(validar(o,cfg),[])
        self.assertEqual(cfg["planos"]["completo"]["de"],"US$ 10.00")
        o["links"][0]["status"]="rascunho"
        cfg["planos"]["completo"]["preco"]="USD 9.11"
        self.assertGreaterEqual(len(validar(o,cfg)),2)

    def test_data_e_fuso(self):
        with self.assertRaises(ValueError):
            metricas.data_local("2026-02-30",None)
        with self.assertRaises(ValueError):
            metricas.data_local("2026-12-01T00:01:01","UTC")
        self.assertEqual(metricas.data_local("2026-12-01T01:00:00+00:00","America/Sao_Paulo"),"2026-11-30")

    def test_fontes_privadas(self):
        d=self.criar()
        self.assertTrue(metricas._arquivo_de("venda",{"oferta":"teste","data":"2026-01-01"}).is_relative_to(d))
        self.assertFalse(metricas.tem_vendas_confirmadas("teste",[dict(oferta="teste",status="pendente")]))
        self.assertIsNone(metricas._acao(None,["compra"]))

    def test_bloqueia_soma_mista(self):
        with self.assertRaises(ValueError):
            metricas.conferir_unidades([{"moeda":"JPY"}],[{"moeda":"USD"}])
        with self.assertRaises(ValueError):
            trafego.analisar(dict(moeda="USD",itens=[{"moeda":"EUR"}]))
