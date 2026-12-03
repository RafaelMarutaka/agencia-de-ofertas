"""Testes do registro de ofertas. Rodar na raiz: python -m unittest discover -s testes"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.path.insert(0, str(RAIZ / "escritorio"))
import oferta  # noqa: E402
import montagem  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "ofertas").mkdir()
        shutil.copytree(RAIZ / "ofertas" / "_modelo", self.tmp / "ofertas" / "_modelo")
        self._raiz = oferta.RAIZ
        oferta.RAIZ = self.tmp
        self.eventos = self.tmp / "eventos.jsonl"
        self._ev = oferta._registrar_evento
        import evento
        oferta._registrar_evento = lambda *a, **k: evento.registrar(*a, arquivo=self.eventos, **k)

    def tearDown(self):
        oferta.RAIZ = self._raiz
        oferta._registrar_evento = self._ev
        shutil.rmtree(self.tmp)

    def run_cli(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            oferta.main(list(args))
        return buf.getvalue()

    def o(self, oid="atlas-mx"):
        return json.loads((self.tmp / "ofertas" / oid / "oferta.json").read_text(encoding="utf-8"))


class TestFluxo(Base):
    def test_nova_por_nicho_cria_estrutura_indice_e_atual(self):
        self.run_cli("nova", "atlas-mx", "--entrada", "nicho", "atlas fisioterapia", "--mercado", "MX", "--canal", "os-dois")
        p = self.tmp / "ofertas" / "atlas-mx"
        for pasta in ("01-referencia", "02-raio-x", "03-modelagens", "04-gps", "05-ficha", "06-produto", "07-pagina", "13-resultados"):
            self.assertTrue((p / pasta).is_dir(), pasta)
        self.assertTrue((p / "OFERTA.md").exists())
        self.assertTrue((p / "05-ficha" / "ficha.md").exists())
        idx = json.loads((self.tmp / "ofertas" / "_indice.json").read_text())
        self.assertEqual(idx["atual"], "atlas-mx")
        self.assertEqual(idx["ofertas"][0]["parte"], "referencia")
        self.assertIn("inicio", self.eventos.read_text())

    def test_nova_por_link_ja_registra_referencia(self):
        self.run_cli("nova", "ref-link", "--entrada", "link", "https://exemplo.com/oferta", "--canal", "direct")
        o = self.o("ref-link")
        self.assertEqual(o["decisoes"]["referencia"]["link"], "https://exemplo.com/oferta")
        self.assertEqual(o["partes"]["referencia"]["estado"], "concluida")
        self.assertEqual(o["partes"]["x1"]["estado"], "nao_se_aplica")
        self.assertEqual(oferta.proxima(o), "raio-x")

    def test_escolhas_separadas_e_delegada_exige_motivo(self):
        self.run_cli("nova", "atlas-mx")
        self.run_cli("escolha", "atlas-mx", "referencia", "https://lib/1", "--titulo", "Atlas X")
        with self.assertRaises(SystemExit):
            self.run_cli("escolha", "atlas-mx", "modelagem", "4", "--delegada")
        self.run_cli("escolha", "atlas-mx", "modelagem", "4", "--cor", "amarela", "--titulo", "Guia de motobombas")
        o = self.o()
        self.assertEqual(o["decisoes"]["referencia"]["valor"], "https://lib/1")
        self.assertEqual(o["decisoes"]["modelagem"]["numero"], 4)
        self.assertEqual(o["nome"], "Guia de motobombas")
        self.assertEqual(oferta.proxima(o), "raio-x")  # raio-x ainda pendente

    def test_trocar_modelagem_arquiva_e_marca_dependentes(self):
        self.run_cli("nova", "atlas-mx")
        self.run_cli("escolha", "atlas-mx", "modelagem", "2", "--titulo", "A")
        (self.tmp / "ofertas/atlas-mx/03-modelagens/escolhida.md").write_text("modelagem 2")
        self.run_cli("fase", "atlas-mx", "gps", "concluida")
        self.run_cli("escolha", "atlas-mx", "modelagem", "4", "--titulo", "B")
        o = self.o()
        self.assertEqual(o["partes"]["gps"]["estado"], "desatualizada")
        self.assertTrue((self.tmp / "ofertas/atlas-mx/_versoes/modelagem-escolhida/v1/03-modelagens/escolhida.md").exists())
        self.assertEqual(o["decisoes_anteriores"][0]["numero"], 2)

    def test_refazer_so_a_pagina_nao_mexe_em_gps_nem_criativos(self):
        self.run_cli("nova", "atlas-mx")
        for p in ("referencia", "raio-x", "modelagens", "gps", "ficha", "criativos", "pagina", "revisao", "montagem"):
            self.run_cli("fase", "atlas-mx", p, "concluida", "--sem-evento")
        pag = self.tmp / "ofertas/atlas-mx/07-pagina/site"
        pag.mkdir(parents=True)
        (pag / "index.html").write_text("<h1>v1</h1>")
        saida = self.run_cli("versao", "atlas-mx", "pagina", "--motivo", "trocar a imagem do topo")
        o = self.o()
        self.assertEqual(o["partes"]["pagina"]["versao"], 2)
        self.assertEqual(o["partes"]["gps"]["estado"], "concluida")
        self.assertEqual(o["partes"]["criativos"]["estado"], "concluida")
        self.assertEqual(o["partes"]["revisao"]["estado"], "desatualizada")
        self.assertEqual(o["partes"]["montagem"]["estado"], "desatualizada")
        self.assertTrue((self.tmp / "ofertas/atlas-mx/_versoes/pagina/v1/07-pagina/site/index.html").exists())
        self.assertIn("Continua igual", saida)

    def test_troca_de_preco_aponta_onde_ficou_o_valor_antigo(self):
        self.run_cli("nova", "atlas-mx")
        self.run_cli("preco", "atlas-mx", "--plano", "completo", "--valor", "R$ 19,90")
        self.run_cli("aprovar", "atlas-mx", "ficha")
        site = self.tmp / "ofertas/atlas-mx/07-pagina/site"
        site.mkdir(parents=True)
        (site / "index.html").write_text("<p>por R$ 19,90</p>\n<p>outro</p>")
        (self.tmp / "ofertas/atlas-mx/09-x1/mensagens.md").write_text("Fica 19,90 no Pix")
        self.run_cli("recurso", "atlas-mx", "--tipo", "checkout", "--plataforma", "wiapy", "--id", "77", "--nome", "Completo")
        self.run_cli("fase", "atlas-mx", "pagina", "concluida", "--sem-evento")
        saida = self.run_cli("preco", "atlas-mx", "--plano", "completo", "--valor", "R$ 24,90")
        o = self.o()
        self.assertIn("07-pagina/site/index.html:1", saida)
        self.assertIn("09-x1/mensagens.md:1", saida)
        textos = " ".join(x["texto"] for x in o["pendencias"])
        self.assertIn("wiapy checkout 77", textos)
        self.assertEqual(o["partes"]["ficha"]["estado"], "aguardando_rafael")
        self.assertEqual(o["partes"]["ficha"]["versao"], 2)
        self.assertEqual(o["partes"]["pagina"]["estado"], "desatualizada")

    def test_recurso_e_idempotente(self):
        self.run_cli("nova", "atlas-mx")
        self.run_cli("recurso", "atlas-mx", "--tipo", "pixel", "--plataforma", "meta", "--id", "123")
        saida = self.run_cli("recurso", "atlas-mx", "--tipo", "pixel", "--plataforma", "meta", "--id", "123", "--nome", "X")
        self.assertIn("reaproveite", saida)
        self.assertEqual(len(self.o()["recursos"]), 1)

    def test_entrega_em_tres_estados(self):
        self.run_cli("nova", "atlas-mx")
        self.run_cli("entrega", "atlas-mx", "amostra", "--nota", "3 de 100 fichas")
        with self.assertRaises(SystemExit):
            self.run_cli("entrega", "atlas-mx", "verificada", "--link", "x", "--acesso-testado")
        self.run_cli("entrega", "atlas-mx", "final", "--nota", "100 de 100")
        with self.assertRaises(SystemExit):
            self.run_cli("entrega", "atlas-mx", "verificada", "--link", "https://drive/x")
        self.run_cli("entrega", "atlas-mx", "verificada", "--link", "https://drive/x", "--acesso-testado")
        md = (self.tmp / "ofertas/atlas-mx/OFERTA.md").read_text()
        self.assertIn("**Liberada pra vender:** sim", md)

    def test_encontrar_por_palavra_comum(self):
        self.run_cli("nova", "atlas-mx", "--nome", "Atlas de Fisioterapia")
        self.run_cli("nova", "moldes-br", "--nome", "Moldes Pet")
        saida = self.run_cli("encontrar", "abre minha oferta do Atlas")
        self.assertTrue(saida.startswith("atlas-mx"))

    def test_migrar_formato_antigo(self):
        antiga = self.tmp / "ofertas" / "velha"
        antiga.mkdir()
        (antiga / "ficha.md").write_text("Status: aprovada\n- Referência (link): https://lib/9\n- Nome: Kit Velho\n")
        (antiga / "raio-x.md").write_text("x")
        (antiga / "status.md").write_text("| Fase | Agente | Situação |\n|---|---|---|\n| Ideias | gerador | feito |\n")
        self.run_cli("migrar", str(antiga))
        o = self.o("velha")
        self.assertEqual(o["nome"], "Kit Velho")
        self.assertEqual(o["partes"]["raio-x"]["caminhos"], ["raio-x.md"])
        self.assertEqual(o["partes"]["ficha"]["estado"], "aprovada")
        self.assertEqual(o["partes"]["modelagens"]["estado"], "concluida")
        self.assertTrue((antiga / "raio-x.md").exists())


class TestMaterialECampanhaManuais(Base):
    """O entregável e a campanha na Meta são do Rafael; a agência especifica, prepara e analisa."""

    def test_material_nao_trava_a_esteira(self):
        self.run_cli("nova", "atlas-mx", "--canal", "direct")
        for p in ("referencia", "raio-x", "modelagens", "modelagem-escolhida", "gps"):
            self.run_cli("fase", "atlas-mx", p, "concluida", "--sem-evento")
        self.run_cli("aprovar", "atlas-mx", "ficha")
        o = self.o()
        self.assertEqual(o["partes"]["produto"]["agente"], "rafael")
        self.assertNotEqual(oferta.proxima(o), "produto")
        self.assertEqual(oferta.proxima(o), "checkout")
        for p in ("checkout", "copy-anuncios", "organico", "plano-de-midia"):
            self.run_cli("fase", "atlas-mx", p, "concluida", "--sem-evento")
        self.assertEqual(oferta.proxima(self.o()), "pagina")  # página não espera o material
        md = (self.tmp / "ofertas/atlas-mx/OFERTA.md").read_text()
        self.assertIn("Material (produção sua", md)
        self.assertIn("Capa: ainda não recebido", md)
        self.assertTrue((self.tmp / "ofertas/atlas-mx/06-produto/capa").is_dir())
        self.assertTrue((self.tmp / "ofertas/atlas-mx/06-produto/LEIA-ME.md").exists())

    def test_material_do_rafael_atualiza_so_o_que_usa(self):
        self.run_cli("nova", "atlas-mx")
        for p in ("pagina", "criativos", "copy-anuncios", "revisao"):
            self.run_cli("fase", "atlas-mx", p, "concluida", "--sem-evento")
        fora = self.tmp / "downloads"; fora.mkdir()
        for n in ("capa.png", "p1.png", "p2.png", "p3.png"):
            (fora / n).write_bytes(b"img")
        saida = self.run_cli("material", "atlas-mx", "--tipo", "capa", "--arquivo", str(fora / "capa.png"))
        self.assertTrue((self.tmp / "ofertas/atlas-mx/06-produto/capa/capa.png").exists())
        self.assertIn("Página de vendas", saida)
        self.run_cli("material", "atlas-mx", "--tipo", "amostra", *sum((["--arquivo", str(fora / n)] for n in ("p1.png", "p2.png", "p3.png")), []))
        o = self.o()
        self.assertEqual(o["partes"]["pagina"]["estado"], "desatualizada")
        self.assertEqual(o["partes"]["criativos"]["estado"], "desatualizada")
        self.assertEqual(o["partes"]["copy-anuncios"]["estado"], "concluida")
        self.assertEqual(o["partes"]["revisao"]["estado"], "desatualizada")
        self.assertTrue(o["entrega"]["amostra_pronta"])
        self.assertEqual(len([m for m in o["material"] if m["tipo"] == "amostra"]), 3)
        self.run_cli("material", "atlas-mx", "--tipo", "produto", "--link", "https://drive/produto", "--nota", "o produto está pronto")
        o = self.o()
        self.assertTrue(o["entrega"]["produto_final_pronto"])
        self.assertFalse(o["entrega"].get("entrega_verificada"))
        self.assertEqual(o["partes"]["produto"]["estado"], "concluida")
        self.assertIn({"nome": "produto", "url": "https://drive/produto"}, [{"nome": l["nome"], "url": l["url"]} for l in o["links"]])
        listagem = self.run_cli("material", "atlas-mx")
        self.assertIn("falta\tBônus", listagem)

    def test_agencia_nao_registra_campanha_criada_por_ela(self):
        self.run_cli("nova", "atlas-mx")
        for tipo in ("campanha", "conjunto", "anuncio"):
            with self.assertRaises(SystemExit):
                self.run_cli("recurso", "atlas-mx", "--tipo", tipo, "--plataforma", "meta", "--id", "1")
        with self.assertRaises(SystemExit):
            self.run_cli("fase", "atlas-mx", "campanha", "concluida")

    def test_pacote_pronto_espera_o_rafael_e_campanha_vinculada_vai_pra_analise(self):
        self.run_cli("nova", "atlas-mx", "--canal", "x1")
        for p in oferta.ORDEM:
            if p not in ("resultados", "produto", "pagina"):
                self.run_cli("fase", "atlas-mx", p, "concluida", "--sem-evento")
        r = oferta.resumo_para_indice(self.o())
        self.assertEqual((r["estado"], r["agente"]), ("aguardando_rafael", "rafael"))
        self.assertIn("Próximo passo é seu", (self.tmp / "ofertas/atlas-mx/OFERTA.md").read_text())
        self.run_cli("campanha", "atlas-mx", "--id", "120200", "--nome", "[ATLAS] TESTE")
        self.run_cli("campanha", "atlas-mx", "--id", "120200")  # idempotente
        o = self.o()
        self.assertEqual(len(oferta.campanhas_vinculadas(o)), 1)
        self.assertEqual(o["recursos"][0]["origem"], "criada pelo Rafael no Gerenciador")
        self.assertEqual(o["partes"]["resultados"]["estado"], "em_andamento")
        self.assertEqual(oferta.proxima(o), "resultados")
        r = oferta.resumo_para_indice(o)
        self.assertEqual(r["agente"], "gestor-de-trafego")
        self.assertEqual(r["campanhas"], ["120200"])

    def test_oferta_antiga_com_campanha_da_agencia_fica_no_historico(self):
        self.run_cli("nova", "velha-mx")
        arq = self.tmp / "ofertas/velha-mx/oferta.json"
        d = json.loads(arq.read_text())
        d["partes"].pop("montagem")
        d["partes"]["campanha"] = {"estado": "concluida", "versao": 1, "aprovada": None, "agente": "gestor-de-campanha", "versoes": []}
        d["partes"]["produto"]["agente"] = "produtor-do-material"
        d["partes"]["produto"]["estado"] = "concluida"
        d["recursos"] = [{"tipo": "campanha", "plataforma": "meta", "id": "999", "nome": "antiga"}]
        arq.write_text(json.dumps(d))
        (self.tmp / "ofertas/velha-mx/11-campanha/campanha.md").write_text("ids antigos")
        saida = self.run_cli("estado", "velha-mx")
        o = self.o("velha-mx")
        self.assertEqual(o["partes"]["montagem"]["estado"], "nao_se_aplica")
        self.assertEqual(o["partes_antigas"]["campanha"]["estado"], "concluida")
        self.assertEqual(o["partes"]["produto"]["agente"], "produtor-do-material")  # histórico preservado
        self.assertIn("(fluxo antigo)", saida)
        self.assertIn("`999` antiga", saida)
        self.assertTrue((self.tmp / "ofertas/velha-mx/11-campanha/campanha.md").exists())


class TestPacoteDeMontagem(Base):
    def setUp(self):
        super().setUp()
        self._raiz_m = montagem.RAIZ
        montagem.RAIZ = self.tmp

    def tearDown(self):
        montagem.RAIZ = self._raiz_m
        super().tearDown()

    def escrever(self, anuncios, canal="direct"):
        arq = self.tmp / "ofertas/atlas-mx/11-campanha/anuncios.json"
        d = json.loads(arq.read_text())
        d.update(conta="CA 2", canal=canal, anuncios=anuncios,
                 campanha={"nome": "[ATLAS] [MX] - TESTE", "objetivo": "Vendas", "estrutura": "1-1-1 CBO", "orcamento_diario": "MX$100"})
        arq.write_text(json.dumps(d, ensure_ascii=False))

    def test_pacote_por_anuncio_com_arquivo_copy_botao_e_utm(self):
        self.run_cli("nova", "atlas-mx", "--canal", "direct")
        crit = self.tmp / "ofertas/atlas-mx/10-anuncios/criativos"
        (crit / "A1-G1.mp4").write_bytes(b"v")
        self.escrever([
            {"id": "A1-G1", "conjunto": "ABERTO - dor", "arquivo": "10-anuncios/criativos/A1-G1.mp4", "texto_principal": "Texto A1",
             "titulo": "Título A1", "descricao": "Desc", "botao": "Saiba mais", "destino": "https://atlas.netlify.app/"},
            {"id": "A2-G1", "arquivo": "10-anuncios/criativos/A2-G1.mp4", "texto_principal": "Texto A2", "titulo": "T",
             "botao": "Saiba mais", "destino": ""},
        ])
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit):
            montagem.main(["atlas-mx", "--registrar"])
        md = (self.tmp / "ofertas/atlas-mx/11-campanha/montagem-manual.md").read_text()
        self.assertIn("### Anúncio 1 · `A1-G1`", md)
        self.assertIn("Texto A1", md)
        self.assertIn("**Botão (chamada pra ação):** Saiba mais", md)
        self.assertIn("https://atlas.netlify.app/?utm_source=FB", md)
        self.assertIn("A2-G1: arquivo não encontrado", md)
        self.assertIn("A2-G1: sem link de destino", md)
        self.assertIn("não criou nada na Meta", md)
        self.assertEqual(self.o()["partes"]["montagem"]["estado"], "bloqueada")
        # Rafael manda o arquivo e a página é publicada: pacote fica completo
        (crit / "A2-G1.mp4").write_bytes(b"v")
        self.escrever([
            {"id": "A1-G1", "arquivo": "10-anuncios/criativos/A1-G1.mp4", "texto_principal": "Texto A1", "titulo": "Título A1",
             "botao": "Saiba mais", "destino": "https://atlas.netlify.app/"},
            {"id": "A2-G1", "arquivo": "10-anuncios/criativos/A2-G1.mp4", "texto_principal": "Texto A2", "titulo": "T",
             "botao": "Saiba mais", "destino": "https://atlas.netlify.app/"},
        ])
        with contextlib.redirect_stdout(io.StringIO()):
            montagem.main(["atlas-mx", "--registrar"])
        self.assertEqual(self.o()["partes"]["montagem"]["estado"], "concluida")

    def test_x1_usa_enviar_mensagem_e_whatsapp(self):
        self.run_cli("nova", "atlas-mx", "--canal", "x1")
        (self.tmp / "ofertas/atlas-mx/10-anuncios/criativos/B1.mp4").write_bytes(b"v")
        self.escrever([{"id": "B1", "arquivo": "10-anuncios/criativos/B1.mp4", "texto_principal": "Oi", "titulo": "T",
                        "botao": "Saiba mais", "destino": "whatsapp"}], canal="x1")
        _, _, faltas, avisos = montagem.montar("atlas-mx")
        self.assertEqual(faltas, [])
        self.assertTrue(any("fora do padrão X1" in x for x in avisos))
        md = (self.tmp / "ofertas/atlas-mx/11-campanha/montagem-manual.md").read_text()
        self.assertIn("WhatsApp:", md)


class TestPortabilidade(Base):
    def test_decisao_fica_so_na_oferta_e_substitui_a_anterior(self):
        self.run_cli("nova", "oferta-a")
        self.run_cli("nova", "oferta-b")
        self.run_cli("decisao", "oferta-a", "--tema", "CTA", "--valor", "Quero minhas fichas", "--motivo", "pedido")
        self.run_cli("decisao", "oferta-a", "--tema", "cta", "--valor", "Quero o atlas agora")
        a, b = self.o("oferta-a"), self.o("oferta-b")
        ativas = [x for x in a["decisoes_oferta"] if not x.get("substituida")]
        self.assertEqual([(x["tema"], x["valor"]) for x in ativas], [("cta", "Quero o atlas agora")])
        self.assertNotIn("decisoes_oferta", b)
        self.assertIn("Quero o atlas agora", (self.tmp / "ofertas/oferta-a/OFERTA.md").read_text())
        self.assertNotIn("Quero o atlas", (self.tmp / "ofertas/oferta-b/OFERTA.md").read_text())

    def test_exportar_e_importar_em_outra_raiz_preserva_historico(self):
        self.run_cli("nova", "atlas-mx", "--nome", "Atlas")
        self.run_cli("escolha", "atlas-mx", "modelagem", "4", "--titulo", "Guia")
        self.run_cli("decisao", "atlas-mx", "--tema", "cta", "--valor", "Saiba mais")
        (self.tmp / "ofertas/atlas-mx/07-pagina/site").mkdir(parents=True)
        (self.tmp / "ofertas/atlas-mx/07-pagina/site/index.html").write_text("ok")
        self.run_cli("versao", "atlas-mx", "pagina", "--motivo", "topo")
        zipado = self.run_cli("exportar", "atlas-mx").strip()
        # "outra conta": raiz nova, sem a oferta
        outra = Path(tempfile.mkdtemp()); (outra / "ofertas").mkdir()
        oferta.RAIZ = outra
        try:
            self.run_cli("importar", zipado)
            o = self.o_em(outra, "atlas-mx")
            self.assertEqual(o["decisoes"]["modelagem"]["numero"], 4)
            self.assertEqual(o["partes"]["pagina"]["versao"], 2)
            self.assertTrue((outra / "ofertas/atlas-mx/_versoes/pagina/v1/07-pagina/site/index.html").exists())
            self.assertIn("oferta importada", (outra / "ofertas/atlas-mx/historico.md").read_text())
            saida = self.run_cli("estado", "atlas-mx")
            self.assertIn("cta", saida)
            with self.assertRaises(SystemExit):
                self.run_cli("importar", zipado)
        finally:
            oferta.RAIZ = self.tmp
            shutil.rmtree(outra)

    def test_flows_lista_os_recursos_de_todas_as_ofertas(self):
        self.run_cli("nova", "a")
        self.run_cli("recurso", "a", "--tipo", "flow", "--plataforma", "leona", "--id", "999", "--nome", "FUNIL A - BR")
        saida = self.run_cli("flows")
        self.assertIn("999\tFUNIL A - BR\toferta a", saida)

    def test_idioma_pelo_mercado_e_escolha_limpa_bloqueio(self):
        self.run_cli("nova", "x-mx", "--mercado", "MX")
        self.assertEqual(self.o("x-mx")["idioma"], "es-MX")
        self.run_cli("fase", "x-mx", "modelagem-escolhida", "aguardando_rafael", "--bloqueio", "Qual das 10?", "--sem-evento")
        self.run_cli("escolha", "x-mx", "modelagem", "4", "--titulo", "Guia")
        self.assertEqual(self.o("x-mx")["partes"]["modelagem-escolhida"]["bloqueio"], "")

    def o_em(self, raiz, oid):
        return json.loads((raiz / "ofertas" / oid / "oferta.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
