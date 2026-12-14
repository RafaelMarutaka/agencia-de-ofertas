"""Contratos dos especialistas, conversão do Codex e retomada sem dados reais."""
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib
import unittest

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "ferramentas"))
import codex_agencia
from diagnostico import avaliar


class TestDecisoes(unittest.TestCase):
    def test_cro(self):
        self.assertEqual(avaliar(dict(tipo="cro", etapas=[1000, 400, 360, 18]))["conversao"], .018)
        self.assertEqual(avaliar(dict(tipo="cro", etapas=[10, None, 0, 0]))["taxas"], [None]*3)
        for caso in ([10, 11], [10, None, 11], [1, False], [2, -1]):
            with self.assertRaises(ValueError):
                avaliar(dict(tipo="cro", etapas=caso))

    def test_margem(self):
        a = dict(elegiveis=100, recebido=8000, estornos=0, custos=0)
        b = dict(a, recebido=9600, custos=2000)
        d = dict(tipo="monetizacao", controle=a, variante=b, comparaveis=True)
        self.assertEqual(avaliar(d)["incremento"], -4)
        b["elegiveis"] = 0
        self.assertIsNone(avaliar(d)["incremento"])
        with self.assertRaises(ValueError):
            avaliar(dict(d, comparaveis=False))

    def test_recuperacao(self):
        base = dict(tipo="recuperacao", conciliado=True, consentimento=True, janela=True,
                    desistiu=False, duplicado=False, estado="abandono")
        for dados, rota in [
            ({}, "duvida"), (dict(estado="pendente"), "aguardar"),
            (dict(estado="pago"), "suporte"), (dict(estado="pago", acesso=True), "encerrar"),
            (dict(estado="comprovante"), "conferir"), (dict(estado="disputa"), "suporte"),
            (dict(duplicado=True), "bloqueado"), (dict(desistiu=True), "bloqueado"),
            (dict(janela=False), "bloqueado"), (dict(consentimento=None), "bloqueado")]:
            self.assertEqual(avaliar({**base, **dados}), dict(rota=rota, enviar=False))

    def test_conversao_codex(self):
        arquivos, agentes, skills = codex_agencia.compilar()
        self.assertEqual(len(agentes), len(set(agentes)))
        self.assertTrue({"nova-oferta", "trafego", "oferta"}.issubset(skills))
        for nome in ("especialista-cro", "estrategista-de-monetizacao", "especialista-em-recuperacao"):
            self.assertIn(nome, agentes)
            toml = tomllib.loads(arquivos[f".codex/agents/{nome}.toml"].decode())
            self.assertEqual(toml["name"], nome)
            self.assertIn("referencias/estrategias/", toml["developer_instructions"])
            for guia in ("AGENTS.md", "CLAUDE.md", "referencias/coordenacao.md"):
                self.assertIn(nome, (BASE / guia).read_text(encoding="utf-8"))

    def test_estrategias(self):
        ids = [int(l.split()[0]) for p in (BASE / "referencias/estrategias").glob("*.md")
               for l in p.read_text(encoding="utf-8").splitlines() if " · #" in l]
        self.assertEqual(sorted(ids), list(range(1, 101)))

    def test_ofertas_isoladas(self):
        with TemporaryDirectory() as tmp:
            def rodar(*args):
                subprocess.run([sys.executable, "-B", "ferramentas/oferta.py", *args],
                               cwd=BASE, env=dict(os.environ, AGENCIA_DADOS=tmp),
                               check=True, capture_output=True)
            for canal in ("tsl", "vsl", "whatsapp"):
                oid = "teste-" + canal
                rodar("nova", oid, "--nome", "Local", "--entrada", "nicho", "costura",
                      "--mercado", "MX", "--canal", canal)
                pasta = Path(tmp) / "ofertas" / oid
                self.assertTrue((pasta / "14-aprendizado").is_dir())
                dados = json.loads((pasta / "oferta.json").read_text(encoding="utf-8"))
                self.assertEqual(dados["canal"], canal)
                if canal == "whatsapp":
                    self.assertEqual(dados["partes"]["pagina"]["estado"], "nao_se_aplica")
                with self.assertRaises(subprocess.CalledProcessError) as bloqueio:
                    rodar("aprovar", oid, "ficha")
                self.assertIn(b"gps", bloqueio.exception.stderr)
                rodar("escolha", oid, "referencia", "amostra")
                (pasta / "02-raio-x/raio-x.md").write_text("Exemplo local", encoding="utf8")
                rodar("fase", oid, "raio-x", "concluida")
                (pasta / "03-modelagens/modelagens.md").write_text("Exemplo local", encoding="utf8")
                rodar("fase", oid, "modelagens", "concluida")
                rodar("escolha", oid, "modelagem", "2")
                (pasta / "03-modelagens/escolhida.md").write_text("Exemplo local", encoding="utf8")
                (pasta / "04-gps/gps.md").write_text("Exemplo local", encoding="utf8")
                (pasta / "05-ficha/ficha.md").write_text("Exemplo local", encoding="utf8")
                rodar("fase", oid, "gps", "concluida")
                rodar("aprovar", oid, "ficha")
                prompt = pasta / "06-produto/prompt-codex.md"
                prompt.write_text("rascunho privado", encoding="utf-8")
                rodar("estado", oid)
                retomada = json.loads((pasta / "oferta.json").read_text(encoding="utf-8"))
                self.assertEqual(retomada["partes"]["ficha"]["estado"], "aprovada")
                self.assertEqual(retomada["canal"], canal)
                self.assertEqual(prompt.read_text(encoding="utf-8"), "rascunho privado")
