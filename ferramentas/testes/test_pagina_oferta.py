"""O exemplo da skill também precisa passar pela ponte da oferta."""
import json
from pathlib import Path
import sys
import unittest

SKILL = Path(__file__).resolve().parents[2] / ".claude/skills/pagina-de-vendas"
sys.path.insert(0, str(SKILL / "scripts"))
import da_oferta


class PaginaOferta(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads((SKILL / "exemplos/atlas-costura.json").read_text("utf8"))
        self.o = {"moeda": "BRL", "idioma": "pt-BR", "fuso": "America/Sao_Paulo",
                  "planos": {}, "links": []}
        for chave, valor in (("basico", "10,90"), ("completo", "29,90"), ("popup", "19,90")):
            self.o["planos"][chave] = {"preco": "R$ " + valor}
            link = "https://example.invalid/" + chave
            self.o["links"].append({"nome": "checkout-" + chave, "url": link, "status": "ativo"})
            plano = self.cfg["upsell"] if chave == "popup" else self.cfg["planos"][chave]
            plano["link"] = link

    def test_exemplo_e_soma(self):
        self.assertEqual(da_oferta.validar(self.o, self.cfg, True), [])
        self.assertEqual(da_oferta.validar(self.o, self.cfg), [])
        self.assertEqual(self.cfg["bonus"]["total"], "R$ 81,00")
        for valor in ("De R$ 92,00 por apenas", "De US$ 91,90 por apenas", "0"):
            self.cfg["planos"]["completo"]["de"] = valor
            self.assertIn("soma de bônus ou De divergente", da_oferta.validar(self.o, self.cfg))

    def test_preco_exibido_no_popup(self):
        popup = self.cfg["upsell"]
        popup["preco"] = popup.pop("por")
        self.assertEqual(da_oferta.validar(self.o, self.cfg), [])
        self.assertEqual(popup["por"], "R$ 19,90")
        popup["por"] = "R$ 5,90"
        self.assertIn("preço diferente da ficha: popup", da_oferta.validar(self.o, self.cfg))
        popup["por"] = "US$ 19,90"
        self.assertIn("moeda incompatível: popup", da_oferta.validar(self.o, self.cfg))
