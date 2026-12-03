"""Testes do servidor e do abrir.py do escritório."""
import http.server
import json
import os
import subprocess
import sys
import threading
import time
import unittest
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "escritorio"))
import abrir  # noqa: E402
import servidor  # noqa: E402


class Intruso(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"outro programa")

    def log_message(self, *a):
        pass


class TestEscritorio(unittest.TestCase):
    PORTA = 18765

    def setUp(self):
        self.porta_antiga = abrir.PORTA_BASE
        abrir.PORTA_BASE = self.PORTA
        os.environ["ESCRITORIO_FORCAR_LOCAL"] = "1"
        self.intruso = http.server.HTTPServer(("127.0.0.1", self.PORTA), Intruso)
        threading.Thread(target=self.intruso.serve_forever, daemon=True).start()

    def tearDown(self):
        abrir.PORTA_BASE = self.porta_antiga
        self.intruso.shutdown()
        self.intruso.server_close()
        for p in range(self.PORTA, self.PORTA + 4):
            s = abrir.saude(p)
            if isinstance(s, dict):
                os.kill(s["pid"], 15)
        os.environ.pop("ESCRITORIO_FORCAR_LOCAL", None)

    def test_preserva_outro_programa_e_reaproveita(self):
        porta, como, s, ocupadas = abrir.garantir()
        self.assertEqual(porta, self.PORTA + 1)
        self.assertEqual(como, "iniciado")
        self.assertEqual(ocupadas[0], (self.PORTA, "outro programa"))
        # o intruso continua respondendo
        self.assertEqual(urllib.request.urlopen(f"http://127.0.0.1:{self.PORTA}/").read(), b"outro programa")
        porta2, como2, _, _ = abrir.garantir()
        self.assertEqual((porta2, como2), (porta, "reaproveitado"))
        est = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{porta}/estado.json").read())
        self.assertEqual(est["fonte"], "local")
        self.assertIn("gestor-de-trafego", est["agentes"])
        self.assertIn("gps-da-oferta", est["agentes"])
        self.assertEqual(len(est["agentes"]), 17)
        self.assertIn("pesquisador-de-mercado", est["agentes"])
        self.assertIn("pesquisa", est)
        self.assertNotIn("produtor-do-material", est["agentes"])
        self.assertNotIn("gestor-de-campanha", est["agentes"])
        self.assertIn(est["dados"], ("ao-vivo", "vazio", "desatualizado"))


class TestFonte(unittest.TestCase):
    def test_github_sem_rede_vira_sem_conexao_e_nao_mistura_local(self):
        f = servidor.Fonte("branch-que-nao-existe-xyz")
        servidor.REPO = "invalido/invalido"
        est = servidor.montar_estado(f)
        self.assertEqual(est["fonte"], "github:branch-que-nao-existe-xyz")
        self.assertEqual(est["dados"], "sem-conexao")
        self.assertEqual(est["ofertas"], [])

    def test_evento_de_agente_removido_fica_so_no_feed(self):
        import tempfile
        tmp = Path(tempfile.mkdtemp())
        (tmp / "escritorio").mkdir()
        (tmp / "escritorio" / "eventos.jsonl").write_text(
            json.dumps({"t": "2026-11-30T10:00:00-03:00", "agente": "gestor-de-campanha", "tipo": "inicio", "msg": "antigo"}) + "\n")
        raiz = servidor.RAIZ
        servidor.RAIZ = tmp
        try:
            est = servidor.montar_estado(servidor.Fonte())
        finally:
            servidor.RAIZ = raiz
        self.assertNotIn("gestor-de-campanha", est["agentes"])
        self.assertEqual(est["ativos"], 0)
        self.assertEqual(est["eventos"][0]["msg"], "antigo")

    def test_html_tem_a_equipe_do_servidor(self):
        html = (RAIZ / "escritorio" / "index.html").read_text(encoding="utf-8")
        import re
        equipe = html.split("const EQUIPE = [", 1)[1].split("];", 1)[0]
        ids = re.findall(r'\{ id: "([a-z0-9-]+)", nome:', equipe)
        self.assertEqual(sorted(ids), sorted(servidor.AGENTES))
        agentes_md = sorted(p.stem.split("-", 1)[1] for p in (RAIZ / ".claude" / "agents").glob("*.md"))
        self.assertEqual(agentes_md, sorted(servidor.AGENTES))
        self.assertIn(f">0/{len(servidor.AGENTES)}<", html)

    def test_argumentos(self):
        self.assertEqual(servidor.argumentos(["--github"])["branch"], "main")
        self.assertEqual(servidor.argumentos(["--github", "dev", "--porta", "9000"]), {"porta": 9000, "branch": "dev"})


if __name__ == "__main__":
    unittest.main()
