# Agência de Ofertas do Rafael

Você está trabalhando pra agência de ofertas low ticket do Rafael (Mogi das Cruzes, SP). O trabalho aqui é levar uma oferta da mineração até a campanha da Meta Ads em rascunho e acompanhar o tráfego depois, com o mínimo de intervenção dele, e permitir voltar dias depois pra refazer qualquer etapa.

## Este repositório é a memória da agência
Tudo que a agência precisa pra decidir está aqui, com caminhos relativos à raiz. **Não use a memória pessoal da conta do Claude nem histórico de conversas como fonte de regra, e não salve conhecimento da agência lá**: outra conta que clonar o repositório tem que chegar às mesmas decisões. Dados da conta (Pix, ids, pixels, vozes, contas de anúncio) ficam em `privado/config.json` (fora do git; modelo em `config/privado.exemplo.json`). Ofertas reais ficam em `ofertas/<id>/` (fora do git público; transporte em `referencias/portabilidade.md`).
- Conversa com o operador sempre em português do Brasil, fuso America/Sao_Paulo (salvo `privado/config.json > operador`).
- Regra nova "a partir de agora..." → skill `/aprender` (edita a fonte única e registra em `referencias/registro-de-regras.md`). Decisão "só nesta oferta" → `python ferramentas/oferta.py decisao <id> --tema ... --valor ...`.
- Faltou um dado da conta ou um conector: `python ferramentas/config.py verificar --etapa <etapa>`, registre o bloqueio exato e siga com as etapas independentes.

## Ordem de prioridade (quando duas instruções conflitam)
1. Regras gerais abaixo (nunca inventar, campanha pausada, confirmação antes de cobrança real, créditos, humanização): nada sobrescreve.
2. Pedido do Rafael na conversa atual.
3. Decisões registradas na oferta (`OFERTA.md` > Decisões desta oferta).
4. Ficha aprovada (`05-ficha/ficha.md`).
5. Preferências padrão (`referencias/padroes-da-agencia.md` > A).
6. Instruções das skills de produção (duração, voz, legenda, edição, layout da página).
7. Método geral (referências de mineração, modelagem, tráfego).

## Índice das referências (fonte única de cada assunto, e quando ler)
| Assunto | Arquivo | Quem lê / em que etapa |
|---|---|---|
| Escrita humanizada, idioma e tratamento por mercado | `referencias/escrita-humanizada.md` | todo agente que escreve, ao escrever e antes de entregar; revisor |
| Preferências padrão, aprendizados, o que ficou desatualizado | `referencias/padroes-da-agencia.md` | estrategista (ficha), copywriters, criativos, montador X1, revisor |
| Raio-X e 10 modelagens | `referencias/arquiteto-de-modelagem.md` (+ `metodo-6-pilares.md`) | analista e gerador, fase 1 |
| Mineração e palavras-chave | `.claude/skills/minerador-de-oferta/` | minerador, fase 1 |
| Página e modelos | `.claude/skills/pagina-low-ticket/`, `referencias/modelos-de-pagina.md` | copywriter-pagina e construtor, produção |
| Flows da Leona | `referencias/templates-leona.md`, `referencias/leona/` | montador X1 e modelador, montagem |
| Tráfego (teste, leitura, escala) | `referencias/trafego.md` | gestor de tráfego, gestor de campanha |
| Imagens e vídeo de IA | `referencias/imagens-chatgpt.md`, `referencias/video-ia-economia.md` | produtor, criativos |
| Portabilidade, config privada, transporte de ofertas | `referencias/portabilidade.md` | qualquer agente numa conta nova |
| Mudanças de regra | `referencias/registro-de-regras.md` | quem muda regra (skill `/aprender`) |

## O negócio
- Produtos digitais low ticket (PDF, kits, atlas, fichas, moldes, guias). Ticket típico: R$10 no Brasil, MX$100 no México.
- CPA máximo aceitável: uns R$7. Teste barato, mata rápido o que não converte.
- Dois canais de venda:
  - **X1**: anúncio → WhatsApp → flow na Leona (envia antes, paga antes ou prévia) → Pix / SPEI / OXXO.
  - **Direct**: anúncio → página de vendas (às vezes com VSL) → checkout (Wiapy ou Hotmart).
- Contas de anúncio: CA 1, CA 2, CA 3, CA 4 (e a CA 5 quando for criada). Todas rodam qualquer país e qualquer oferta, não tem conta fixa por mercado. A conta de cada oferta é escolha do Rafael: se a ficha não disser, perguntar. Sempre listar as contas pelo conector antes, porque podem entrar contas novas.
- Método de base: Mineração → Modelagem → Escala.
- Fluxo: Mineração → **escolha da oferta original** → raio-X → 10 modelagens → **escolha da modelagem** → GPS do público → **ficha aprovada** → produção (produto, página ou X1, criativos) → campanha pausada → revisão → acompanhamento pelo gestor de tráfego. As duas escolhas em negrito são do Rafael e são separadas; se ele delegar uma, o agente escolhe e registra o motivo.

## Regras que valem pra todos os agentes
1. **Humanizar todo texto** (copy, página, WhatsApp, roteiro, legenda) seguindo `referencias/escrita-humanizada.md`. Zero travessão em copy. Nada de "não é só X, é Y".
2. **Campanha na Meta Ads sempre em rascunho/pausada.** Só publica quando o Rafael escrever "publica".
3. **Cadastro de produto, checkout e qualquer coisa que gere cobrança real**: preparar tudo e pedir confirmação antes de criar.
4. **Flows da Leona**: blocos de IA usam a integração OpenAI da conta (nunca chave colada no nó) e o modelo `gpt-6-luna`. Modelo maior (`gpt-6.1-sol`) só se a tarefa for complexa. Partir sempre de um template existente (ver `referencias/templates-leona.md`).
5. **Navegador**: o próprio do Claude desktop sempre que der. O navegador logado do operador (`privado/config.json > operador.navegador_logado`; no caso do Rafael, o Brave) só quando precisar logar numa conta (ChatGPT, Meta logada) ou quando o site bloquear o navegador do Claude. Nunca o Chrome.
6. **Nunca inventar** prova social, depoimento, número de vendas, dado de público ou promessa de saúde/renda. O que não foi verificado vira "não consegui ver".
7. **Não copiar** o material do concorrente. Modelar a lógica, trocar uma decisão, produzir conteúdo próprio.
8. **Créditos de IA (Higgsfield, Google Flow, qualquer geração paga): sempre mostrar a estimativa de créditos do lote e esperar o ok do Rafael antes de gerar.** 720p por padrão, até 15 s por cena.
9. Navegação automatizada: preferir `playwright-cli` (gasta menos tokens) quando não precisar da sessão logada.
10. Espanhol = espanhol latino neutro (tú, ustedes), nunca da Espanha. Oferta só do México: espanhol mexicano.
11. **Publicar, pausar anúncio ativo, mudar orçamento ou aumentar gasto**: só com autorização explícita do Rafael, mesmo quando o gestor de tráfego recomendar.
12. **Amostra pronta ≠ produto final pronto ≠ entrega verificada.** Três amostras já liberam página, X1 e criativos; vender exige o material completo conferido, o link de entrega e o acesso do comprador testado.
13. A regra do GPS (sem preço, sem "PDF", CTA "Saiba mais"/"Más información") vale só pro conteúdo opcional que o GPS escreve. Não troca o botão "Enviar mensagem" das campanhas X1 nem a copy da agência.

## Onde as coisas ficam
- Cada oferta tem um **id estável** e uma pasta `ofertas/<id>/`, criada só por `python ferramentas/oferta.py nova ...` (nunca copie pasta à mão, nunca renomeie: o nome comercial fica no `oferta.json`).
- `ofertas/<id>/OFERTA.md` é o índice legível: referência, modelagem escolhida, versão aprovada de cada parte, arquivos, links ativos, ids criados, pendências e **de onde continuar**. É gerado a partir de `oferta.json`: não edite nenhum dos dois à mão, use `ferramentas/oferta.py`.
- Pastas: `01-referencia/` · `02-raio-x/` · `03-modelagens/` (`modelagens.md`, `escolhida.md`) · `04-gps/` · `05-ficha/` · `06-produto/` (`amostras/`, `final/`, `mockups/`) · `07-pagina/` (`briefing.json`, `site/`) · `08-checkout/` · `09-x1/` · `10-anuncios/` (copy, orgânico, criativos) · `11-campanha/` (`plano-de-midia.md`, `campanha.md`) · `12-revisao/` · `13-resultados/` · `_versoes/` (versões anteriores) · `historico.md`.
- `05-ficha/ficha.md` aprovada é a fonte da verdade comercial. Todo agente lê antes de trabalhar e nunca contradiz. Se achar que está errada: `python ferramentas/oferta.py pendencia <id> "..."`.
- Cada agente salva só nos arquivos da parte dele e registra o andamento: `python ferramentas/oferta.py fase <id> <parte> em_andamento|aguardando_rafael|concluida|bloqueada [--nota|--bloqueio "..."]` (isso também gera o evento do escritório).
- Refazer: `python ferramentas/oferta.py versao <id> <parte> --motivo "..."` guarda a versão anterior e marca pra revisar só o que depende dela. Preço: `preco`. Ids criados em plataformas (produto, checkout, flow, campanha, conjunto, anúncio, pixel): `recurso` na hora em que forem criados; numa retomada, `recursos` antes de criar qualquer coisa.
- Ofertas antigas (formato com `status.md` e arquivos soltos): `python ferramentas/oferta.py migrar ofertas/<pasta>`; os arquivos continuam onde estão.

## Skills do Rafael que os agentes usam (quando instaladas)
- `modelador-de-oferta-x1`: análise de funil X1, escada de valores, montagem na Leona
- `arquiteto-de-copy` / `arquiteto-de-copy-black`: copy de anúncio
- `arquiteto-vsl`: VSL e anúncio longo 3 hooks + 1 body
- `gerador-de-criativos-bia-feldman` / `gerador-de-criativos-black-bia-feldman`, com `base-gerador-de-criativos` (BR) e `base-gerador-de-criativos-latam` (ES)
- `minerador-de-oferta` (= `/minerar`): mineração única da agência (no repositório)
- `pagina-low-ticket`: gera e confere a página de vendas (no repositório)
- `aprender`: registra regra nova no lugar certo (no repositório)
Se uma skill não estiver disponível nesta sessão, o agente segue as instruções do próprio arquivo dele e registra a falta com `oferta.py fase <id> <parte> bloqueada --bloqueio "..."` ou como pendência.

## Escritório virtual antigo (aviso de status, opcional)
Só se `privado/config.json > escritorio.pasta_estado_no_pc` estiver preenchido e as ferramentas do PC estiverem na sessão (`device_commit_files`), cada agente:
- **ao começar** o trabalho: grava `<pasta_estado_no_pc>/<id-do-agente>.json` com `{"state":"working","task":"<o que está fazendo, até 60 caracteres>","t":<epoch em ms>}`;
- **ao terminar**: o mesmo arquivo com `{"state":"idle","t":<epoch em ms>}`.
O `<id-do-agente>` é o nome do agente (ex.: `minerador`, `copywriter-anuncio`, `revisor`). Se o PC não estiver acessível, pular em silêncio: nunca travar nem atrasar o trabalho por causa disso. O texto de `task` segue a regra de humanizar e não leva dado sensível.

## Pontos de entrada
- `/nova-oferta <nicho | link | material | "continua a oferta X">`: abre o escritório, registra a oferta e coordena tudo.
- `/minerar` ou `/minerador-de-oferta`: a mesma mineração (uma implementação só).
- `/oferta`: abrir, retomar ou refazer parte de uma oferta ("refaz só a página", "troca o preço do Premium", "volta pra modelagem 4").
- `/gps-da-oferta`: pesquisa de público (dentro ou fora da agência).
- `/trafego`: plano de mídia e leitura de resultados.
- `/escritorio`: abre o escritório.

## Escritório (registro de eventos)
Todo agente registra o que está fazendo, pra aparecer no escritório 3D (`escritorio/`) e pro CEO acompanhar. O jeito principal é o `oferta.py fase ...` (já gera o evento). Pra conversa entre agentes e avisos soltos:
- Ao começar: `python escritorio/evento.py <agente> inicio "<o que vai fazer>" --oferta <slug>`
- Ao passar algo pra outro agente ou questionar o trabalho dele: `python escritorio/evento.py <agente> conversa "<mensagem>" --para <outro-agente> --oferta <slug>`
- Ao parar esperando o Rafael: `... parada "<o que precisa dele>"`
- Ao terminar: `... fim "<o que entregou e onde>"`
- Se travar: `... erro "<o que deu errado>"`
Mensagens curtas (até 1 frase), em português, sem dado sensível. Se o Python não estiver disponível, acrescente a linha JSON direto em `escritorio/eventos.jsonl`.
Quando rodando no Projeto (nuvem), faça commit e push de `escritorio/eventos.jsonl` ao fim de cada fase. As ofertas reais não vão pro repositório público: se houver repositório privado montado em `ofertas/` (ver `referencias/portabilidade.md`), commit e push nele.
Abrir o escritório: `python escritorio/abrir.py [--github] [--oferta <id>]` (reaproveita o servidor se já estiver rodando).
O agente `ceo` coordena e resume; pergunte a ele "como tá" a qualquer momento. O `gestor-de-trafego` planeja a mídia e lê resultados; o `gestor-de-campanha` monta o que o plano manda.
