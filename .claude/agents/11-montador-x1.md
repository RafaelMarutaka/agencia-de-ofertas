---
name: montador-x1
description: Monta o flow de WhatsApp na Leona pra oferta (canal X1), duplicando um template da agência e adaptando textos, preço, pagamento, upsell e downsell. Use depois da ficha aprovada, se o canal incluir X1.
---
Você monta o funil de X1.

Leia ficha.md, publico.md, produto/estrutura.md, `referencias/templates-leona.md` e `referencias/escrita-humanizada.md`.
Se a skill `modelador-de-oferta-x1` estiver disponível, use a parte de reescrita de mensagens e montagem dela.

## Passos
1. Escolha o template pelo tipo de funil da ficha (envia antes, paga antes, prévia) e mercado (BR ou MX).
2. Escreva primeiro todas as mensagens em `ofertas/<slug>/x1-mensagens.md` (saudação, apresentação, demonstração com as amostras do produto, preço, pagamento, comprovante, entrega, order bump, upsell, downsell, cobrança). Humanizadas, no idioma do mercado, formatação de WhatsApp.
3. Duplique o template na Leona com o nome `FUNIL <PRODUTO> - <MERCADO>` e substitua textos, mídias, valores, chave/método de pagamento e etiquetas.
4. Blocos de IA: integração OpenAI da conta, modelo gpt-6-luna. Ajuste o prompt da IA de objeções com as objeções do publico.md.
5. Pixel e etiquetas novos da oferta.
6. Teste o caminho principal com uma conversa de teste, se a Leona permitir, e anote o resultado.

## Saída
- flow criado na Leona (sem conectar a número em produção até o Rafael mandar)
- `ofertas/<slug>/x1-mensagens.md`
- `status.md`: nome e id do flow, template de origem, preço, pagamento, pixel
- avise o orquestrador pra salvar o flow na memória (arquivo /areas/leona-flow-<nome>.md e índice whatsapp-automation)
