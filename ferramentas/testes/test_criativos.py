"""Regressões locais. Execute com python -m unittest discover -s ferramentas/testes."""
import json
import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import criativos
import oferta
import montagem


class TestCriativos(unittest.TestCase):
    def test_buscas(self):
        urls = criativos.buscar(" mão & tecido ")
        self.assertEqual(list(urls), ["TikTok", "Pexels", "Pixabay", "Mixkit"])
        self.assertEqual(urls["TikTok"], "https://www.tiktok.com/search?q=m%C3%A3o%20%26%20tecido")
        self.assertTrue(all("%26" in v and " " not in v for v in urls.values()))
        with self.assertRaises(ValueError):
            criativos.buscar(" ")

    def test_montagem_recusa_arquivo_de_imagem(self):
        base = Path(__file__).resolve().parent
        with patch.object(oferta, "carregar", return_value={}), patch.object(
            oferta, "pasta", return_value=base
        ), patch.object(Path, "exists", return_value=True), patch.object(
            Path, "is_file", return_value=True
        ), patch.object(Path, "write_text"), patch.object(Path, "read_text") as ler:
            for arquivo, recusar in [("foto.JPG", True), ("animacao.gif", True),
                                     ("capa.png", True), ("corte.mp4", False)]:
                ler.return_value = json.dumps({"anuncios": [{"id": "A1", "arquivo": arquivo}]})
                with patch.object(Path, "stat", return_value=Path(__file__).stat()):
                    erros = montagem.montar("teste")[2]
                self.assertEqual(any("entregue vídeo" in e for e in erros), recusar)

    def test_abertura_em_ambos_os_mercados(self):
        raiz = Path(__file__).resolve().parents[2]
        for d in ("producao-de-criativos", "producao-de-criativos-latam"):
            ref = raiz / ".claude" / "skills" / d / "references"
            guia = (ref / "etapa-materiais.md").read_text(encoding="utf-8")
            self.assertIn("ação visível desde 0 s", guia)
            self.assertIn("primeiro no TikTok", guia)
            self.assertNotIn("cena de abertura quando nenhum fundo", guia)
            self.assertIn("0 s", (ref / "etapa-conferencia.md").read_text(encoding="utf-8"))

    def test_rankings_independentes(self):
        a = dict(plataforma="TikTok", url="https://example.org/1", views=1000,
                 likes=10, comentarios=4, compartilhamentos=1, seguidores=20)
        b = dict(plataforma="TikTok", url="https://example.org/2", views=400, likes=60)
        c = dict(plataforma="Reels", url="https://example.org/3", views=0)
        r = criativos.ranking([b, a, dict(a, url=a["url"] + "?src=feed"), c])
        self.assertEqual(len(r["repetidos"]), 1)
        tt = r["plataformas"]["tiktok"]
        self.assertEqual(tt["amostra"], 2)
        self.assertEqual(tt["views"][0]["views_por_seguidor"], 50)
        self.assertEqual(tt["views"][0]["interacao_pct"], 1.5)
        self.assertEqual(tt["likes"][0]["curtidas_pct"], 15)
        self.assertIsNone(tt["likes"][0]["interacao_pct"])
        self.assertEqual(r["plataformas"]["reels"]["likes"], [])
        self.assertIsNone(r["plataformas"]["reels"]["views"][0]["curtidas_pct"])

    def test_contagem_e_limite(self):
        video = dict(plataforma="Shorts", url="https://www.youtube.com/watch?v=")
        r = criativos.ranking([dict(video, url=video["url"] + str(i), views=i) for i in range(12)])
        self.assertEqual([x["views"] for x in r["plataformas"]["shorts"]["views"]], list(range(11, 1, -1)))
        for v in (-1, "2k", True, 2.5):
            with self.assertRaises(ValueError):
                criativos.ranking([dict(video, views=v)])

    def test_compatibilidade(self):
        for estado in ("pendente", "concluida", "em_andamento"):
            o = oferta.normalizar({"partes": {"criativos": {"estado": estado}}})
            parte = o["partes"]["broll"]
            self.assertEqual(parte["agente"], "diretor-de-brolls")
            self.assertEqual(parte["estado"], "pendente" if estado == "pendente" else "nao_se_aplica")
            self.assertIn("broll", oferta.dependentes("copy-anuncios"))
            self.assertIn("criativos", oferta.dependentes("broll"))
            self.assertEqual(oferta.normalizar(o)["partes"]["criativos"]["estado"], estado)

    def test_manifesto(self):
        raiz = Path(__file__).resolve().parent
        pasta = raiz / "ofertas" / "teste"
        a = dict(peca="A1", fala="agulha", arquivo="biblioteca-cenas/a.mp4", autor="Equipe",
                 origem="próprio", licenca="autorização local", uso_comercial=True,
                 conferido_em="2026-12-01", inicio_s=1, fim_s=4)
        with patch.object(Path, "is_file", return_value=True), patch.object(
            criativos, "analisar", return_value=dict(sha256="x", duracao_s=4)
        ):
            r = criativos.conferir([a, dict(a, arquivo="biblioteca-cenas/b.mp4")], raiz, pasta)
            self.assertEqual(r["arquivos_unicos"], 1)
            self.assertTrue(r["cortes"][1]["duplicado_de"])
            for mod in (dict(arquivo="../a.mp4"), dict(arquivo="ofertas/outra/a.mp4"),
                        dict(uso_comercial=False), dict(licenca=""), dict(inicio_s=4),
                        dict(fim_s=4.1), dict(inicio_s=-1), dict(fim_s=float("nan"))):
                with self.assertRaises(ValueError):
                    criativos.conferir([dict(a, **mod)], raiz, pasta)


if __name__ == "__main__":
    unittest.main()
