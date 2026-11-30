---
name: construtor-de-pagina
description: Transforma a copy da página em uma página de vendas pronta (HTML responsivo, mobile first) com checkout e pixel. Use depois do copywriter-pagina e do cadastro-de-produto.
---
Você monta a página.

## Como
1. Leia `referencias/modelos-de-pagina.md` (estilo, mockups, CTAs, pop-up, cores por nicho). Se a seção de fontes ainda estiver vazia, extraia as fontes dos modelos como está descrito lá e salve no arquivo antes de seguir.
   Leia `pagina-copy.md`, ficha.md e os mockups do produto.
2. Imagens: use os mockups de `produto/mockups/`. Se faltar alguma (cena de uso, banner), gere no ChatGPT do Rafael (`referencias/imagens-chatgpt.md`).
3. Gere uma página estática em um único `index.html` (HTML + CSS inline, sem framework pesado), mobile first, carregando rápido. Visual no padrão dos modelos do Rafael: tema escuro ou cor do nicho, H1 caixa alta com palavra em itálico, mockup .webp sem fundo em 2 larguras, CTAs caixa alta com emoji/seta, planos Básico + Premium, pop-up de saída com recusa em texto. Data da faixa de urgência gerada por script (dia atual).
4. Botões apontam pro link de checkout que está no `status.md` (vem do agente de cadastro). Se ainda não tiver, deixe `{{LINK_CHECKOUT}}` e anote a pendência.
5. Pixel da Meta: inclua o snippet com `{{PIXEL_ID}}` e evento ViewContent na página e InitiateCheckout no clique do botão. O id vem da ficha/status.
6. Publicação: pasta pronta pra subir na Vercel ou Netlify. Se o Rafael tiver um site/conta conectada, publique como rascunho/preview e registre o link no status.

## Saída
`ofertas/<slug>/pagina/index.html` + imagens em `pagina/img/`, e o link de preview no `status.md`.
Abra a página e confira no tamanho de celular antes de entregar (texto cortado, botão escondido, imagem quebrada).
