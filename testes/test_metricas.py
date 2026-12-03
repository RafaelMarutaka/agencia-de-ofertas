"""Testes das métricas diárias por anúncio e peça (dados fictícios de exemplos/metricas). Rodar: python -m unittest discover -s testes"""
import argparse
import contextlib
import csv
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.path.insert(0, str(RAIZ / "exemplos" / "metricas"))
import dados  # noqa: E402
import metricas  # noqa: E402
import montar_demo  # noqa: E402

EX = RAIZ / "exemplos" / "metricas" / "entrada"
A1MX, A2MX, A3DIN, A4IMG = "120000000000001", "120000000000002", "120000000000003", "120000000000004"
B1, B2, B3, B4, B5 = (f"13000000000000{i}" for i in range(1, 6))


def silencioso(f, *a, **k):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = f(*a, **k)
    return r, buf.getvalue()


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp())
        cls.dados = cls.tmp / "dados"
        silencioso(montar_demo.montar, cls.dados, mostrar=False)
        dados._FORCADO = str(cls.dados)

    @classmethod
    def tearDownClass(cls):
        dados._FORCADO = None
        metricas._CACHE.clear()
        shutil.rmtree(cls.tmp)

    def setUp(self):
        dados._FORCADO = str(self.dados)

    def cli(self, *args):
        return silencioso(metricas.main, ["--dados", str(self.dados), *args])[1]


class TestBase(Base):
    def test_reimportar_nao_duplica_e_bate_com_a_fonte(self):
        linhas_antes = sum(1 for a in (self.dados / "metricas").rglob("*.jsonl") for _ in a.open())
        self.cli("importar-meta", str(EX / "meta/2026-11-23_mx.json"))
        saida = self.cli("importar", "checkout", str(EX / "checkout/2026-11-23_mx.csv"), "--oferta", "_exemplo-x1-mx",
                         "--fonte", "xpag", "--coletado-em", "2026-11-23T12:00:00+00:00")
        self.assertIn("0 novas, 0 revisadas", saida)
        linhas_depois = sum(1 for a in (self.dados / "metricas").rglob("*.jsonl") if a.name != "sincronizacoes.jsonl" for _ in a.open())
        linhas_antes_sem_log = linhas_antes - sum(1 for _ in (self.dados / "metricas" / "sincronizacoes.jsonl").open()) + 2
        self.assertEqual(linhas_depois, linhas_antes_sem_log)
        # gasto total do México = soma do arquivo da Meta (mesmo período e fuso da conta)
        fonte = json.loads((EX / "meta/2026-11-23_mx.json").read_text(encoding="utf-8"))
        gasto_fonte = round(sum(float(r["spend"]) for r in fonte["insights"]), 2)
        s = metricas.somar(metricas.linhas_meta("_exemplo-x1-mx"))
        self.assertAlmostEqual(s["gasto"], gasto_fonte, places=2)
        # Brasil veio por CSV na 2ª coleta: soma do CSV
        with (EX / "meta/2026-11-23_br.csv").open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        self.assertAlmostEqual(metricas.somar(metricas.linhas_meta("_exemplo-direct-br"))["gasto"],
                               sum(float(r["Valor usado (BRL)"]) for r in rows), places=2)

    def test_ctr_do_periodo_e_soma_de_contagens_nao_media_de_taxas(self):
        ls = metricas.linhas_meta(anuncios={A2MX})
        s = metricas.somar(ls)
        d = metricas.derivadas(s)
        self.assertAlmostEqual(d["ctr_link"], s["cliques_link"] / s["impressoes"])
        media_simples = sum(l["m"]["cliques_link"] / l["m"]["impressoes"] for l in ls) / len(ls)
        self.assertNotAlmostEqual(d["ctr_link"], media_simples, places=6)

    def test_revisao_preserva_o_que_sabiamos_na_decisao(self):
        hoje = [v for v in metricas.vendas("_exemplo-x1-mx", "2026-11-03", "2026-11-09") if v.get("anuncio_id") == A1MX]
        antes = [v for v in metricas.vendas("_exemplo-x1-mx", "2026-11-03", "2026-11-09", ate_coleta="2026-11-10T23:59:59+00:00")
                 if v.get("anuncio_id") == A1MX]
        self.assertEqual(sum(v["status"] == "aprovada" for v in antes), 4)
        self.assertEqual(sum(v["status"] == "aprovada" for v in hoje), 7)
        revs = metricas.revisoes("venda", lambda d: d.get("anuncio_id") == A1MX)
        self.assertTrue(any(r["mudou"].get("status") == ["pendente", "aprovada"] for r in revs))
        saida = self.cli("abandono", A1MX)
        self.assertIn("| compras confirmadas | 4 | 7 |", saida)
        self.assertIn("A-0006", saida)  # o erro de medição do OXXO no período
        self.assertIn("por que a original parecia razoável", saida)

    def test_indisponivel_nao_e_zero(self):
        img = metricas.linhas_meta(anuncios={B2})[0]
        self.assertIsNone(img["m"]["video_3s"])
        self.assertIn("video_3s", img["inaplicavel"])
        self.assertIn("inaplicável (imagem)", self.cli("gancho", "--oferta", "_exemplo-direct-br"))
        # CSV: coluna ausente = None; coluna presente e vazia = 0
        texto = "Início dos relatórios,Identificação do anúncio,Valor usado (BRL),Compras\n2026-11-01,9,5.00,\n"
        l = metricas.linhas_do_csv(texto)[0]
        self.assertEqual(l["m"]["compras"], 0)
        self.assertIsNone(l["m"]["conversas"])
        self.assertEqual(l["moeda"], "BRL")


class TestPerguntas(Base):
    def test_ranking_mostra_criterio_gasto_sem_compra_e_pouca_evidencia(self):
        saida = self.cli("ranking", "--oferta", "guia", "--top", "4")
        self.assertIn("Critério: menor CPA", saida)
        self.assertIn("Período: 2026-11-03 a 2026-11-22", saida)
        self.assertIn("pouca", saida.split("\n| 1 |")[1].split("\n")[0])  # 1º lugar numérico com 1 compra
        self.assertIn("posição numérica, não evidência", saida)
        mx = self.cli("ranking", "--oferta", "x1-mx")
        self.assertIn("MX$ 60,00", mx.split("Sem valor calculável")[1])  # gasto visível, CPA não calculável
        self.assertIn("— (sem compra)", mx)

    def test_por_peca_nao_divide_anuncio_dinamico(self):
        com, sem, fora, _ = metricas.ranking("_exemplo-x1-mx", "cpa", por="peca")
        self.assertIn(A3DIN, fora)
        gasto_pecas = sum(i["s"]["gasto"] for i in com + sem)
        total = metricas.somar(metricas.linhas_meta("_exemplo-x1-mx"))["gasto"]
        self.assertAlmostEqual(gasto_pecas + metricas.somar(fora[A3DIN])["gasto"], total, places=2)

    def test_mesma_peca_em_varios_anuncios_e_ofertas(self):
        saida = self.cli("reuso", B4)
        self.assertIn("_exemplo-x1-mx", saida)
        self.assertIn("_exemplo-direct-br", saida)
        self.assertIn("resultado do anúncio inteiro (várias peças)", saida)
        cmp_ = self.cli("comparar", B1, B3)
        self.assertEqual(cmp_.count("br-a1-folheando.mp4"), 2)

    def test_sinais_dizem_quando_e_qual_metrica(self):
        sin = metricas.sinais(metricas.serie(metricas.linhas_meta(anuncios={A2MX}), metricas.vendas("_exemplo-x1-mx"), "_exemplo-x1-mx"),
                              x1=True)
        self.assertEqual((sin[0]["campo"], sin[0]["dia"]), ("cpm", "2026-11-14"))  # o CPM mudou primeiro
        self.assertNotIn("ctr", [x["campo"] for x in sin])  # CTR de link estável
        tsl = self.cli("diario", B1)
        self.assertIn("a partir de 2026-11-06", tsl)
        self.assertIn("⚠ A-0011", tsl)
        self.assertIn("depois do clique", tsl)

    def test_x1_funil_e_venda_sem_anuncio(self):
        x1 = self.cli("x1-conversas", "--oferta", "x1-mx", "--ate", "2026-11-09")
        self.assertIn("Conversa = Leona", x1)
        funil = self.cli("funil", "--oferta", "guia", "--anuncio", B3)
        self.assertIn("vsl-principal-v1", funil)
        self.assertIn("base = quem deu play", funil)
        sem = [v for v in metricas.vendas("_exemplo-direct-br") if not v.get("anuncio_id")]
        self.assertEqual(len(sem), 2)
        self.assertTrue(all(v["vinculo"] == "desconhecido" for v in sem))


class TestSincronizar(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        dados._FORCADO = str(self.tmp)
        metricas._CACHE.clear()
        silencioso(metricas.main, ["--dados", str(self.tmp), "acompanhar", "of", "--conta", "act_1", "--campanha", "5",
                                   "--canal", "direct", "--destino", "tsl", "--desde", "2026-11-01"])

    def tearDown(self):
        dados._FORCADO = None
        metricas._CACHE.clear()
        shutil.rmtree(self.tmp)

    def test_api_importa_registra_e_falha_fica_visivel(self):
        def buscar(caminho, params):
            if caminho == "act_1":
                return {"currency": "BRL", "timezone_name": "America/Sao_Paulo", "name": "Conta"}
            if caminho.endswith("insights"):
                return {"data": [{"date_start": "2026-11-01", "account_id": "1", "campaign_id": "5", "ad_id": "77", "ad_name": "A",
                                  "spend": "4.50", "impressions": "900", "inline_link_clicks": "9", "clicks": "12"}]}
            return {"77": {"creative": {"id": "c", "object_type": "PHOTO", "image_hash": "h"}}}
        a = argparse.Namespace(oferta="of", desde="2026-11-01", ate="2026-11-01")
        silencioso(metricas.cmd_sincronizar, a, buscar=buscar)
        l = metricas.linhas_meta("of")[0]
        self.assertEqual(l["m"]["gasto"], 4.5)
        self.assertEqual(l["m"]["compras"], 0)  # pedido à API e ausente = zero
        self.assertIsNone(l["m"]["video_3s"])  # imagem: inaplicável, não zero
        silencioso(metricas.cmd_sincronizar, a, buscar=buscar)
        self.assertEqual(len(metricas.versoes("meta_dia")[0]), 1)  # de novo: nada duplicado

        def quebra(caminho, params):
            raise RuntimeError("Meta respondeu 400: token inválido")
        silencioso(metricas.cmd_sincronizar, argparse.Namespace(oferta="of", desde="2026-11-02", ate="2026-11-03"), buscar=quebra)
        st = metricas.resumo_status("of")
        self.assertIn("token inválido", st["falha"])
        self.assertEqual(st["cobre"], ["2026-11-01", "2026-11-01"])
        self.assertGreater(st["dias_pendentes"], 0)


if __name__ == "__main__":
    unittest.main()
