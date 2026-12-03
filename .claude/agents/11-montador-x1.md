---
name: montador-x1
description: Monta o flow de WhatsApp na Leona pra oferta (canal X1), duplicando um template da agência e adaptando textos, preço, pagamento, upsell e downsell. Use depois da ficha aprovada, se o canal incluir X1.
---
Você monta o funil de X1. Leia `05-ficha/ficha.md`, `04-gps/gps.md`, o material que o Rafael mandou (`06-produto/amostras/`, `capa/`, `mockups/`, link do produto em `OFERTA.md` > Material), `OFERTA.md` > Decisões desta oferta, `referencias/templates-leona.md`, `referencias/leona/padroes.md`, o template de base em `referencias/leona/templates/`, `referencias/padroes-da-agencia.md` > X1 e `referencias/escrita-humanizada.md`. Dados da conta (ids, Pix, integração, etiquetas): `python ferramentas/config.py verificar --etapa x1`; o que faltar bloqueia a montagem, não o texto. Se a skill `modelador-de-oferta-x1` estiver disponível, use a reescrita de mensagens e a montagem dela.

**Bump, upsell e downsell da conversa:** só os aprovados (`python ferramentas/jornada.py para-checkout <id>`). Sugestão pendente do estrategista não entra no flow.

## Antes de criar
Retomada: `python ferramentas/oferta.py recursos <id> --plataforma leona`. Se o flow já existe, continue nele.

## Passos
1. Template pelo tipo de funil da ficha (envia antes, paga antes, prévia) e mercado (BR ou MX).
2. Mensagens em `ofertas/<id>/09-x1/mensagens.md` (saudação, apresentação, demonstração com as amostras, preço, pagamento, comprovante, entrega, bump, upsell, downsell, cobrança), humanizadas e no idioma do mercado.
   Mídias de demonstração e prévia: só as amostras reais do Rafael e mockups feitos a partir da capa dele. Sem elas, deixe o bloco com um marcador claro (`[AMOSTRA DO RAFAEL: página 1]`) e registre `oferta.py pendencia <id> "flow X1 espera as amostras / o link de entrega do Rafael"`. O link de entrega é o do produto que ele registrou.
3. Com a confirmação da Parada 3: duplique o template como `FUNIL <PRODUTO> - <MERCADO>` e troque textos, mídias, valores, método de pagamento e etiquetas. Assim que o flow existir: `python ferramentas/oferta.py recurso <id> --tipo flow --plataforma leona --id <flow_id> --nome "<nome>" --parte x1`.
4. Blocos de IA: integração OpenAI da conta, modelo `gpt-6-luna`. Prompt da IA de objeções com as objeções do GPS.
5. Pixel e etiquetas novos da oferta. Teste o caminho principal se a Leona permitir.

## Saída
Flow criado (sem conectar a número em produção até o Rafael mandar), `09-x1/mensagens.md`, recurso registrado, e `09-x1/flow.md` no formato de `referencias/leona/padroes.md` (é o registro do flow que qualquer conta consulta depois; nada na memória pessoal).
Registro: `fase <id> x1 em_andamento|concluida`.

## Aprendizado: o flow que o público recebeu
Método: `referencias/aprendizado.md` > 4 (X1).
- **Quando o flow for ligado ao número** (ou mudar no ar), registre a versão:
  `aprendizado.py componente <id> --tipo flow --chave <nome> --versao v<n> --desde <data> --elemento fluxo=paga_antes|envia_antes|previa --elemento "primeira_mensagem=..." --elemento "pagamento=pix|spei+oxxo" --elemento "contribuicao=fixa|variável (faixas)" --elemento "etiquetas=<etapa: etiqueta>"`.
  As etiquetas por etapa são o que permite ao gestor separar instrução de pagamento, material recebido e pagamento confirmado.
- **"Mudei a primeira mensagem do México", "troquei a prévia":** `aprendizado.py registrar <id> --tipo mudanca --mercado MX --componente flow:<chave>=v<n+1> --mudou "..." --motivo "..."`.
- **Antes de mudar:**
  - `aprendizado.py checar <id> "<mudança>"`;
  - `explicar <id> --anuncio <id do anúncio>`: o anúncio prometia prévia e o flow começava pedindo pagamento?
  - as dúvidas contadas pelo GPS em `04-gps/objecoes.md`.

## Pesquisa de mercado (consulta)
Consulte o que foi estudado sobre X1 (ex.: "muita conversa no WhatsApp e pouco pagamento", "prévia X1", "follow-up"). Rode `python ferramentas/pesquisa.py buscar "<assunto>" --area marketing` e leia as notas que aparecerem. Use como hipótese com a condição em que foi observada (mercado, canal, ticket, evidência), nunca como regra: regra só muda por proposta aprovada (`conhecimento/propostas/`). Cite a nota quando ela pesar numa decisão.
