"""Contratos locais das 11 melhorias. Sem contas de clientes ou credenciais."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "ferramentas"))
import atualizar
import codex_agencia
import revisao_av
import x1


def cenario():
    mapa = {"1": dict(revisado=True, efeitos=["nenhum"], rotas={})}
    nodes = [dict(id=1, node_type="start")]
    edges = []
    for i, caso in enumerate(x1.CASOS, 2):
        cond = dict(condition_type="option", condition_config={"option_index": i-2})
        mapa["1"]["rotas"][caso] = cond
        nodes.append(dict(id=i, node_type="message"))
        edges.append(dict(from_node_id=1, to_node_id=i, **cond))
        mapa[str(i)] = dict(revisado=True, efeitos=["nenhum"], resultado=sorted(x1.CASOS[caso])[0])
    return dict(nodes=nodes, connections=edges, mapa=mapa)


class TestX1(unittest.TestCase):
    def test_quinze_rotas(self):
        r = x1.simular(cenario())
        self.assertEqual(r["cobertura"], {"ok": 15})
        self.assertEqual(r["sem_visita"], [])
        self.assertFalse(r["enviar"])

    def test_ramo_paralelo_para_bloco_ja_visitado(self):
        d = cenario()
        d["connections"].append(dict(from_node_id=1, to_node_id=2,
                                     condition_type="timeout_or_unknown", condition_config={}))
        r = x1.simular(d)
        self.assertEqual(r["sem_visita"], [])
        self.assertEqual(r["saidas_nao_testadas"], [("1", 15)])

    def test_desvio_e_ambiguidade(self):
        d = cenario()
        d["connections"][0]["to_node_id"] = 3
        r = x1.simular(d)
        self.assertEqual(r["casos"]["preco"]["estado"], "falha")
        self.assertIn("2", r["sem_visita"])
        d["connections"].append(d["connections"][1])
        self.assertEqual(x1.simular(d)["casos"]["audio"]["estado"], "falha")

    def test_ciclo_e_condicao_nao_conferida(self):
        d = cenario()
        d["connections"][0]["to_node_id"] = 1
        del d["mapa"]["1"]["rotas"]["audio"]
        r = x1.simular(d)
        for k in ("preco", "audio"):
            self.assertEqual(r["casos"][k]["estado"], "pendente")

    def test_protecoes(self):
        d = cenario()
        for caso, efeito in [("recusa", "enviar"), ("duplicado", "liberar"),
                             ("pago_tardio", "cobrar"), ("reembolso", "promover")]:
            i = list(x1.CASOS).index(caso)+2
            d["mapa"][str(i)]["efeitos"] = [efeito]
        self.assertEqual(x1.simular(d)["cobertura"]["falha"], 4)

    def test_id_invalido_e_ligacao_inexistente(self):
        d = cenario()
        d["connections"][0]["to_node_id"] = 900
        with self.assertRaises(ValueError):
            x1.simular(d)
        d = cenario()
        d["nodes"].append(d["nodes"][0])
        with self.assertRaises(ValueError):
            x1.simular(d)

    def test_exemplo_parcial_do_guia(self):
        s = (BASE / "referencias/laboratorio-x1.md").read_text(encoding="utf-8").split("```json")
        r = x1.simular(json.loads(s[2].split("```")[0]))
        self.assertEqual(r["cobertura"], {"ok": 1, "pendente": 14})

    def test_perdas_com_comparador(self):
        a = dict(id="opaco123", etapa="pedido", estado="perdida", motivo="preco")
        b = dict(a, id="c2", estado="pago", motivo="uso")
        c = dict(a, id="c3", estado="pendente")
        r = x1.laboratorio([a,b,c])
        self.assertEqual(r["motivos"]["preco"]["entre_perdidas"], 1)
        self.assertEqual(r["motivos"]["preco"]["entre_pagas"], 0)
        self.assertNotIn("opaco123", json.dumps(r))
        self.assertIsNone(x1.laboratorio([b])["motivos"]["uso"]["entre_perdidas"])
        for dados in ([a,a], [dict(a, contato="x")], [dict(b, estado="outro")]):
            with self.assertRaises(ValueError):
                x1.laboratorio(dados)


class TestIntegracao(unittest.TestCase):
    def test_passagens(self):
        arqs, agentes, skills = codex_agencia.compilar()
        self.assertEqual(len(agentes), len(set(agentes)))
        for n in ("cacador-de-oportunidades-internacionais", "analista-de-saturacao",
                  "diretor-de-qualidade-audiovisual", "especialista-em-experiencia-de-produto",
                  "analista-de-comportamento-x1"):
            self.assertIn(n, agentes)
            toml = tomllib.loads(arqs[".codex/agents/"+n+".toml"].decode())
            self.assertEqual(toml["name"], n)
            for caminho in ("AGENTS.md", "CLAUDE.md", "referencias/coordenacao.md"):
                self.assertIn(n, (BASE / caminho).read_text(encoding="utf-8"))
            self.assertIn(n, arqs[".agents/agencia/coordenacao.md"].decode())
        for lingua in ("producao-de-criativos", "producao-de-criativos-latam"):
            self.assertIn("diretor-de-qualidade-audiovisual",
                          arqs[f".agents/skills/{lingua}/references/etapa-conferencia.md"].decode())
        self.assertIn("contraponto", arqs[".agents/skills/nova-oferta/SKILL.md"].decode())

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg opcional")
    def test_arquivo_real_e_sem_som(self):
        with tempfile.TemporaryDirectory() as pasta:
            root = Path(pasta)
            original = root / "vídeo de teste.mp4"
            revisao_av.executar("ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi",
                                "-i", "testsrc2=size=96x96:rate=15", "-f", "lavfi", "-i",
                                "sine=frequency=440", "-t", "1", "-c:v", "mpeg4", "-c:a", "aac",
                                str(original))
            antes = original.read_bytes()
            r = revisao_av.preparar(original, root / "v1")
            self.assertEqual(revisao_av.faixas(r["som"]), ["audio"])
            self.assertEqual(revisao_av.faixas(r["mudo"]), ["video"])
            self.assertEqual(original.read_bytes(), antes)
            self.assertIsNone(revisao_av.preparar(r["mudo"], root / "v2")["som"])
            with self.assertRaises(FileExistsError):
                revisao_av.preparar(original, root / "v1")


class TestAtualizacao(unittest.TestCase):
    def g(self, *args):
        return atualizar.git(self.root, *args).stdout.strip()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.g("init", "-b", "main")
        self.g("config", "user.name", "Teste")
        self.g("config", "user.email", "test@example.invalid")
        self.g("remote", "add", "origin", atualizar.URL)
        (self.root / ".gitignore").write_text("particular.txt\n", encoding="utf-8")
        self.g("add", ".gitignore")
        self.g("commit", "-m", "inicial")
        self.antes = self.g("rev-parse", "HEAD")
        self.g("switch", "-c", "publicada")
        (self.root / "codigo.md").write_text("v2", encoding="utf-8")
        self.g("add", "codigo.md")
        self.g("commit", "-m", "nova")
        self.alvo = self.g("rev-parse", "HEAD")
        self.g("switch", "main")
        mock = patch.object(atualizar, "buscar", return_value=self.alvo)
        self.busca = mock.start()
        self.addCleanup(mock.stop)

    def test_consulta_e_backup(self):
        atualizar.atualizar(self.root)
        self.assertEqual(self.g("rev-parse", "HEAD"), self.antes)
        nota = self.root / "particular.txt"
        nota.write_text("minha", encoding="utf-8")
        atualizar.atualizar(self.root, True, self.alvo)
        self.assertEqual(self.g("rev-parse", "HEAD"), self.alvo)
        self.assertEqual(self.g("branch", "--format=%(objectname)", "--list", "_backup/*"), self.antes)
        self.assertEqual(nota.read_text(encoding="utf-8"), "minha")

    def test_conflito_e_origem(self):
        rr = self.root / "codigo.md"
        rr.write_text("local", encoding="utf-8")
        with self.assertRaises(ValueError):
            atualizar.atualizar(self.root, True)
        self.assertEqual(rr.read_text(encoding="utf-8"), "local")
        self.g("add", "codigo.md")
        self.g("commit", "-m", "local")
        with self.assertRaises(ValueError):
            atualizar.atualizar(self.root, True)
        self.g("remote", "set-url", "origin", "https://example.invalid/outro.git")
        with self.assertRaisesRegex(ValueError, "Origem"):
            atualizar.atualizar(self.root, True)

    def test_ignorado_em_colisao(self):
        (self.root / ".git/info/exclude").write_text("codigo.md\n", encoding="utf-8")
        (self.root / "codigo.md").write_text("local", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "colide"):
            atualizar.atualizar(self.root, True)

    def test_versao_mudou(self):
        with self.assertRaisesRegex(ValueError, "mudou"):
            atualizar.atualizar(self.root, True, self.antes)
        self.assertEqual(self.g("rev-parse", "HEAD"), self.antes)

    def test_sincronizacao_e_conflito(self):
        with patch.object(atualizar, "preservar_gerados") as antes, patch.object(atualizar, "codex") as c:
            antes.side_effect = subprocess.CalledProcessError(1, "python")
            with self.assertRaises(subprocess.CalledProcessError):
                atualizar.atualizar(self.root, True, sincronizar=True)
            self.assertEqual(self.g("rev-parse", "HEAD"), self.antes)
            antes.side_effect = None
            atualizar.atualizar(self.root, True, sincronizar=True)
            self.assertEqual([a.args[1] for a in c.call_args_list], ["sincronizar", "verificar"])
