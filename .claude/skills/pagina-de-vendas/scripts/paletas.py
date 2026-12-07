"""Paletas prontas. Cada uma replica (ou segue a lógica) das páginas da Netlify do operador.

Chaves:
  ac / ac_deep  -> cor de destaque e versão escura (títulos .ac/.ac-d, ícones, selos)
  hl            -> segundo destaque (ícone de presente dos bônus, faixa do topo)
  dark / navy / beige -> fundos escuros (hero, incluído, bônus, FAQ)
  cream         -> fundo claro (dores, planos, garantia, autor)
  ink / ink_soft / ink_muted / line -> textos e bordas nas seções claras
  hero_top / hero_mid -> degradê do hero (termina em dark)
  card_dark / card_line -> cards escuros (FAQ, depoimentos)
  btn_from / btn_to / btn_text -> botão principal (pode ser de outra cor, como no Vet)
  topbar_bg / topbar_text -> faixa do topo
  glow          -> brilho atrás do mockup (r,g,b)
"""

PALETAS = {
    # massoterapiachinesa.netlify.app
    "jade": dict(
        ac="#1e9e7e", ac_deep="#0f6b55", hl="#d4a24c",
        dark="#0d1512", navy="#101915", beige="#16211c", cream="#f4f7f3",
        ink="#14201b", ink_soft="#4a5a52", ink_muted="#869089", line="#dce5de",
        hero_top="#13201a", hero_mid="#0f1814", card_dark="#1d2b25", card_line="#2c3b34",
        btn_from="#22b08c", btn_to="#0f6b55", btn_text="#ffffff",
        topbar_bg="#d4a24c", topbar_text="#1b1408", glow="197,216,178",
    ),
    # vetilustrada.netlify.app (azul + botão laranja)
    "azul": dict(
        ac="#1f7ad6", ac_deep="#0d4f9a", hl="#d4a24c",
        dark="#0a1628", navy="#0d1b30", beige="#12233b", cream="#f3f7fc",
        ink="#0f1f33", ink_soft="#4a5b70", ink_muted="#7f8da0", line="#d9e4f1",
        hero_top="#10213a", hero_mid="#0c1a2f", card_dark="#16294a", card_line="#22385c",
        btn_from="#ff9a2e", btn_to="#e5640a", btn_text="#ffffff",
        topbar_bg="#d4a24c", topbar_text="#1b1408", glow="150,190,240",
    ),
    # partituraspiano.netlify.app (preto arroxeado + dourado)
    "dourado": dict(
        ac="#e3b04b", ac_deep="#8f6114", hl="#e3b04b",
        dark="#0c0b10", navy="#121118", beige="#17151e", cream="#f8f5ee",
        ink="#17151c", ink_soft="#55515e", ink_muted="#8b8794", line="#e6e1d6",
        hero_top="#18161f", hero_mid="#110f16", card_dark="#1f1c27", card_line="#2e2a38",
        btn_from="#f4cb6c", btn_to="#c38b27", btn_text="#1a1206",
        topbar_bg="#f8f5ee", topbar_text="#17151c", glow="227,176,75",
    ),
    # nova: oficina, solda, mecânica, elétrica (grafite + laranja de brasa)
    "brasa": dict(
        ac="#f26b1d", ac_deep="#b8470b", hl="#ffc23d",
        dark="#0f1114", navy="#13161a", beige="#181b20", cream="#f5f3f0",
        ink="#16181c", ink_soft="#50555e", ink_muted="#8a8f98", line="#e5e0d9",
        hero_top="#1a1d22", hero_mid="#121418", card_dark="#1f2329", card_line="#2f343c",
        btn_from="#ff8a3d", btn_to="#d9520c", btn_text="#ffffff",
        topbar_bg="#ffc23d", topbar_text="#1d1503", glow="255,150,80",
    ),
    # nova: saúde da mulher, beleza, fitness feminino
    "rubi": dict(
        ac="#e0336f", ac_deep="#a3164a", hl="#f5b544",
        dark="#140c10", navy="#190f14", beige="#20131a", cream="#fbf4f6",
        ink="#21121a", ink_soft="#5c4651", ink_muted="#927c87", line="#f0dde4",
        hero_top="#24121b", hero_mid="#190d13", card_dark="#2a1822", card_line="#3b2431",
        btn_from="#f0457f", btn_to="#b81953", btn_text="#ffffff",
        topbar_bg="#f5b544", topbar_text="#241703", glow="240,120,160",
    ),
    # nova: religioso, espiritualidade, idiomas
    "violeta": dict(
        ac="#8b5cf6", ac_deep="#5b2fc4", hl="#f2c14e",
        dark="#0e0b18", navy="#120e1f", beige="#181327", cream="#f6f4fb",
        ink="#18142a", ink_soft="#544e68", ink_muted="#8c869e", line="#e2ddf0",
        hero_top="#1b1530", hero_mid="#130f22", card_dark="#211a35", card_line="#30284a",
        btn_from="#9d74ff", btn_to="#5b2fc4", btn_text="#ffffff",
        topbar_bg="#f2c14e", topbar_text="#221803", glow="170,140,255",
    ),
    # nova: concursos, finanças, contabilidade, direito
    "oceano": dict(
        ac="#0ea5c6", ac_deep="#0b6d86", hl="#f4c04e",
        dark="#08141a", navy="#0b1a22", beige="#0f222c", cream="#f1f7f9",
        ink="#0c1c24", ink_soft="#465b66", ink_muted="#7d909a", line="#d6e5ea",
        hero_top="#0f2530", hero_mid="#0a1a22", card_dark="#14303c", card_line="#1f4352",
        btn_from="#ffb02e", btn_to="#e07b06", btn_text="#1d1203",
        topbar_bg="#f4c04e", topbar_text="#1d1503", glow="120,210,235",
    ),
}

PALETAS["amarelo"] = dict(
    ac="#ffd21f", ac_deep="#8a6d00", hl="#ff5a1f",
    dark="#0b0b0c", navy="#111113", beige="#161618", cream="#f6f4ee",
    ink="#141414", ink_soft="#4f4f52", ink_muted="#8a8a8e", line="#e4e1d8",
    hero_top="#19191b", hero_mid="#101011", card_dark="#1d1d20", card_line="#2d2d31",
    btn_from="#ffe066", btn_to="#ffc400", btn_text="#141100",
    topbar_bg="#ffd21f", topbar_text="#141100", glow="255,210,31",
)

NICHO_SUGERIDO = {
    "jade": "terapias, massoterapia, saúde natural, fisioterapia, nutrição",
    "azul": "medicina, veterinária, enfermagem, estudos técnicos",
    "dourado": "música, artes, artesanato, culinária premium",
    "brasa": "solda, mecânica, elétrica, construção, oficina, marcenaria",
    "rubi": "beleza, estética, fitness feminino, maternidade",
    "violeta": "religioso, espiritualidade, idiomas, desenvolvimento pessoal",
    "oceano": "concursos, contabilidade, direito, finanças, tecnologia",
}


# ------------------------------------------------------------------ paleta sob medida
import colorsys


def _hex(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c * 255))):02x}" for c in rgb)


def _hls(h):
    return colorsys.rgb_to_hls(*_hex(h))


def _mk(hh, l, s):
    return _to_hex(colorsys.hls_to_rgb(hh, max(0, min(1, l)), max(0, min(1, s))))


def _lum(h):
    def ch(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = _hex(h)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contraste(a, b):
    la, lb = _lum(a), _lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def _ajusta(cor, fundo, alvo, passo):
    """escurece (passo<0) ou clareia (passo>0) até bater o contraste alvo"""
    hh, l, s = _hls(cor)
    for _ in range(60):
        if contraste(_mk(hh, l, s), fundo) >= alvo:
            break
        l += passo
    return _mk(hh, l, s)


def derivar(principal, destaque, fundo_escuro=None):
    """Monta a paleta inteira a partir de 2 cores que representam o produto/público.

    principal: a cor do nicho (títulos, ícones, botão)
    destaque: a segunda cor (faixa do topo, selo do número, ícone dos bônus)
    fundo_escuro: opcional, cor base dos fundos escuros (senão sai da principal, quase preta)
    """
    hh, l, s = _hls(principal)
    if fundo_escuro:
        dh, dl, ds = _hls(fundo_escuro)
    else:
        dh, dl, ds = hh, 0.065, min(s, 0.3)
    dark = _mk(dh, dl, ds)
    cream = _mk(hh, 0.965, min(0.45, s * 0.6 + 0.1))
    ac = _ajusta(principal, dark, 4.2, 0.02)          # legível em fundo escuro
    ac_deep = _ajusta(_mk(hh, l * 0.8, s), cream, 5.0, -0.02)  # legível em fundo claro
    btn_from = _mk(*_hls(ac)[:1], min(0.85, _hls(ac)[1] + 0.06), _hls(ac)[2])
    btn_to = _mk(hh, max(0.18, _hls(ac)[1] - 0.12), s)
    btn_text = "#ffffff" if contraste("#ffffff", btn_to) >= 3.2 else "#141414"
    return dict(
        ac=ac, ac_deep=ac_deep, hl=destaque,
        dark=dark, navy=_mk(dh, dl + 0.02, ds), beige=_mk(dh, dl + 0.04, ds),
        cream=cream, ink=_mk(hh, 0.1, min(s, 0.25)), ink_soft=_mk(hh, 0.36, min(s, 0.12)),
        ink_muted=_mk(hh, 0.56, min(s, 0.1)), line=_mk(hh, 0.885, min(s, 0.3)),
        hero_top=_mk(dh, dl + 0.04, ds), hero_mid=_mk(dh, dl + 0.015, ds),
        card_dark=_mk(dh, dl + 0.07, ds), card_line=_mk(dh, dl + 0.14, ds),
        btn_from=btn_from, btn_to=btn_to, btn_text=btn_text,
        topbar_bg=destaque, topbar_text="#141414" if contraste("#141414", destaque) >= 4.5 else "#ffffff",
        glow=",".join(str(round(c * 255)) for c in _hex(_mk(hh, 0.7, s))),
        pill_text="#ffffff" if contraste("#ffffff", ac) >= 3 else "#141414",
    )
