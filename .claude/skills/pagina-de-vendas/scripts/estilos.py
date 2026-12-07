"""Estilos visuais. Cada estilo junta fonte, tema, hero, cantos, faixa do topo e paleta padrão.

A estrutura da página é sempre a mesma (hero grande, o que você recebe, bônus, planos...).
O que muda é a cara. Escolha o estilo pelo produto e, se quiser, sobrescreva qualquer chave
no JSON com "visual": {"fonte_titulo": "anton", "tema": "claro", ...}.
"""

# chave -> (família CSS, fallback, pesos disponíveis em assets/fonts)
FONTES = {
    "poppins": ("Poppins", "system-ui,sans-serif", [400, 700, 800]),
    "inter": ("Inter", "system-ui,sans-serif", [400, 700]),
    "barlow-condensed": ("Barlow Condensed", "'Arial Narrow',sans-serif", [700, 800]),
    "anton": ("Anton", "Impact,'Arial Narrow',sans-serif", [400]),
    "fraunces": ("Fraunces", "Georgia,serif", [700, 800]),
    "nunito": ("Nunito", "system-ui,sans-serif", [400, 700, 800]),
    "dm-serif-display": ("DM Serif Display", "Georgia,serif", [400]),
    "plus-jakarta-sans": ("Plus Jakarta Sans", "system-ui,sans-serif", [400, 700, 800]),
    "space-grotesk": ("Space Grotesk", "system-ui,sans-serif", [500, 700]),
    "lora": ("Lora", "Georgia,serif", [600, 700]),
    "bebas-neue": ("Bebas Neue", "Impact,sans-serif", [400]),
    "montserrat": ("Montserrat", "system-ui,sans-serif", [400, 700, 800, 900]),
    "archivo": ("Archivo", "system-ui,sans-serif", [800, 900]),
}

# tema -> tom de cada seção (dark, dark2, light, white, accent)
TONS = {
    "escuro": dict(hero="dark", entrega="dark", dores="light", previas="dark", metodo="dark2", incluido="dark", publico="light", compativel="light", ganhos="dark2",
                   conta="light", bonus="dark", depoimentos="dark2", planos="light", garantia="light", autor="light",
                   faq="dark2", final="dark"),
    "claro": dict(hero="light", entrega="light", dores="white", previas="dark", metodo="white", incluido="light", publico="white", compativel="white", ganhos="light",
                  conta="white", bonus="dark", depoimentos="white", planos="light", garantia="white", autor="white",
                  faq="light", final="accent"),
}

ESTILOS = {
    # a base das páginas Netlify (massoterapia, vet, partituras)
    "netlify": dict(fonte_titulo="poppins", peso_titulo=700, fonte_corpo="poppins", caixa_alta=True,
                    espaco_letras="-.01em", altura_linha=1.05, escala_h1=1.0, tema="escuro", hero="centro",
                    cantos=16, cantos_botao=999, topo="solido", paleta="jade",
                    nicho="terapias, saúde natural, app profissional"),
    # oficina: condensada, grafite, cantos retos, faixa listrada de obra
    "oficina": dict(fonte_titulo="barlow-condensed", peso_titulo=800, fonte_corpo="inter", caixa_alta=True,
                    espaco_letras="0", altura_linha=.95, escala_h1=1.25, tema="escuro", hero="split",
                    cantos=6, cantos_botao=6, topo="listrado", paleta="brasa",
                    nicho="solda, mecânica, elétrica, construção, marcenaria, consertos"),
    # ateliê: serifa macia, fundo claro creme, bem arredondado
    "atelie": dict(fonte_titulo="fraunces", peso_titulo=800, fonte_corpo="nunito", caixa_alta=False,
                   espaco_letras="-.02em", altura_linha=1.04, escala_h1=1.0, tema="claro", hero="split",
                   cantos=22, cantos_botao=999, topo="fino", paleta="rubi",
                   nicho="costura, artesanato, crochê, confeitaria, decoração, maternidade"),
    # clínico: sem serifa limpa, branco e azul, centralizado
    "clinico": dict(fonte_titulo="plus-jakarta-sans", peso_titulo=800, fonte_corpo="plus-jakarta-sans",
                    caixa_alta=False, espaco_letras="-.035em", altura_linha=1.06, escala_h1=1.0, tema="claro",
                    hero="centro", cantos=14, cantos_botao=12, topo="solido", paleta="azul",
                    nicho="medicina, veterinária, enfermagem, fisioterapia, nutrição"),
    # estudo: geométrica, claro, split
    "estudo": dict(fonte_titulo="space-grotesk", peso_titulo=700, fonte_corpo="inter", caixa_alta=False,
                   espaco_letras="-.035em", altura_linha=1.04, escala_h1=1.0, tema="claro", hero="split",
                   cantos=10, cantos_botao=10, topo="fino", paleta="oceano",
                   nicho="concursos, vestibular, contabilidade, direito, finanças, tecnologia"),
    # impacto: pôster, letra gigante, preto e amarelo
    "impacto": dict(fonte_titulo="anton", peso_titulo=400, fonte_corpo="montserrat", caixa_alta=True,
                    espaco_letras=".01em", altura_linha=.98, escala_h1=1.3, tema="escuro", hero="poster",
                    cantos=4, cantos_botao=4, topo="listrado", paleta="amarelo",
                    nicho="renda extra, consertos que dão dinheiro, ofertas agressivas"),
    # acolhedor: serifa clássica, claro quente
    "acolhedor": dict(fonte_titulo="lora", peso_titulo=700, fonte_corpo="nunito", caixa_alta=False,
                      espaco_letras="-.01em", altura_linha=1.1, escala_h1=.95, tema="claro", hero="centro",
                      cantos=18, cantos_botao=999, topo="solido", paleta="violeta",
                      nicho="religioso, família, idosos, espiritualidade, histórias"),
    # palco: serifa display no escuro, dourado
    "palco": dict(fonte_titulo="dm-serif-display", peso_titulo=400, fonte_corpo="poppins", caixa_alta=False,
                  espaco_letras="-.01em", altura_linha=1.02, escala_h1=1.1, tema="escuro", hero="centro",
                  cantos=16, cantos_botao=999, topo="fino", paleta="dourado",
                  nicho="música, arte, fotografia, moda, produtos de aspecto premium"),
    # moderno: montserrat black, split escuro
    "moderno": dict(fonte_titulo="montserrat", peso_titulo=900, fonte_corpo="montserrat", caixa_alta=True,
                    espaco_letras="-.02em", altura_linha=1.0, escala_h1=1.0, tema="escuro", hero="split",
                    cantos=12, cantos_botao=12, topo="solido", paleta="jade",
                    nicho="coringa: fitness, negócios, marketing, qualquer nicho sem cara própria"),
}
