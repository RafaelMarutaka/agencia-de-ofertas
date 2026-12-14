"""Casos locais de mineração. Nenhum anúncio, número ou domínio é consultado."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / "ferramentas"))
import codex_agencia
import mineracao
import oferta


def exemplo(canal, i, dias="2025-01-28", qtd=None):
    n = {"tsl": 100, "vsl": 200, "x1": 300}[canal] + i
    dest = dict(url=f"https://example.org/{n}", evidencia=f"Observação {n}")
    if canal == "x1":
        dest.update(direto=True, url=f"https://wa.me/000000{n}")
    elif canal == "vsl":
        dest.update(texto_venda=False, video=True, compra_inicial=False, depende_play=True,
                    pitch_s=50, liberacao_s=60)
    else:
        dest.update(texto_venda=True, video=True, compra_inicial=True)
    ativos = {str(n*100+j): dias if j == 0 else "2025-01-31"
              for j in range(qtd if qtd is not None else mineracao.MINIMOS[canal])}
    return dict(chave=str(n), produto=f"Guia {n}", pais="BR", page_id=str(n),
                termo="pdf api" if canal == "x1" else "pdf", destino=dest, ativos=ativos)


def lote(*linhas, canais=("tsl", "x1", "vsl")):
    return dict(data="2025-01-31", canais=list(canais),
                buscas=[dict(termo=t, base="pdf", pais="BR", resultados=40) for t in ("pdf", "pdf api")],
                ofertas=list(linhas))


def completo():
    return lote(*(exemplo(c, i) for c in ("tsl", "x1", "vsl") for i in range(10)))


class Mineracao(unittest.TestCase):
    def test_limites_por_oferta_no_canal(self):
        for canal, piso in (("x1", 5), ("tsl", 10), ("vsl", 10)):
            with self.subTest(canal=canal):
                r = mineracao.conferir(lote(exemplo(canal, 1, qtd=piso),
                                           exemplo(canal, 2, qtd=piso-1),
                                           exemplo(canal, 3, dias="2025-01-29"),
                                           exemplo(canal, 4, dias="2025-02-01"),
                                           exemplo(canal, 5, dias=None)))
                self.assertEqual(len(r["excluidas"]), 4)
                unico, = r["ranking"][canal]
                self.assertEqual((unico["dias"], unico["ativos"], unico["nota"]), (3, piso, 0))

    def test_trinta_e_deficit_sem_compensacao(self):
        d = completo()
        self.assertTrue(mineracao.conferir(d)["completa"])
        d["ofertas"][-1] = exemplo("tsl", 15)
        r = mineracao.conferir(d)
        self.assertFalse(r["completa"])
        self.assertEqual(r["faltam"], dict(vsl=1, x1=0, tsl=0))
        self.assertEqual(len(r["ranking"]["tsl"]), 11)
        d["minimo"] = 12
        self.assertEqual(mineracao.conferir(d)["faltam"]["vsl"], 3)
        d["minimo"] = 9
        with self.assertRaises(ValueError):
            mineracao.conferir(d)

    def test_video_de_apoio_nao_vira_vsl(self):
        d = exemplo("tsl", 1)["destino"]
        self.assertEqual(mineracao.classificar(d), "tsl")
        self.assertEqual(mineracao.classificar(dict(d, video=False)), "tsl")
        v = exemplo("vsl", 1)["destino"]
        self.assertEqual(mineracao.classificar(v), "vsl")
        for mudanca in (dict(pitch_s=None), dict(liberacao_s=49), dict(depende_play=False),
                        dict(compra_inicial=True), dict(video=False), dict(texto_venda=True),
                        dict(evidencia=""), dict(liberacao_s=True)):
            with self.subTest(mudanca=mudanca), self.assertRaises(ValueError):
                mineracao.classificar(dict(v, **mudanca))

    def test_x1_direto_e_botao_nativo(self):
        x = exemplo("x1", 1)
        d = x["destino"]
        for link in ["https://wa.me.exemplo.org/55123456789", "https://wa.me/", "https://example.org/"]:
            with self.assertRaises(ValueError):
                mineracao.classificar(dict(d, url=link))
        d.update(botao_whatsapp=True, url="https://www.facebook.com/ads/library/?id=30100")
        self.assertEqual(len(mineracao.conferir(lote(x))["ranking"]["x1"]), 1)
        d["url"] = "https://www.facebook.com/ads/library/?id=101"
        self.assertEqual(len(mineracao.conferir(lote(x))["ranking"]["x1"]), 0)

    def test_nao_somar_espelhos_ou_ads_repetidos(self):
        a, b, c, d = [exemplo("tsl", i) for i in range(4)]
        b["chave"] = a["chave"]
        c["destino"]["url"] = a["destino"]["url"] + "?utm_source=teste"
        d["ativos"] = a["ativos"]
        self.assertEqual(mineracao.conferir(lote(a, b, c, d))["faltam"]["tsl"], 9)

    def test_nota_e_riscos(self):
        a = exemplo("x1", 1, "2025-01-01", 15)
        a.update(variacoes=5, prova_produto="https://example.org/demo", prova_demanda="https://example.org/video")
        self.assertEqual(mineracao.conferir(lote(a))["ranking"]["x1"][0]["nota"], 10)
        a["riscos"] = ["prazo", "prazo", "saturação"]
        self.assertEqual(mineracao.conferir(lote(a))["ranking"]["x1"][0]["nota"], 8)

    def test_matriz_e_sufixo(self):
        for idioma, palavra in [("pt", "apostila"), ("es", "patrones")]:
            lista = mineracao.plano(idioma, "costura", ["tsl", "x1", "vsl"], "low")
            self.assertIn("pdf", lista[0]["pagina"].lower())
            self.assertTrue(any(palavra in t["pagina"] for t in lista))
            for t in lista:
                self.assertEqual(t["whatsapp"], t["pagina"] + " api")
        self.assertEqual(list(mineracao.plano("es", "costura", ["vsl"], "mid-high")[0]), ["pagina"])
        for canal, errado in [("tsl", "pdf api"), ("x1", "pdf"), ("x1", "pdf api api")]:
            x = exemplo(canal, 1)
            x["termo"] = errado
            self.assertEqual(len(mineracao.conferir(lote(x))["excluidas"]), 1)
        doc = lote()
        doc["buscas"][0]["base"] = "xyz"
        with self.assertRaises(ValueError):
            mineracao.conferir(doc)

    def test_formulario_e_rotas_compilados(self):
        saidas, _, _ = codex_agencia.compilar()
        caminho = ".agents/skills/minerador-de-oferta/references/etapa-formulario.md"
        self.assertIn("(canal, múltipla) WhatsApp X1 · TSL · VSL", saidas[caminho].decode())
        for nome in ("minerador-de-oferta", "minerar", "nova-oferta"):
            regra = saidas[f".agents/skills/{nome}/SKILL.md"].decode()
            self.assertNotIn("top 5", regra.lower())
            self.assertIn("referencias/mineracao.md", regra)

    def test_fluxo_bloqueia_falta_e_troca_de_canal(self):
        with TemporaryDirectory() as tmp, patch.dict(os.environ, AGENCIA_DADOS=tmp), redirect_stdout(StringIO()):
            oferta.main(["nova", "teste"])
            fase = ["fase", "teste", "referencia"]
            oferta.main(fase + ["em_andamento", "--canais-mineracao", "x1", "tsl", "vsl"])
            aguardar = fase + ["aguardando_operador", "--bloqueio", "Escolher referência"]
            arq = oferta.pasta("teste") / "01-referencia/mineracao.json"
            with self.assertRaises(SystemExit):
                oferta.main(aguardar)
            d = completo()
            d["ofertas"].pop()
            arq.write_text(json.dumps(d), encoding="utf8")
            with self.assertRaisesRegex(SystemExit, "parcial"):
                oferta.main(aguardar)
            d["canais"].remove("vsl")
            arq.write_text(json.dumps(d), encoding="utf8")
            with self.assertRaisesRegex(SystemExit, "briefing"):
                oferta.main(aguardar)
            arq.write_text(json.dumps(completo()), encoding="utf8")
            oferta.main(aguardar)
            info = oferta.carregar("teste")["partes"]["referencia"]
            self.assertEqual(info["ofertas_por_canal"], dict(x1=10, tsl=10, vsl=10))

    def test_ja_vistas_e_lista_rasa(self):
        d = completo()
        d["ja_vistas"] = ["100"]
        r = mineracao.conferir(d)
        self.assertEqual(r["faltam"]["tsl"], 1)
        self.assertIn("anterior", r["excluidas"][0]["motivo"])
        self.assertIn("aviso", r)
        d = completo()
        for i, item in enumerate(d["ofertas"]):
            item["origem"] = "cabeca" if i % 3 == 0 else "anunciante"
        self.assertNotIn("aviso", mineracao.conferir(d))
        with TemporaryDirectory() as tmp:
            (Path(tmp) / "_mineracao").mkdir()
            (Path(tmp) / "_mineracao/a.json").write_text(json.dumps(completo()), encoding="utf8")
            self.assertIn("100", mineracao.vistas(Path(tmp)))

    def test_exemplo_documentado_cli_parcial(self):
        guia = (BASE / "referencias/mineracao.md").read_text(encoding="utf8")
        amostra = guia.split("```json")[1].split("```")[0]
        with TemporaryDirectory() as tmp, redirect_stdout(StringIO()) as out:
            arquivo = Path(tmp) / "lote.json"
            arquivo.write_text(amostra, encoding="utf8")
            with self.assertRaises(SystemExit) as e:
                mineracao.main(["conferir", str(arquivo)])
            self.assertEqual(e.exception.code, 1)
            self.assertEqual(json.loads(out.getvalue())["faltam"], dict(tsl=10, x1=9, vsl=10))
