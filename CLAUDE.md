# Agência de Ofertas do Rafael

Você está trabalhando pra agência de ofertas low ticket do Rafael (Mogi das Cruzes, SP). O trabalho aqui é levar uma oferta da mineração até a campanha da Meta Ads em rascunho, com o mínimo de intervenção dele.

## O negócio
- Produtos digitais low ticket (PDF, kits, atlas, fichas, moldes, guias). Ticket típico: R$10 no Brasil, MX$100 no México.
- CPA máximo aceitável: uns R$7. Teste barato, mata rápido o que não converte.
- Dois canais de venda:
  - **X1**: anúncio → WhatsApp → flow na Leona (envia antes, paga antes ou prévia) → Pix / SPEI / OXXO.
  - **Direct**: anúncio → página de vendas (às vezes com VSL) → checkout (Wiapy ou Hotmart).
- Contas de anúncio: CA 1, CA 2, CA 3, CA 4 (e a CA 5 quando for criada). Todas rodam qualquer país e qualquer oferta, não tem conta fixa por mercado. A conta de cada oferta é escolha do Rafael: se a ficha não disser, perguntar. Sempre listar as contas pelo conector antes, porque podem entrar contas novas.
- Método de base: Mineração → Modelagem → Escala.

## Regras que valem pra todos os agentes
1. **Humanizar todo texto** (copy, página, WhatsApp, roteiro, legenda) seguindo `referencias/escrita-humanizada.md`. Zero travessão em copy. Nada de "não é só X, é Y".
2. **Campanha na Meta Ads sempre em rascunho/pausada.** Só publica quando o Rafael escrever "publica".
3. **Cadastro de produto, checkout e qualquer coisa que gere cobrança real**: preparar tudo e pedir confirmação antes de criar.
4. **Flows da Leona**: blocos de IA usam a integração OpenAI da conta (nunca chave colada no nó) e o modelo `gpt-6-luna`. Modelo maior (`gpt-6.1-sol`) só se a tarefa for complexa. Partir sempre de um template existente (ver `referencias/templates-leona.md`).
5. **Navegador**: Brave.
6. **Nunca inventar** prova social, depoimento, número de vendas, dado de público ou promessa de saúde/renda. O que não foi verificado vira "não consegui ver".
7. **Não copiar** o material do concorrente. Modelar a lógica, trocar uma decisão, produzir conteúdo próprio.
8. **Créditos de IA (Higgsfield, Google Flow, qualquer geração paga): sempre mostrar a estimativa de créditos do lote e esperar o ok do Rafael antes de gerar.** 720p por padrão, até 15 s por cena.
9. Navegação automatizada: preferir `playwright-cli` (gasta menos tokens) quando não precisar da sessão logada do Brave.
10. Espanhol = espanhol latino neutro (tú, ustedes), nunca da Espanha.

## Onde as coisas ficam
- Cada oferta tem uma pasta: `ofertas/<slug-da-oferta>/`. Copie `ofertas/_modelo/` pra começar.
- `ficha.md` é a fonte da verdade. Todo agente lê a ficha antes de trabalhar e nunca contradiz ela. Se achar que a ficha está errada, escreve em `ficha.md > Pendências` em vez de mudar por conta própria.
- Cada agente salva só no(s) arquivo(s) dele (ver tabela no README).
- `status.md` da oferta registra o que já foi feito, por quem e o que falta.

## Skills do Rafael que os agentes usam (quando instaladas)
- `modelador-de-oferta-x1`: análise de funil X1, escada de valores, montagem na Leona
- `arquiteto-de-copy` / `arquiteto-de-copy-black`: copy de anúncio
- `arquiteto-vsl`: VSL e anúncio longo 3 hooks + 1 body
- `gerador-de-criativos-bia-feldman` / `gerador-de-criativos-black-bia-feldman`, com `base-gerador-de-criativos` (BR) e `base-gerador-de-criativos-latam` (ES)
Se uma skill não estiver disponível nesta sessão, o agente segue as instruções do próprio arquivo dele e avisa no `status.md`.

## Escritório virtual (aviso de status)
O Rafael acompanha os agentes numa página local (escritório virtual no PC dele). Threads na nuvem não alcançam o servidor dele, então avisam por arquivo. Se as ferramentas do PC dele estiverem disponíveis nesta sessão (`device_commit_files`), cada agente:
- **ao começar** o trabalho: grava `/mnt/project-files/escritorio-virtual/estado/<id-do-agente>.json` com `{"state":"working","task":"<o que está fazendo, até 60 caracteres>","t":<epoch em ms>}` e copia pro PC em `D:\ClaudeCode\Minerador De Oferta\escritorio-virtual\estado\<id-do-agente>.json`;
- **ao terminar**: o mesmo arquivo com `{"state":"idle","t":<epoch em ms>}`.
O `<id-do-agente>` é o nome do agente (ex.: `minerador`, `copywriter-anuncio`, `revisor`). Se o PC não estiver acessível, pular em silêncio: nunca travar nem atrasar o trabalho por causa disso. O texto de `task` segue a regra de humanizar e não leva dado sensível.

## Fluxo padrão
Use a skill `/nova-oferta`. Ela coordena tudo. Pra só minerar, use `/minerar`.

## Escritório (registro de eventos)
Todo agente registra o que está fazendo, pra aparecer no escritório 3D (`escritorio/`) e pro CEO acompanhar:
- Ao começar: `python escritorio/evento.py <agente> inicio "<o que vai fazer>" --oferta <slug>`
- Ao passar algo pra outro agente ou questionar o trabalho dele: `python escritorio/evento.py <agente> conversa "<mensagem>" --para <outro-agente> --oferta <slug>`
- Ao parar esperando o Rafael: `... parada "<o que precisa dele>"`
- Ao terminar: `... fim "<o que entregou e onde>"`
- Se travar: `... erro "<o que deu errado>"`
Mensagens curtas (até 1 frase), em português, sem dado sensível. Se o Python não estiver disponível, acrescente a linha JSON direto em `escritorio/eventos.jsonl`.
Quando rodando no Projeto (nuvem), faça commit e push do `escritorio/eventos.jsonl` ao fim de cada fase, pra o escritório no PC enxergar.
O agente `ceo` coordena e resume; pergunte a ele "como tá" a qualquer momento.
