"""Testes do contador do GPS e da leitura de tráfego."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ferramentas"))
import gps_contagem  # noqa: E402
import trafego  # noqa: E402


class TestGPS(unittest.TestCase):
    def test_deduplica_conta_uma_vez_e_tira_anuncio(self):
        obs = [
            {"fonte": "youtube", "link": "y1", "texto": "Nunca sei por onde começar!", "dores": ["não sabe começar", "não sabe começar"]},
            {"fonte": "tiktok", "link": "t1", "texto": "nunca sei por onde comecar", "dores": ["não sabe começar"]},  # republicação
            {"fonte": "youtube", "link": "y2", "texto": "Gastei com curso e não aprendi", "dores": ["dinheiro perdido", "não sabe começar"]},
            {"fonte": "meta_anuncio", "link": "a1", "texto": "Aprenda em 7 dias", "dores": ["rapidez"], "tipo": "promessa_anunciante"},
            {"fonte": "youtube", "link": "", "texto": "sem link", "dores": ["x"]},
        ]
        r = gps_contagem.contar(obs)
        self.assertEqual(len(r["relatos"]), 2)
        self.assertEqual(r["freq"]["não sabe começar"], 2)
        self.assertNotIn("rapidez", r["freq"])
        self.assertEqual(r["sem_link"], 1)
        md = gps_contagem.relatorio(r)
        self.assertIn("1 promessas de anunciante", md)
        self.assertIn("Atenção: só 2 dor(es)", md)


class TestTrafego(unittest.TestCase):
    def base(self, itens, canal="direct"):
        return {"oferta": "x", "canal": canal, "periodo": {"inicio": "2026-12-01", "fim": "2026-12-03"}, "moeda": "R$",
                "economia": {"cpa_maximo": 7.0, "custo_variavel_por_venda": 1.0}, "itens": itens}

    def test_dado_ausente_nao_e_zero(self):
        _, s = trafego.analisar(self.base([{"id": "a", "gasto": 20.0, "vendas": {"meta": None, "utmify": None}}]))
        self.assertEqual(s[0]["decisao"], "dado ausente")
        _, s = trafego.analisar(self.base([{"id": "a", "gasto": 20.0, "vendas": {"utmify": 0}}]))
        self.assertEqual(s[0]["decisao"], "pausar")
        _, s = trafego.analisar(self.base([{"id": "a", "gasto": 5.0, "vendas": {"utmify": 0}}]))
        self.assertEqual(s[0]["decisao"], "inconclusivo")

    def test_decisoes_e_prioridade_de_fonte(self):
        itens = [
            {"id": "esc", "gasto": 12.0, "vendas": {"meta": 1, "utmify": 4}, "receita": {"utmify": 60.0}},
            {"id": "man", "gasto": 24.0, "vendas": {"utmify": 4}, "receita": {"utmify": 60.0}},
            {"id": "ret", "gasto": 32.0, "vendas": {"utmify": 4}},
            {"id": "pau", "gasto": 60.0, "vendas": {"utmify": 4}},
            {"id": "pouco", "gasto": 6.0, "vendas": {"utmify": 1}},
        ]
        md, s = trafego.analisar(self.base(itens))
        dec = {x["id"]: x["decisao"] for x in s}
        self.assertEqual(dec, {"esc": "escalar", "man": "manter", "ret": "retestar", "pau": "pausar", "pouco": "inconclusivo"})
        self.assertEqual(s[0]["fonte_vendas"], "utmify")
        self.assertIn("meta 1, utmify 4", md)
        self.assertIn("total incompleto", md)
        self.assertAlmostEqual(s[0]["margem"], 60 - 12 - 4)

    def test_funil_direct_e_x1(self):
        md, _ = trafego.analisar(self.base([{"id": "a", "gasto": 10.0, "vendas": {"checkout": 2},
                                             "funil": {"cliques": 100, "lp_views": 80, "checkouts": 10, "compras": 2}}]))
        self.assertIn("maior perda em **página → checkout**", md)
        md, _ = trafego.analisar(self.base([{"id": "a", "gasto": 10.0, "vendas": {"leona": 3},
                                             "x1": {"conversas": 40, "pagamentos_confirmados": 3,
                                                    "etapas": {"apresentacao": 40, "preco": 30, "pix_enviado": 6}}}], canal="x1"))
        self.assertIn("40 conversas, 3 pagamentos confirmados (8%)", md)
        self.assertIn("preco → pix_enviado", md)


if __name__ == "__main__":
    unittest.main()


class TestPaginaIdioma(unittest.TestCase):
    def test_pagina_em_espanhol_nao_deixa_texto_fixo_em_portugues(self):
        import json, subprocess, tempfile
        raiz = Path(__file__).resolve().parent.parent
        skill = raiz / ".claude/skills/pagina-low-ticket"
        cfg = json.loads((skill / "exemplos/atlas-costura.json").read_text(encoding="utf-8"))
        cfg["idioma"] = "es-MX"
        d = Path(tempfile.mkdtemp())
        (d / "b.json").write_text(json.dumps(cfg, ensure_ascii=False), encoding="utf-8")
        subprocess.run([sys.executable, str(skill / "scripts/build.py"), str(d / "b.json"), str(d / "s")], check=True, capture_output=True)
        html = (d / "s/index.html").read_text(encoding="utf-8")
        self.assertIn('lang="es"', html)
        for pt in ("PAGAMENTO ÚNICO", "GRÁTIS", "Fechar", "DEZEMBRO", "Pagamento seguro", "Todos os direitos"):
            self.assertNotIn(pt, html, pt)
