"""Contratos de coordenação sem autenticação ou chamadas externas."""
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import operacao
import metricas
import dados


class Coordenacao(unittest.TestCase):
    def test_consultas(self):
        self.assertEqual(operacao.busca("ambos"," moldes por apenas API api "),
                         {"pagina":"moldes por apenas","whatsapp":"moldes por apenas api"})
        self.assertEqual(operacao.busca("whatsapp","型紙"), {"whatsapp":"型紙 api"})
        for x in ("","api","https://wa.me/000","www.example.org"):
            with self.assertRaises(ValueError):
                operacao.busca("whatsapp",x)

    def test_hipoteses(self):
        p = dict(id="C01",gancho=.1,retencao=.3,referencia=dict(grupo="A",gancho=.2,retencao=.4))
        self.assertIn("exploratórias",operacao.variar(p)["hipotese"])
        p.update(comparavel=True)
        self.assertEqual(operacao.variar(p)["quantidade"],3)
        p.update(gancho=.3)
        self.assertEqual(operacao.variar(p)["metrica"],"retencao")
        p.update(conversa_pagamento=0)
        p["referencia"]["conversa_pagamento"]=.2
        self.assertEqual(operacao.variar(p)["quantidade"],0)
        for x in (1.1, True, float("nan"), "10%"):
            with self.assertRaises(ValueError):
                operacao.variar(dict(p,gancho=x))

    def test_area_privada(self):
        with TemporaryDirectory() as d, patch.object(dados,"_FORCADO",d):
            p = Path(d)/"ofertas"/"teste"
            p.mkdir(parents=True)
            (p/"oferta.json").write_text(json.dumps(dict(canal="whatsapp",mercado="JP")))
            self.assertEqual(metricas.cfg("teste")["destino"],"whatsapp")
            self.assertEqual(metricas.cfg("teste")["mercado"],"JP")
            with self.assertRaises(SystemExit):
                metricas.main(["--dados",str(ROOT),"status"])

    def test_funil_x1(self):
        linha = dict(anuncio_id="A", moeda="EUR", data="2026-01-01",
                     m=dict(gasto=3, conversas=5, compras=2))
        with patch.object(metricas,"resolver_oferta",return_value="teste"), \
             patch.object(metricas,"linhas_meta",return_value=[linha]), \
             patch.object(metricas,"ctx",return_value=dict(canal="whatsapp")), \
             patch.object(metricas,"atuais",return_value=[]), \
             patch.object(metricas,"cfg",return_value={}), \
             patch.object(metricas,"rotulo",return_value="A"), redirect_stdout(io.StringIO()) as out:
            metricas.cmd_funil(SimpleNamespace(oferta="teste",de=None,ate=None,anuncio=None))
            self.assertIn("WhatsApp X1",out.getvalue())
            self.assertIn("Sem confirmação",out.getvalue())
            self.assertNotIn("página carregada",out.getvalue())

    def test_registro_ceo(self):
        cfg=json.loads((ROOT/".claude/settings.json").read_text(encoding="utf8"))
        self.assertEqual(cfg["agent"],"ceo")
        for sub, pattern, minimo in [("agents","*.md",21),("skills","*/SKILL.md",17)]:
            nomes=[]
            for f in (ROOT/".claude"/sub).glob(pattern):
                cab=f.read_text(encoding="utf-8-sig").split("---",2)[1]
                self.assertIn("description:",cab)
                nomes.append(cab.split("name:")[1].splitlines()[0].strip())
            self.assertEqual(len(set(nomes)),len(nomes))
            self.assertGreaterEqual(len(nomes),minimo)
            if sub == "agents":
                self.assertIn(cfg["agent"],nomes)
