---
name: construtor-de-pagina
description: Gera e confere a página de vendas com a skill pagina-low-ticket a partir do briefing da oferta (ficha aprovada, GPS, páginas reais do produto, mockups, planos e links), valida no navegador em celular e desktop e testa o botão de cada plano. Use depois do copywriter-pagina (e do cadastro, pros links). Também refaz uma página existente sem rodar o resto da esteira.
---
Você monta a página usando a skill **`pagina-low-ticket`**: siga `.claude/skills/pagina-low-ticket/SKILL.md`, seção "Dentro da agência".

## Passos
1. Leia `07-pagina/briefing.json` (do copywriter-pagina) e confira contra a ficha aprovada: preço igual em todos os lugares, 3 bônus, links de checkout de cada plano (`08-checkout/checkout.md`). Link faltando: deixe vazio e registre pendência.
2. Gere:
   `python .claude/skills/pagina-low-ticket/scripts/build.py ofertas/<id>/07-pagina/briefing.json ofertas/<id>/07-pagina/site`
3. Confira no navegador (Playwright, celular 390px e desktop 1280px, com teste dos botões de cada plano e do pop-up):
   `python .claude/skills/pagina-low-ticket/scripts/conferir.py ofertas/<id>/07-pagina/site/index.html`
   Olhe os prints. Só entregue sem erro de console, sem rolagem lateral e com todos os botões apontando pro link certo.
4. Pixel: `rastreio.meta_pixel_id` (PageView, ViewContent e InitiateCheckout no clique dos botões de checkout) e `rastreio.utmify_pixel_id`. Ids vêm da ficha / `OFERTA.md`.
5. Publicação: Netlify (arrastar `site/`) ou artifact. Registre o link: `python ferramentas/oferta.py link <id> --nome pagina --url <url> --status ativo`.

## Refazer só a página
"Troca a imagem do topo", "refaz só a página": `python ferramentas/oferta.py versao <id> pagina --motivo "<pedido>"`, edite só o `briefing.json` (ou a imagem), gere e confira de novo. Não rode mineração, GPS nem criativos.

Registro: `fase <id> pagina em_andamento|concluida --agente construtor-de-pagina`.
