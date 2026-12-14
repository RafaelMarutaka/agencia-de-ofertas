"""Integração das instruções de copy e escolhas de variação sem dados de clientes."""
from pathlib import Path
import sys
import tomllib
import unittest

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "ferramentas"))
import codex_agencia
from operacao import variar


class TestCopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saidas, cls.agentes, cls.skills = codex_agencia.compilar()

    def gerado(self, nome):
        return self.saidas[nome].decode("utf-8")

    def agente(self, nome):
        doc = tomllib.loads(self.gerado(f".codex/agents/{nome}.toml"))
        self.assertEqual(doc["name"], nome)
        self.assertTrue(doc["description"].strip())
        return doc["developer_instructions"]

    def test_classicos_chegam_aos_agentes_e_skills(self):
        guia = "referencias/cinco-classicos.md"
        self.assertTrue((BASE / guia).is_file())
        for nome in (
            "analista-de-oferta", "pesquisador-de-publico", "copywriter-anuncio",
            "copywriter-pagina", "pesquisador-organico", "gps-da-oferta", "experimentos",
            "especialista-x1", "diretor-de-copy", "analista-de-copy-vencedora",
            "revisor-de-persuasao",
        ):
            with self.subTest(agente=nome):
                self.assertIn(guia, self.agente(nome))
        for nome in (
            "copy-de-anuncio", "copy-de-anuncio-black", "criativos-white", "criativos-black",
            "producao-de-criativos", "producao-de-criativos-latam", "pagina-de-vendas",
            "roteiro-de-vsl", "gps-da-oferta",
        ):
            with self.subTest(skill=nome):
                self.assertIn(guia, self.gerado(f".agents/skills/{nome}/SKILL.md"))

    def test_rotas_do_ceo(self):
        fontes = [(BASE / p).read_text(encoding="utf-8") for p in
                  ("CLAUDE.md", "AGENTS.md", ".claude/agents/00-ceo.md",
                   "referencias/coordenacao.md", ".claude/skills/nova-oferta/SKILL.md")]
        fontes.extend([self.agente("ceo"), self.gerado(".agents/agencia/regras.md"),
                       self.gerado(".agents/agencia/coordenacao.md"),
                       self.gerado(".agents/skills/nova-oferta/SKILL.md")])
        for nome in ("diretor-de-copy", "analista-de-copy-vencedora", "revisor-de-persuasao"):
            with self.subTest(nome=nome):
                self.assertEqual(self.agentes.count(nome), 1)
                self.assertIn("referencias/copy.md", self.agente(nome))
                for fonte in fontes:
                    self.assertIn(nome, fonte)

    def test_guia_compartilhado(self):
        guia = (BASE / "referencias/copy.md").read_text(encoding="utf-8")
        for i in range(1, 8):
            self.assertEqual(guia.count(f"\n## {i}. "), 1)
        for nome in ("minerar", "minerador-de-oferta", "gps-da-oferta", "nova-oferta",
                     "oferta", "pagina-de-vendas", "roteiro-de-vsl", "trafego",
                     "aprendizado", "criativos-white", "criativos-black", "copy-de-anuncio",
                     "copy-de-anuncio-black", "producao-de-criativos", "producao-de-criativos-latam"):
            with self.subTest(nome=nome):
                self.assertEqual(self.skills.count(nome), 1)
                self.assertIn("referencias/copy.md", self.gerado(f".agents/skills/{nome}/SKILL.md"))

    def test_voz_herdada_nas_duas_bases(self):
        for nome in ("producao-de-criativos", "producao-de-criativos-latam"):
            for arquivo in ("SKILL.md", "references/etapa-briefing.md"):
                rel = f"skills/{nome}/{arquivo}"
                for s in ((BASE / ".claude" / rel).read_text(encoding="utf-8"),
                          self.gerado(".agents/" + rel)):
                    with self.subTest(arquivo=rel):
                        for rota in ("copy-de-anuncio", "copy-de-anuncio-black", "roteiro-de-vsl"):
                            self.assertIn(f"`{rota}`", s)
                        self.assertNotIn("gere SEMPRE pela skill `copy-de-anuncio`", s)
                        self.assertNotIn("carregue a skill `copy-de-anuncio` com", s)

    def test_vsl_local_e_autorizacao_de_voz(self):
        for raiz in (".claude", ".agents"):
            def ler(rel):
                nome = f"{raiz}/skills/{rel}"
                return self.gerado(nome) if raiz == ".agents" else (BASE / nome).read_text(encoding="utf-8")

            for base in ("producao-de-criativos", "producao-de-criativos-latam"):
                s = ler(base + "/references/etapa-briefing.md")
                self.assertNotIn("não está acompanhando", s)
                self.assertIn("autorização explícita", s)
            latam = ler("producao-de-criativos-latam/references/etapa-vsl.md")
            self.assertIn("`roteiro-de-vsl`", latam)
            self.assertIn("`copy-de-anuncio-black`", latam)
            vsl = ler("roteiro-de-vsl/references/etapa-vsl.md")
            self.assertIn("moeda de venda", vsl)
            self.assertNotIn("global: dólar", vsl)

    def test_sem_grupo_nao_confirma_vencedor(self):
        r = variar(dict(id="A", comparavel=True, gancho=.1, referencia={"gancho": .3}))
        self.assertIn("exploratórias", r["hipotese"])

    def test_x1_pagamento_antes_de_hook(self):
        ref = dict(grupo="mesma janela", conversa_pagamento=.2, gancho=.5, retencao=.3)
        p = dict(id="A", comparavel=True, referencia=ref, gancho=.4,
                 retencao=.2, conversa_pagamento=.1)
        r = variar(p)
        self.assertEqual((r["metrica"], r["quantidade"]), ("conversa_pagamento", 0))
        p["conversa_pagamento"] = .2
        self.assertEqual(variar(p)["quantidade"], 3)
        p["gancho"] = .5
        self.assertEqual(variar(p)["metrica"], "retencao")
