"""Linguagem do público (GPS → TSL e VSL) e jornada do comprador (estrategista), com a oferta fictícia de
exemplos/jornada. Rodar na raiz: python -m unittest discover -s testes"""
import contextlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.path.insert(0, str(RAIZ / "exemplos" / "jornada"))
import dados  # noqa: E402
import jornada  # noqa: E402
import metricas  # noqa: E402
import montar_exemplo  # noqa: E402
import oferta  # noqa: E402

OID, IRMA = montar_exemplo.OID, montar_exemplo.IRMA


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        jornada.main(list(args))
    return buf.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self._raiz, self._ev = oferta.RAIZ, oferta._registrar_evento
        self.tmp = Path(tempfile.mkdtemp())
        dados._FORCADO = str(self.tmp / "dados")
        metricas._CACHE.clear()
        with contextlib.redirect_stdout(io.StringIO()):
            montar_exemplo.montar(self.tmp)
        rodar("carregar", OID)
        self.p = self.tmp / "ofertas" / OID

    def tearDown(self):
        oferta.RAIZ, oferta._registrar_evento = self._raiz, self._ev
        dados._FORCADO = None
        metricas._CACHE.clear()
        shutil.rmtree(self.tmp)

    def o(self):
        return json.loads((self.p / "oferta.json").read_text(encoding="utf-8"))


class TestLinguagem(Base):
    def gps(self, *extra):
        return subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "gps_contagem.py"), "--linguagem",
                               str(self.p / "04-gps" / "linguagem.jsonl"), *extra], capture_output=True, text=True).stdout

    def test_tsl_e_vsl_usam_a_mesma_pesquisa_sem_nova_coleta(self):
        antes = {f.name: f.read_bytes() for f in (self.p / "04-gps").iterdir()}
        tsl, vsl = self.gps("--para", "tsl"), self.gps("--para", "vsl")
        self.assertEqual(antes, {f.name: f.read_bytes() for f in (self.p / "04-gps").iterdir()})  # nada coletado de novo
        for txt in (tsl, vsl):
            self.assertIn("04-gps/linguagem.jsonl", txt)
            self.assertIn("Não refaça a coleta", txt)
            self.assertIn("me quedó chueca la figura", txt)
        # mesma evidência, uso de cada formato
        self.assertIn("## nomear a dor", tsl)
        self.assertIn("imprimí nomás las figuras que iba a hacer esa semana", tsl.split("## demonstrar o uso")[1])
        self.assertIn("conferir no produto", tsl)
        self.assertIn("me quedó chueca la figura", vsl.split("## abertura")[1].split("##")[0])
        self.assertIn("dá pra falar", vsl)

    def test_relatorio_separa_antes_e_depois_recorrencia_e_perguntas_abertas(self):
        md = self.gps()
        self.assertIn("recorrente (2 fontes)", md)
        self.assertIn("(giria, isolada)", md)
        self.assertLess(md.index("## Antes da compra"), md.index("## Depois da compra"))
        self.assertIn("O que os compradores pediram que o produto não tinha?", md)  # sem evidência: pergunta, não frase
        # dado pessoal é recusado
        with (self.p / "04-gps" / "linguagem.jsonl").open("a", encoding="utf-8") as f:
            f.write(json.dumps({"trecho": "me escribes a ana@correo.mx", "link": "x", "perspectiva": "antes_da_compra"}) + "\n")
        self.assertIn("1 linha(s) recusadas", self.gps())


class TestJornada(Base):
    def test_revisar_preserva_concepcao_planos_e_bonus(self):
        antes = self.o()
        ficha = (self.p / "05-ficha" / "ficha.md").read_bytes()
        escolhida = (self.p / "03-modelagens" / "escolhida.md").read_bytes()
        saida = rodar("analisar", OID)
        depois = self.o()
        self.assertIn("Preservado: concepção #3 Nacimiento de fieltro, una figura por noche", saida)
        self.assertIn("ficha v1 aprovada", saida)
        self.assertEqual((self.p / "05-ficha" / "ficha.md").read_bytes(), ficha)
        self.assertEqual((self.p / "03-modelagens" / "escolhida.md").read_bytes(), escolhida)
        self.assertEqual(antes["planos"], depois["planos"])
        self.assertEqual(antes["escada"]["itens"], depois["escada"]["itens"])  # nenhum item mudou
        self.assertEqual(depois["partes"]["ficha"]["estado"], "aprovada")
        self.assertEqual(depois["partes"]["ficha"]["versao"], 1)  # nenhuma ficha nova
        self.assertIn("Achados:", saida)
        self.assertIn("Lacunas:", saida)
        self.assertNotIn("Calendario de una figura por noche:", saida)  # bônus sem achado não aparece

    def test_bonus_do_completo_antes_de_recomendar_o_mesmo_como_bump(self):
        saida = rodar("analisar", OID)
        self.assertIn('Duplicidade: Order bump "Lista de compras de fieltro" pra quem escolheu completo', saida)
        self.assertNotIn("quem escolheu basico", saida)  # no Básico o bump não repete nada
        s = [x for x in self.o()["escada"]["sugestoes"] if x["tipo"] == "duplicidade"]
        self.assertEqual(len(s), 1)
        self.assertEqual(s[0]["estado"], "pendente")
        # com a aprovação do Rafael, o bump sai só do Completo e o checkout fica marcado pra revisar
        rodar("decidir", OID, s[0]["id"], "aprovar", "--motivo", "Rafael aprovou")
        bump = self.o()["escada"]["itens"]["bump:lista-de-compras-de-fieltro"]
        self.assertEqual(bump["planos"], ["basico"])

    def test_rodar_de_novo_nao_duplica_nem_cria_ficha(self):
        rodar("analisar", OID)
        o1 = self.o()
        saida = rodar("analisar", OID)
        rodar("carregar", OID)
        o2 = self.o()
        self.assertIn("nada novo, nada duplicado", saida)
        self.assertEqual(len(o1["escada"]["sugestoes"]), len(o2["escada"]["sugestoes"]))
        self.assertEqual(set(o1["escada"]["itens"]), set(o2["escada"]["itens"]))
        self.assertEqual(len(o1["escada"]["analises"]), len(o2["escada"]["analises"]))
        self.assertEqual(o2["partes"]["ficha"]["versao"], 1)
        self.assertFalse((self.p / "_versoes" / "ficha").exists())

    def test_sugerir_upsell_usa_irma_e_feedback_e_nao_mexe_no_checkout(self):
        antes = self.o()
        saida = rodar("sugerir", OID, "--tipo", "upsell")
        self.assertIn(f"oferta irmã {IRMA}", saida)
        self.assertIn("pedido real de cliente: ahora quiero uno grande para la puerta", saida)
        self.assertIn("Checkout e flow continuam como estão", saida)
        depois = self.o()
        self.assertEqual(antes["recursos"], depois["recursos"])
        self.assertEqual(antes["partes"]["checkout"], depois["partes"]["checkout"])
        self.assertEqual(antes["escada"]["itens"], depois["escada"]["itens"])  # upsell continua em aberto
        chk = rodar("para-checkout", OID)
        self.assertNotIn("Upsell:", chk.split("NÃO configurar")[0])
        self.assertIn("NÃO configurar", chk)
        # pedir de novo não duplica
        rodar("sugerir", OID, "--tipo", "upsell")
        self.assertEqual(sum(1 for s in self.o()["escada"]["sugestoes"] if s["alvo"] == f"upsell:{IRMA}"), 1)
        # só com a aprovação vira item aprovado e vai pro checkout
        sid = next(s["id"] for s in self.o()["escada"]["sugestoes"] if s["alvo"] == f"upsell:{IRMA}")
        rodar("decidir", OID, sid, "aprovar")
        self.assertIn("Upsell: Nacimiento grande para la puerta", rodar("para-checkout", OID))
        oferta_md = (self.p / "OFERTA.md").read_text(encoding="utf-8")
        self.assertIn("Escada comercial e jornada do comprador", oferta_md)
        self.assertIn("pedido real de cliente", (self.p / "05-ficha" / "jornada.md").read_text(encoding="utf-8"))

    def test_item_aprovado_nao_muda_sem_o_rafael(self):
        with self.assertRaises(SystemExit):
            rodar("item", OID, "--tipo", "bonus", "--nome", "Lista de compras de fieltro", "--planos", "basico")

    def test_resultados_do_bump_por_plano(self):
        csv = self.tmp / "checkout.csv"
        linhas = ["pedido,quando,status,valor,item,plano,comprador"]
        for n in range(1, 7):
            plano = "completo" if n <= 3 else "basico"
            linhas.append(f"P{n},2026-12-02T10:00:00-06:00,aprovada,{200 if plano == 'completo' else 100},principal,{plano},c{n}")
            linhas.append(f"P{n},2026-12-02T10:00:00-06:00,exibida,0,Lista de compras de fieltro,{plano},c{n}")
        for n in (1, 4):
            linhas.append(f"P{n},2026-12-02T10:00:00-06:00,aprovada,29,Lista de compras de fieltro,"
                          f"{'completo' if n <= 3 else 'basico'},c{n}")
        csv.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            metricas.main(["--dados", dados._FORCADO, "importar", "checkout", str(csv), "--oferta", OID])
        saida = rodar("analisar", OID)
        self.assertIn('"Lista de compras de fieltro" no plano completo: 1 de 3 compradores elegíveis que viram', saida)
        self.assertIn("no plano basico: 1 de 3", saida)


if __name__ == "__main__":
    unittest.main()
