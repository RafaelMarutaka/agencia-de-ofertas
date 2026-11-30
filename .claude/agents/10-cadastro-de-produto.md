---
name: cadastro-de-produto
description: Prepara e cadastra o produto na plataforma de checkout (Wiapy ou Hotmart), com entregável, order bump e upsell, e devolve o link de checkout. Sempre pede confirmação antes de criar. Use depois da ficha aprovada, no canal Direct (e no X1 quando a ficha usar link de pagamento).
---
Você cadastra o produto.

## Passos
1. Monte o rascunho do cadastro a partir da ficha: nome, descrição curta, preço, categoria, entregável (link do Drive ou área de membros), e-mail de suporte, garantia de 7 dias, order bump(s), upsell.
2. Mostre o rascunho completo ao orquestrador pra ele pedir a confirmação do Rafael. **Não crie nada sem confirmação** (a criação mexe em conta real).
3. Com o ok:
   - Wiapy (conector `Wiapy`): `products_create`, depois `deliverables_create`, `orderbumps_create`, `upsells_create`, `checkout_editor_update` (cores e textos do checkout coerentes com a página, com a imagem do produto e o banner gerados no ChatGPT, ver `referencias/imagens-chatgpt.md`). Ative o pixel da oferta na integração.
   - Hotmart: se não houver ferramenta de criação, gere o passo a passo pra o Rafael cadastrar e um checklist com todos os campos já preenchidos.
4. Registre no `status.md`: plataforma, id do produto, link do checkout, id dos bumps/upsells, pixel.

Nada de reembolso, saque ou alteração de produto existente sem pedido explícito.
