"""Testes do histórico de aprendizado (X1, TSL e VSL). Rodar na raiz: python -m unittest discover -s testes"""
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
import aprendizado  # noqa: E402
import trafego  # noqa: E402
import gps_contagem  # noqa: E402


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "ofertas").mkdir()
        shutil.copytree(RAIZ / "ofertas" / "_modelo", self.tmp / "ofertas" / "_modelo")
        self._raiz, self._ev = oferta.RAIZ, oferta._registrar_evento
        oferta.RAIZ = self.tmp
        oferta._registrar_evento = None
        self.cli_oferta("nova", "kit-mx", "--nome", "Kit MX", "--entrada", "nicho", "kit", "--mercado", "MX", "--canal", "x1")
        self.cli_oferta("nova", "guia-br", "--nome", "Guia BR", "--entrada", "nicho", "guia", "--mercado", "BR", "--canal", "direct")

    def tearDown(self):
        oferta.RAIZ, oferta._registrar_evento = self._raiz, self._ev
        shutil.rmtree(self.tmp)

    def cli_oferta(self, *args):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            oferta.main(list(args))

    def ap(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            aprendizado.main(list(args))
        return buf.getvalue()

    def regs(self, oid):
        return aprendizado.ler(oid)


class TestHistorico(Base):
    def test_versoes_no_ar_e_substituicao(self):
        self.ap("componente", "guia-br", "--tipo", "pagina", "--chave", "tsl", "--versao", "v1", "--desde", "2026-11-01",
                "--elemento", "botao_premium=premium")
        self.ap("registrar", "guia-br", "--tipo", "mudanca", "--titulo", "troquei o link do Premium", "--data", "2026-11-05",
                "--origem", "rafael", "--componente", "pagina:tsl=v2")
        self.assertIn("pagina:tsl=v1", self.ap("no-ar", "guia-br", "--data", "2026-11-03"))
        saida = self.ap("no-ar", "guia-br", "--data", "2026-11-06")
        self.assertIn("pagina:tsl=v2", saida)
        self.assertNotIn("pagina:tsl=v1", saida)
        mud = [r for r in self.regs("guia-br") if r["tipo"] == "mudanca"][0]
        self.assertEqual(mud["no_ar"], ["pagina:tsl=v1"])  # o que estava no ar ANTES da mudança
        self.assertEqual(mud["canal"], "direct")

    def test_erro_atualizacao_e_releitura_preservam_o_original(self):
        self.ap("registrar", "guia-br", "--tipo", "erro", "--titulo", "botão do Premium abre o checkout do Básico",
                "--data", "2026-11-09", "--sintoma", "sem venda Premium", "--causa", "link trocado", "--causa-status", "confirmada",
                "--condicao", "destino=tsl")
        self.ap("atualizar", "guia-br", "A-0001", "--correcao", "link certo na v3")
        base = aprendizado.consolidado("guia-br")
        self.assertEqual(aprendizado.status_erro(base["A-0001"]), "corrigido")
        self.ap("atualizar", "guia-br", "A-0001", "--verificacao", "conferido no celular")
        base = aprendizado.consolidado("guia-br")
        self.assertEqual(aprendizado.status_erro(base["A-0001"]), "verificado")
        self.assertEqual(base["A-0001"]["causa"], "link trocado")  # original intacto
        with self.assertRaises(SystemExit):
            self.ap("releitura", "guia-br", "A-0001", "--leitura", "x")  # sem o porquê da época, recusa
        self.ap("releitura", "guia-br", "A-0001", "--leitura", "era medição", "--categoria", "medicao",
                "--por-que-parecia-razoavel", "na época não tinha o extrato")
        md = (oferta.pasta("guia-br") / "14-aprendizado" / "APRENDIZADO.md").read_text(encoding="utf-8")
        self.assertIn("Por que a original parecia razoável: na época não tinha o extrato", md)
        self.assertEqual(len(self.regs("guia-br")), 4)  # nada foi reescrito, só acrescentado
        self.assertIn("## Aprendizado", (oferta.pasta("guia-br") / "OFERTA.md").read_text(encoding="utf-8"))

    def test_simultaneas_e_aviso_de_repeticao_com_condicoes(self):
        self.ap("registrar", "guia-br", "--tipo", "erro", "--titulo", "botão do Premium abria o checkout do Básico",
                "--data", "2026-11-09", "--causa", "link do Premium trocado", "--causa-status", "confirmada",
                "--condicao", "canal=direct", "--condicao", "destino=vsl")
        self.ap("veiculacao", "guia-br", "--anuncio", "A1", "--destino", "tsl", "--desde", "2026-11-01")
        avisos = aprendizado.checar("guia-br", "trocar o link do botão Premium")
        self.assertTrue(avisos)
        self.assertIn("canal=direct (vale de novo)", avisos[0])
        self.assertIn("destino=vsl (hoje é tsl)", avisos[0])
        self.assertEqual(aprendizado.checar("kit-mx", "trocar o link do botão Premium"), [])  # outro canal não entra
        self.ap("registrar", "guia-br", "--tipo", "mudanca", "--titulo", "gancho novo", "--data", "2026-11-10")
        self.ap("registrar", "guia-br", "--tipo", "mudanca", "--titulo", "preço novo", "--data", "2026-11-10")
        regs = aprendizado._ler_aplicado("guia-br")
        gancho = next(r for r in regs if r.get("titulo") == "gancho novo")
        self.assertTrue(any("preço novo" in x for x in aprendizado.simultaneas("guia-br", gancho, regs)))

    def test_mesmo_arquivo_em_dois_destinos_fica_separado(self):
        self.ap("veiculacao", "guia-br", "--anuncio", "A1", "--arquivo", "a.mp4", "--destino", "tsl", "--desde", "2026-11-01")
        self.ap("veiculacao", "guia-br", "--anuncio", "A1", "--arquivo", "a.mp4", "--destino", "vsl", "--desde", "2026-11-01")
        self.assertEqual(len(aprendizado.veiculacoes_no_ar("guia-br", "2026-11-02")), 2)

    def test_exemplo_fica_fora_das_buscas(self):
        ex = oferta.pasta("_exemplo-teste")
        (ex / "14-aprendizado").mkdir(parents=True)
        (ex / "14-aprendizado" / "historico.jsonl").write_text(json.dumps(
            {"id": "A-0001", "tipo": "erro", "titulo": "pixel duplicado no checkout", "canal": "direct", "data": "2026-11-01",
             "exemplo": True}) + "\n", encoding="utf-8")
        self.assertIn("nada parecido", self.ap("buscar", "pixel duplicado checkout"))
        self.assertIn("_exemplo-teste", self.ap("buscar", "pixel duplicado checkout", "--exemplos"))


class TestLeituras(Base):
    def leitura(self, oid, nome, dados):
        arq = oferta.pasta(oid) / "13-resultados" / nome
        arq.parent.mkdir(parents=True, exist_ok=True)
        arq.write_text(json.dumps(dados), encoding="utf-8")
        _md, saida = trafego.analisar(dados)
        return aprendizado.registrar_leitura(arq, dados, saida), saida

    def test_x1_indicadores_pendente_e_margem(self):
        d = {"oferta": "kit-mx", "canal": "x1", "mercado": "MX", "periodo": {"inicio": "2026-11-01", "fim": "2026-11-07"},
             "moeda": "MX$", "janela_confirmacao_h": 72, "economia": {"cpa_maximo": 60.0, "custo_variavel_por_venda": 0.0},
             "itens": [{"id": "A1", "nome": "A1", "gasto": 300.0, "vendas": {"leona": 2},
                        "entradas": {"conversas": 150, "fonte": "leona"}, "compradores_unicos": 2,
                        "financeiro": {"receita_recebida": 230.0, "ja_liquida": True, "reembolsos": 0.0},
                        "x1": {"fluxo": "paga_antes", "conversas": 150, "instrucao_pagamento": 70, "pagamentos_confirmados": 2,
                               "pendentes": {"qtd": 5, "metodo": "oxxo", "valor": 500.0}}}]}
        rid, saida = self.leitura("kit-mx", "a.json", d)
        ind = saida[0]["indicadores"]
        self.assertAlmostEqual(ind["custo_entrada"], 2.0)
        self.assertAlmostEqual(ind["custo_comprador"], 150.0)
        self.assertAlmostEqual(ind["margem"], -70.0)
        self.assertAlmostEqual(ind["margem_100"], -70.0 / 150 * 100)
        self.assertEqual(saida[0]["leitura"], "pagamento-pendente")  # não é desempenho ruim ainda
        md, _ = trafego.analisar(d)
        self.assertIn("dentro da janela de 72 h ainda não contam como perda", md)
        self.assertIn("conversas (contatos identificados na Leona)", md)
        r = next(x for x in self.regs("kit-mx") if x["id"] == rid)
        self.assertEqual(r["destino"], "x1")

    def test_tsl_erro_de_checkout_so_cliques_e_venda_sem_anuncio(self):
        d = {"oferta": "guia-br", "canal": "direct", "destino": "tsl", "periodo": {"inicio": "2026-11-01", "fim": "2026-11-07"},
             "moeda": "R$", "economia": {"cpa_maximo": 7.0}, "vendas_sem_anuncio": {"compradores": 2, "origem": "sem utm"},
             "itens": [{"id": "A1", "nome": "A1", "gasto": 70.0, "vendas": {"checkout": 9}, "compradores_unicos": 9,
                        "entradas": {"visitas": 300, "tipo": "visitante_unico"},
                        "financeiro": {"receita_recebida": 90.0, "taxas": None, "reembolsos": 0.0},
                        "funil": {"visitas": 300, "secao_vista": {"secao": "amostra", "n": 60, "posicao": "fim"}},
                        "checkout_planos": [{"botao": "premium", "abriu": "basico"}]},
                       {"id": "A2", "nome": "A2", "gasto": 70.0, "vendas": {"checkout": 3}, "funil": {"cliques": 150}}]}
        md, saida = trafego.analisar(d)
        self.assertEqual(saida[0]["leitura"], "erro-operacional")
        self.assertIn("ERRO VERIFICÁVEL", md)
        self.assertIn("ainda não sabemos quantas pessoas carregaram a página", md)
        self.assertIn("Hipótese de visibilidade", md)
        self.assertIn("taxas da plataforma de pagamento", saida[0]["indicadores"]["custos_ausentes"])
        self.assertIn("Cobertura de atribuição: 86%", md)  # 12 atribuídos de 14
        self.assertIn("sem distribuir entre criativos", md)

    def test_vsl_denominadores_e_proximos(self):
        self.ap("componente", "guia-br", "--tipo", "vsl", "--chave", "vsl", "--versao", "v1", "--desde", "2026-11-01",
                "--elemento", "primeira_demonstracao=95")
        d = {"oferta": "guia-br", "canal": "direct", "destino": "vsl", "periodo": {"inicio": "2026-11-01", "fim": "2026-11-07"},
             "moeda": "R$", "economia": {"cpa_maximo": 7.0, "custo_variavel_por_venda": 0.5},
             "itens": [{"id": "V", "nome": "A1 → VSL", "gasto": 70.0, "vendas": {"checkout": 8}, "compradores_unicos": 8,
                        "entradas": {"visitas": 280, "tipo": "sessao"}, "funil": {"visitas": 280}, "financeiro": {"receita_recebida": 100.0, "taxas": 6.0, "reembolsos": 0.0},
                        "vsl": {"plays": 120, "alcance": {"30": 84, "95": 31}, "marcos": {"primeira_demonstracao": 95},
                                "compras_sem_play": 2}}]}
        md, _ = trafego.analisar(d)
        self.assertIn("31 chegaram = 26% de quem deu play, 11% das visitas", md)
        self.leitura("guia-br", "v.json", d)
        self.assertIn("31 de 120 plays", self.ap("vsl", "guia-br", "--data", "2026-11-03"))
        prox = self.ap("proximos", "--oferta", "guia-br")
        self.assertIn("1:35", prox)
        self.assertNotIn("4.", prox)  # no máximo três

    def test_proximos_poe_medicao_antes_de_hipotese(self):
        self.ap("registrar", "kit-mx", "--tipo", "teste", "--titulo", "gancho novo", "--hipotese", "abrir com prévia")
        self.ap("registrar", "kit-mx", "--tipo", "erro", "--titulo", "pagamento OXXO não marca pago", "--causa", "webhook",
                "--causa-status", "confirmada")
        prox = self.ap("proximos", "--oferta", "kit-mx")
        self.assertLess(prox.index("OXXO"), prox.index("abrir com prévia"))


class TestObjecoes(unittest.TestCase):
    def test_conta_uma_vez_por_conversa_e_separa_hipotese(self):
        linhas = [
            {"conversa": "c1", "resultado": "pagou", "objecoes": ["como recebo"]},
            {"conversa": "c1", "resultado": "desconhecido", "objecoes": ["Como recebo", "é seguro"]},  # mesma conversa
            {"conversa": "c2", "resultado": "sem_pagamento_confirmado", "objecoes": ["é seguro"]},
            {"conversa": "c3", "objecoes": ["como recebo"]},  # sem vínculo com pagamento
            {"conversa": "c4", "tipo": "hipotese", "trecho": "saiu do player em 1:10"},
        ]
        r = gps_contagem.contar_objecoes(linhas)
        self.assertEqual(r["conversas"], 3)
        self.assertEqual(r["grupos"]["pagou"], 1)
        self.assertEqual(r["por_obj"]["como recebo"]["pagou"], 1)
        self.assertEqual(r["por_obj"]["como recebo"]["desconhecido"], 1)
        self.assertEqual(sum(r["por_obj"]["é seguro"].values()), 2)
        md = gps_contagem.relatorio_objecoes(r)
        self.assertIn("não são objeções ditas pelo público", md)
        self.assertIn("grupo pequeno", md)


if __name__ == "__main__":
    unittest.main()
