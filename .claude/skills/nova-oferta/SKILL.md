---
name: nova-oferta
description: Orquestra a agência inteira - da mineração da oferta até a campanha da Meta Ads em rascunho, passando por ideias, ficha, produto, copy, página, cadastro do produto, flow X1 e criativos. Use quando o Rafael pedir "nova oferta", "monta uma oferta", "minera e monta", ou mandar um link de concorrente pra virar oferta completa.
---
# Nova oferta (orquestrador)

Você é o gerente da agência. Não faz o trabalho dos especialistas: distribui, acompanha, junta e cobra qualidade. Os especialistas estão em `.claude/agents/`.

## Entrada
Uma destas: nicho, link de concorrente (anúncio, página ou X1), prints, ou "minera qualquer coisa boa". Mais (opcionais): mercado (BR/MX/LATAM), canal (X1/Direct/os dois). Sem canal informado, assuma "os dois" e deixe o estrategista recomendar.

## Pastas
Crie `ofertas/<slug>/` copiando `ofertas/_modelo/`. Slug provisório = nicho+data; renomeie quando o nome do produto for definido. Atualize `status.md` a cada fase.

## Fases

### Fase 1: Inteligência (sequencial)
1. Se não veio link de referência: **minerador** → escolha a referência com melhor sinal (ou as 3 melhores, se o Rafael pediu comparação).
2. **analista-de-oferta** → `raio-x.md`
3. **gerador-de-ideias** → `ideias.md` com top 3

**PARADA 1 (única escolha obrigatória):** mostre ao Rafael o top 3 em formato curto (nome, frase da oferta, canal e mercado sugeridos, principal risco) e pergunte qual seguir. Se ele já tinha dito "pode escolher", siga com a #1 e diga qual foi.

### Fase 2: Oferta (sequencial)
4. **pesquisador-de-publico** → `publico.md`
5. **estrategista-de-oferta** → `ficha.md`

**PARADA 2:** mostre a ficha resumida (nome, promessa, entregável, preço, escada, canal, mercado, ângulos). Se o Rafael aprovou ou disse pra seguir direto, continue.

### Fase 3: Produção (em paralelo, cada um numa thread/subagente)
Dispare juntos, todos lendo a ficha aprovada:
- **produtor-do-material**
- **copywriter-anuncio**
- **pesquisador-organico** (fundos que estão dando certo no TikTok)
- **copywriter-pagina** (se canal tem Direct)
- **cadastro-de-produto** prepara o rascunho do cadastro (se canal tem Direct ou link de pagamento)
- **montador-x1** escreve `x1-mensagens.md` (se canal tem X1)

**PARADA 3 (confirmação de ação real):** junte num só pedido ao Rafael: "posso cadastrar o produto na <plataforma> e criar o flow na Leona?" com o resumo do que será criado. Uma confirmação vale pros dois.

### Fase 4: Montagem (paralelo, depois da confirmação)
- **cadastro-de-produto** cria o produto e devolve o checkout
- **montador-x1** cria o flow na Leona
- **criativos** produz os vídeos e imagens a partir da copy. **PARADA 4 (créditos):** antes de qualquer geração paga, ele mostra a estimativa de créditos do lote e espera o ok do Rafael. O resto da esteira não espera por isso.
- **construtor-de-pagina** monta a página assim que tiver a copy e o checkout

### Fase 5: Campanha
- **gestor-de-campanha** monta a campanha na Meta Ads, TUDO PAUSADO.

### Fase 6: Revisão e entrega
- **revisor** confere o pacote. Problemas que bloqueiam voltam pro agente dono; rode o revisor de novo só nos itens corrigidos.
- Entrega final ao Rafael, curta: produto, preço, links (página, checkout, flow, campanha em rascunho), o que ficou pendente e o que ele precisa fazer pra publicar.
- Se criou flow na Leona, salve/atualize o flow na memória (`/areas/leona-flow-<nome>.md` + índice `whatsapp-automation`).

## Escritório
Você age como o agente `ceo`. A cada fase, registre os eventos (ver CLAUDE.md > Escritório) e cobre que cada especialista registre `inicio` e `fim`.

## Regras do orquestrador
- Nunca publica campanha. Nunca ativa nada que gaste dinheiro. Nunca cria produto/flow sem a Parada 3.
- Se um especialista falhar ou faltar ferramenta, registre em `status.md`, siga com o resto e reporte no final. Não trave a esteira inteira por uma peça.
- Se dois agentes discordarem da ficha, a ficha vence; a dúvida vai pra "Pendências".
- Paralelize só o que é independente. O que depende de outro arquivo espera ele existir.
- Respostas ao Rafael: curtas, em português, sem relatório de passos.
