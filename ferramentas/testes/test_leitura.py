"""Distingue ausência de medição de zeros informados."""
from pathlib import Path
import sys
import json
import os
from tempfile import TemporaryDirectory
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import trafego
import metricas


class Leitura(unittest.TestCase):
    def ler(self, *itens):
        return trafego.analisar({"periodo": {"inicio": "a", "fim": "b"}, "moeda": "R$", "itens": itens})

    def test_sem_compra(self):
        texto, linhas = self.ler({"id": "A", "gasto": 12.5, "entradas": {"visitas": 50}})
        self.assertIsNone(linhas[0]["vendas"])
        self.assertEqual(linhas[0]["decisao"], "dado ausente")
        for campo in ("Vendas", "Receita", "Compradores atribuídos a anúncio", "Cobertura de atribuição"):
            self.assertIn(f"- {campo}: sem dado", texto)
        self.assertNotIn("conversão 0", texto)

    def test_zero_confirmado(self):
        texto, _ = self.ler({"id": "B", "gasto": 10.0, "vendas": {"checkout": 0}, "receita": {"checkout": 0}})
        self.assertIn("- Vendas: 0", texto)
        self.assertIn("- Receita: R$ 0,00", texto)
        self.assertIn("- Compradores atribuídos a anúncio: 0", texto)

    def test_parcial_e_sem_gasto(self):
        texto, _ = self.ler({"id": "A", "vendas": {"checkout": 2}, "receita": {"checkout": 15}}, {"id": "B"})
        self.assertIn("- Vendas: 2 (subtotal conhecido, total incompleto)", texto)
        self.assertIn("- Gasto: sem dado", texto)
        self.assertNotIn("Margem calculável", texto)
        self.assertNotIn("Custo por comprador da oferta", texto)

    def test_exportacao_local_sem_checkout(self):
        with TemporaryDirectory() as tmp, patch.dict(os.environ, AGENCIA_DADOS=tmp), redirect_stdout(StringIO()):
            dia = "2026-01-10"
            arq = Path(tmp) / "métricas.json"
            arq.write_text(json.dumps([dict(date_start=dia, account_id="1", ad_id="2", campaign_id="3",
                                            adset_id="4", spend="12.50", impressions="100")]), encoding="utf8")
            conta = ["--moeda", "BRL", "--fuso", "America/Sao_Paulo"]
            metricas.main(["acompanhar", "local", "--conta", "act_1", "--campanha", "3", "--destino", "tsl", *conta])
            for _ in range(2):
                metricas.main(["importar-meta", str(arq), *conta])
            metricas.main(["para-leitura", "--oferta", "local", "--de", dia, "--ate", dia])
            leitura = next(Path(tmp).rglob("*-metricas.json"))
            d = json.loads(leitura.read_text("utf8"))
            self.assertEqual(d["canal"], "direct")
            self.assertEqual(d["itens"][0]["gasto"], 12.5)
            self.assertIsNone(d["itens"][0]["vendas"]["checkout"])
            self.assertIn("- Vendas: sem dado", trafego.analisar(d)[0])
