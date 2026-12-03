"""Testes da ferramenta do pesquisador-de-mercado (ferramentas/pesquisa.py), numa raiz temporária."""
import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
import pesquisa  # noqa: E402


def rodar(*args):
    buf = io.StringIO()
    codigo = 0
    with redirect_stdout(buf):
        try:
            pesquisa.main(list(args))
        except SystemExit as e:
            codigo = e.code if isinstance(e.code, int) else 1
    return codigo, buf.getvalue()


class TestPesquisa(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "conhecimento").mkdir()
        for pasta in ("marketing", "edicao-de-video"):
            shutil.copytree(RAIZ / "conhecimento" / pasta, self.tmp / "conhecimento" / pasta,
                            ignore=shutil.ignore_patterns("*.md") if pasta == "marketing" else None)
            shutil.copy(RAIZ / "conhecimento" / pasta / "_modelo.md", self.tmp / "conhecimento" / pasta / "_modelo.md")
        shutil.copy(RAIZ / "conhecimento" / "rotinas.json", self.tmp / "conhecimento" / "rotinas.json")
        (self.tmp / "conhecimento" / "edicao-de-video" / "referencias.jsonl").unlink(missing_ok=True)
        self.raiz_antiga = pesquisa.RAIZ
        pesquisa.RAIZ = self.tmp
        self.inv = self.tmp / "lista.json"
        from datetime import timedelta
        hoje = pesquisa.agora().date()
        d = lambda dias: (hoje - timedelta(days=dias)).strftime("%Y%m%d")
        self.inv.write_text(json.dumps([
            {"id": "AAA", "title": "Escala com VSL | Fulano - Segredos da Escala #002", "duration": 3000, "upload_date": d(40)},
            {"id": "BBB", "title": "Copy que vende | Ciclano - Segredos da Escala #001", "duration": 1800, "upload_date": d(10)},
            {"id": "CCC", "title": "Funil X1 parte 1 | Beltrano - Segredos da Escala #003", "duration": 1200, "upload_date": d(300)},
            {"id": "DDD", "title": "Funil X1 parte 2 | Beltrano - Segredos da Escala #003", "duration": 1300, "upload_date": d(300)},
            {"id": "EEE", "title": "Sem data | Alguém - Segredos da Escala #004", "duration": 900},
        ]), encoding="utf-8")

    def tearDown(self):
        pesquisa.RAIZ = self.raiz_antiga
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_inventario_dedup_partes_e_fila_do_mais_antigo(self):
        self.assertIn("5 novos", rodar("vturb-importar", str(self.inv), "--shorts", "10", "--sem-transmissoes")[1])
        self.assertIn("0 novos, 5 no inventário", rodar("vturb-importar", str(self.inv))[1])
        eps = json.loads((self.tmp / "conhecimento" / "vturb" / "inventario.json").read_text())["episodios"]
        self.assertEqual(eps["CCC"]["tipo"], "parte")
        self.assertIn("DDD", eps["CCC"]["relacionados"])
        self.assertEqual(eps["AAA"]["convidado"], "Fulano")
        # janela de 6 meses: só AAA e BBB valem, do mais novo (BBB, 10 dias) pro mais antigo
        self.assertTrue(rodar("vturb-proximo")[1].startswith("BBB"))
        r = pesquisa.resumo_vturb()
        self.assertEqual((r["episodios"], r["desatualizados"], r["sem_data"]), (2, 2, 1))
        self.assertEqual(r["horas_total"], round(4800 / 3600, 1))

    def test_janela_de_seis_meses(self):
        rodar("vturb-importar", str(self.inv))
        for vid in ("AAA", "BBB"):
            rodar("vturb-status", vid, "bloqueado")
        saida = rodar("vturb-proximo")[1]
        self.assertIn("sem data", saida)  # sobrou só o EEE, sem data, e os desatualizados ficam de fora
        rodar("vturb-data", "EEE", "--data", "2020-01-01")
        self.assertIn("nenhum episódio pendente", rodar("vturb-proximo")[1])
        momento = datetime(2026, 12, 3, 12, 0, tzinfo=pesquisa.fuso())
        self.assertEqual(pesquisa.corte_da_janela(momento).isoformat(), "2026-06-03")
        self.assertFalse(pesquisa.na_janela("2026-06-02", momento))
        self.assertTrue(pesquisa.na_janela("20260603", momento))
        self.assertIsNone(pesquisa.na_janela("a confirmar", momento))
        self.assertEqual(rodar("referencia", "--url", "https://x.com/a/status/1", "--data", "2020-05-01")[0], 2)
        rodar("referencia", "--url", "https://x.com/a/status/2", "--titulo", "Legenda velha", "--tarefas", "legenda")
        rodar("referencia", "--url", "https://x.com/a/status/2", "--data", "2020-05-01")
        self.assertEqual(pesquisa.ler_refs(), [])

    def test_blocos_retomada_lacunas_e_cobertura(self):
        rodar("vturb-importar", str(self.inv))
        rodar("vturb-bloco", "BBB", "--de", "0:00", "--ate", "12:00", "--qualidade", "boa", "--texto", "legenda-auto")
        self.assertIn("já registrado", rodar("vturb-bloco", "BBB", "--de", "0:00", "--ate", "12:00", "--qualidade", "boa", "--texto", "legenda-auto")[1])
        saida = rodar("vturb-proximo")[1]
        self.assertTrue(saida.startswith("BBB"))
        self.assertIn("continuar em 12:00", saida)
        self.assertIn("&t=720s", saida)
        rodar("vturb-lacuna", "BBB", "--de", "12:00", "--ate", "14:00", "--motivo", "áudio cortado")
        c = pesquisa.cobertura_episodio(pesquisa.carregar_inventario()["episodios"]["BBB"])
        self.assertEqual(c["analisado_s"], 720)
        self.assertEqual(c["inacessivel_s"], 120)
        self.assertEqual(c["nao_visto"], [[840, 1800]])
        rodar("vturb-bloco", "BBB", "--de", "14:00", "--ate", "30:00", "--qualidade", "media", "--texto", "audio")
        e = pesquisa.carregar_inventario()["episodios"]["BBB"]
        self.assertEqual(e["status"], "revisao_final")
        self.assertIn("passada final", rodar("vturb-proximo")[1])
        self.assertNotEqual(rodar("vturb-concluir", "BBB", "--notas", "marketing/x.md")[0], 0)  # sem ligações
        self.assertEqual(rodar("vturb-concluir", "BBB", "--ligacoes", "min 3 x min 25: a promessa vale só com tráfego frio",
                               "--notas", "marketing/x.md")[0], 0)
        self.assertEqual(pesquisa.carregar_inventario()["episodios"]["BBB"]["status"], "concluido")
        r = pesquisa.resumo_vturb()
        self.assertEqual(r["qualidade_horas"], {"boa": 0.2, "media": 0.27})
        self.assertTrue(rodar("vturb-proximo")[1].startswith("AAA"))
        self.assertIn("Lacunas", (self.tmp / "conhecimento" / "vturb" / "COBERTURA.md").read_text())

    def test_nao_conclui_episodio_com_trecho_nao_visto(self):
        rodar("vturb-importar", str(self.inv))
        rodar("vturb-bloco", "BBB", "--de", "0:00", "--ate", "10:00", "--qualidade", "boa", "--texto", "legenda-manual")
        codigo, _ = rodar("vturb-concluir", "BBB", "--ligacoes", "x", "--notas", "y")
        self.assertNotEqual(codigo, 0)
        self.assertEqual(pesquisa.carregar_inventario()["episodios"]["BBB"]["status"], "em_andamento")

    def test_mesmos_termos_em_todas_as_plataformas(self):
        destino = self.tmp / "conhecimento" / "edicao-de-video" / "palavras-chave.json"
        destino.write_text(json.dumps({"plataformas": ["youtube", "x", "tiktok"], "plataforma_principal": "x",
                                       "prioritarios": ["claude video edit"], "extras_por_execucao": 2, "grupos": {
            "a": {"termos": ["claude video edit", "claude motion", "remotion"]}, "b": {"termos": ["claude vsl", "vibe editing"]}}}),
            encoding="utf-8")
        busca = pesquisa.proximos_termos()
        self.assertEqual(busca[0][0]["termo"], "claude video edit")  # prioritário em toda execução
        self.assertEqual(len(busca), 3)
        self.assertEqual({t["grupo"] for t, _ in busca[1:]}, {"a", "b"})  # extras variam o grupo
        for t, plats in busca:
            self.assertEqual(plats, ["x", "youtube", "tiktok"])  # todas as plataformas, X primeiro
            for p in plats:
                rodar("termo-usado", t["termo"], "--plataforma", p, "--achados", "5")
        extras_antes = {t["termo"] for t, _ in busca[1:]}
        busca2 = pesquisa.proximos_termos()
        self.assertEqual(busca2[0][0]["termo"], "claude video edit")
        self.assertFalse(extras_antes & {t["termo"] for t, _ in busca2[1:]})  # rodízio dos extras
        self.assertIn("já está", rodar("termo-novo", "Claude Motion", "--grupo", "a")[1])
        rodar("termo-novo", "claude edita vídeo", "--grupo", "pt", "--origem", "título")
        self.assertIn("claude edita vídeo", [t["termo"] for t in pesquisa.todos_os_termos()[1]])

    def test_links_de_busca_so_com_o_que_e_novo(self):
        hoje = pesquisa.agora().date().isoformat()
        q, url = pesquisa.busca_x("claude video edit", pesquisa.agora_iso())
        self.assertIn(f'"claude video edit" since:{hoje}', q)
        self.assertIn("f=live", url)
        q, _ = pesquisa.busca_x("claude motion", "2020-01-01T00:00:00")
        self.assertIn(pesquisa.corte_da_janela().isoformat(), q)  # nunca antes da janela de 6 meses
        for p in ("youtube", "tiktok", "instagram", "github", "reddit", "linkedin", "google"):
            link, desde = pesquisa.link_de_busca(p, "claude video edit")
            self.assertIn("claude", link.lower())
            self.assertEqual(desde, pesquisa.corte_da_janela().isoformat())

    def test_referencias_dedupe_e_busca(self):
        base = ["referencia", "--url", "https://www.youtube.com/watch?v=abc&si=xyz", "--titulo", "Legenda karaokê no Remotion",
                "--autor", "criador pequeno", "--porte", "pequeno", "--tarefas", "legenda sincronizada"]
        self.assertEqual(rodar(*base)[0], 0)
        self.assertEqual(rodar("referencia", "--url", "https://youtube.com/watch?v=abc", "--examinada", "--efeito", "palavra acende", "--segundo", "0:04")[0], 1)
        refs = pesquisa.ler_refs()
        self.assertEqual(len(refs), 1)
        self.assertTrue(refs[0]["examinada"])
        self.assertIn("karaokê", rodar("buscar", "legenda sincronizada")[1])
        self.assertIn("karaokê", rodar("referencias", "--buscar", "caption")[1])

    def test_cursor_dedup(self):
        self.assertEqual(rodar("visto", "x:fulano", "123")[0], 0)
        rodar("cursor", "x:fulano", "123", "--titulo", "thread")
        self.assertEqual(rodar("visto", "x:fulano", "123")[0], 1)
        self.assertIn("já processado", rodar("cursor", "x:fulano", "123")[1])

    def test_fonte_nova_exige_justificativa_e_nao_duplica(self):
        codigo, _ = rodar("fonte-nova", "fulano", "--nome", "Fulano", "--area", "marketing")
        self.assertNotEqual(codigo, 0)
        rodar("fonte-nova", "fulano", "--nome", "Fulano", "--area", "marketing", "--justificativa", "thread X https://x.com/f/1")
        rodar("fonte-nova", "fulano", "--nome", "Fulano", "--area", "marketing", "--justificativa", "vídeo https://youtu.be/z min 3")
        fontes = json.loads((self.tmp / "conhecimento" / "fontes.json").read_text())
        self.assertEqual(len(fontes), 1)
        self.assertEqual(len(fontes["fulano"]["conteudos_que_justificam"]), 2)
        self.assertIn("Fulano", rodar("fontes", "--desde", "7")[1])

    def test_busca_pela_tarefa_com_sinonimos(self):
        self.assertIn("mostrar-ficha-pdf-no-celular", rodar("buscar", "mostrar ficha no celular")[1])
        primeira = rodar("buscar", "como mostro o pdf no telefone", "--area", "edicao")[1].splitlines()[0]
        self.assertIn("celular", primeira)
        primeira = rodar("buscar", "legenda sincronizada")[1].splitlines()[0]
        self.assertIn("Legenda", primeira)
        self.assertIn("nada na base", rodar("buscar", "orçamento de escala")[1])

    def test_nota_nova_nao_duplica(self):
        saida = rodar("nota-nova", "--area", "marketing", "--titulo", "Pouco pagamento no X1", "--tarefas", "muita conversa e pouco pagamento")[1]
        self.assertIn("pouco-pagamento-no-x1.md", saida)
        self.assertIn("já existe", rodar("nota-nova", "--area", "marketing", "--titulo", "Pouco pagamento no X1")[1])
        self.assertIn("Pouco pagamento", rodar("buscar", "conversa no whatsapp sem pagar")[1])
        self.assertIn("Pouco pagamento", rodar("novidades", "--desde", "1")[1])

    def test_alerta_nao_repete(self):
        self.assertEqual(rodar("alerta", "vturb-001-gancho", "--texto", "Gancho X", "--canal", "teste")[0], 0)
        self.assertEqual(rodar("alerta", "vturb-001-gancho", "--texto", "Gancho X")[0], 1)
        self.assertEqual(rodar("alerta", "outro", "--checar")[0], 0)

    def test_navegador_pessoal_exige_bloqueio(self):
        self.assertNotEqual(rodar("navegador", "--fonte", "x:f", "--etapa", "thread", "--usado", "pessoal", "--resultado", "ok")[0], 0)
        rodar("navegador", "--fonte", "x:f", "--etapa", "thread", "--usado", "pessoal", "--resultado", "ok",
              "--bloqueio", "thread pede login no navegador integrado")
        linhas = (self.tmp / "conhecimento" / "estado" / "navegador.jsonl").read_text().splitlines()
        self.assertEqual(len(linhas), 1)
        self.assertNotIn("cookie", linhas[0].lower())

    def test_rotina_so_fica_operacional_pelo_agendador(self):
        rodar("agendada", "novidades", "--tarefa", "Pesquisa: Novidades")
        self.assertIn("esperando a primeira", pesquisa.estado_rotinas()["novidades"]["situacao"])
        rodar("execucao", "novidades", "inicio", "--origem", "manual")
        rodar("execucao", "novidades", "fim", "--origem", "manual")
        self.assertNotEqual(pesquisa.estado_rotinas()["novidades"]["situacao"], "operacional")
        rodar("execucao", "novidades", "inicio", "--origem", "agendador")
        self.assertTrue(pesquisa.estado_rotinas()["novidades"]["em_andamento"])
        rodar("execucao", "novidades", "fim", "--origem", "agendador")
        est = pesquisa.estado_rotinas()["novidades"]
        self.assertEqual(est["situacao"], "operacional")
        self.assertTrue(est["proxima"])
        self.assertEqual(pesquisa.estado_rotinas()["vturb"]["situacao"], "não agendada")
        painel = json.loads((self.tmp / "conhecimento" / "painel.json").read_text())
        self.assertEqual(painel["rotinas"]["novidades"]["situacao"], "operacional")

    def test_cron(self):
        z = pesquisa.fuso()
        quinta = datetime(2026, 12, 3, 13, 0, tzinfo=z)
        self.assertEqual(pesquisa.proxima_do_cron("17 10 * * 2,5", quinta).isoformat(), "2026-12-04T10:17:00-03:00")
        self.assertEqual(pesquisa.proxima_do_cron("23 */6 * * *", quinta).isoformat(), "2026-12-03T18:23:00-03:00")
        self.assertEqual(pesquisa.proxima_do_cron("43 9 * * 1", quinta).isoformat(), "2026-12-07T09:43:00-03:00")

    def test_base_real_do_repositorio_esta_coerente(self):
        pesquisa.RAIZ = self.raiz_antiga
        inv = pesquisa.carregar_inventario()
        self.assertGreaterEqual(len(inv["episodios"]), 183)
        fontes = pesquisa.carregar_fontes()
        for f in fontes.values():
            self.assertTrue(f.get("conteudos_que_justificam"), f)
        for ar, p in pesquisa.todas_as_notas():
            meta, _ = pesquisa.ler_nota(p)
            for campo in ("tarefas", "fonte", "criado", "atualizado"):
                self.assertTrue(meta.get(campo), f"{p.name} sem {campo}")
            if ar == "edicao":
                self.assertIn(meta.get("verificacao"), ("referencia-visual", "metodo-explicado-pelo-autor", "tecnica-reproduzida-pela-agencia"))


if __name__ == "__main__":
    unittest.main()
