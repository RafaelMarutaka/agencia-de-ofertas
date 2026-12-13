import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from coorte import calcular


class TestCoorte(unittest.TestCase):
    def setUp(self):
        self.p = dict(id="x", atualizado="2026-05-02T00:00:00Z", grupo="A",
                      estado="pago", recebido=1000, estornos=200)
        self.d = dict(pais="BR", moeda="BRL", canal="X1", janela="maio",
                      corte="2026-05-03T00:00:00Z", pedidos=[self.p],
                      grupos={"A": dict(entradas=10, midia=300, atendimento=50,
                                        outros=50, alcance=100)})

    def grupo(self):
        return calcular(self.d)["grupos"]["A"]

    def test_duplicata_estorno_e_silencio(self):
        self.d["pedidos"].append(self.p.copy())
        self.assertEqual(self.grupo()["margem_por_entrada"], 40)
        self.assertEqual(self.grupo()["cpmr"], 3000)
        self.assertEqual(self.grupo()["pagos"], 1)

    def test_pagamento_tardio_e_fuso(self):
        self.d["pedidos"].append(dict(self.p, atualizado="2026-05-01T20:00:00-03:00",
                                      recebido=0, estornos=0, estado="pendente"))
        self.assertEqual(self.grupo()["pagos"], 1)
        self.d["corte"] = "2026-05-01T20:59:00-03:00"
        self.assertEqual(self.grupo()["pendentes"], 1)

    def test_sem_origem(self):
        self.p["grupo"] = None
        self.assertEqual(self.grupo()["pagos"], 0)
        self.assertEqual(calcular(self.d)["grupos"]["sem_origem"]["pagos"], 1)

    def test_divergencia(self):
        self.d["pedidos"].append(dict(self.p, recebido=500))
        with self.assertRaises(ValueError):
            calcular(self.d)

    def test_sem_denominador_e_sem_custo(self):
        g = self.d["grupos"]["A"]
        g.update(entradas=0, alcance=0)
        self.assertIsNone(self.grupo()["margem_por_entrada"])
        self.assertIsNone(self.grupo()["cpmr"])
        del g["outros"]
        with self.assertRaises(ValueError):
            calcular(self.d)

    def test_estorno_total(self):
        self.p["estornos"] = 1000
        self.assertEqual(self.grupo()["margem"], -400)
        self.p["estornos"] += 1
        with self.assertRaises(ValueError):
            calcular(self.d)
