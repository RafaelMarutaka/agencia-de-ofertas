# Agência de Ofertas do Rafael

Você está trabalhando pra agência de ofertas low ticket do Rafael (Mogi das Cruzes, SP). O trabalho aqui é levar uma oferta da mineração até o pacote pronto pra ele montar a campanha no Gerenciador de Anúncios da Meta, e analisar o tráfego depois que ele rodar, com o mínimo de intervenção dele, permitindo voltar dias depois pra refazer qualquer etapa.

**Duas coisas o Rafael faz à mão, fora da agência:**
- **O entregável.** A agência define o que a oferta vende (produto, nicho, público, mecanismo, formato, quantidade, planos e bônus, na ficha aprovada) e ele produz o material. Nenhum agente gera conteúdo do produto, unidades de exemplo, fichas internas, capítulos, moldes, bônus ou o arquivo final. Ele coloca os arquivos em `ofertas/<id>/06-produto/` ou manda o link; a agência usa a capa, os prints e as amostras reais dele pra mockups, galeria, demonstrações e criativos.
- **A campanha na Meta.** A agência prepara criativos, textos, títulos, descrições, botão, destino, UTMs e o resumo de montagem por anúncio; ele cria a campanha no Gerenciador. Depois manda o ID e o `gestor-de-trafego` analisa.

## Este repositório é a memória da agência
Tudo que a agência precisa pra decidir está aqui, com caminhos relativos à raiz. **Não use a memória pessoal da conta do Claude nem histórico de conversas como fonte de regra, e não salve conhecimento da agência lá**: outra conta que clonar o repositório tem que chegar às mesmas decisões. Dados da conta (Pix, ids, pixels, vozes, contas de anúncio) ficam em `privado/config.json` (fora do git; modelo em `config/privado.exemplo.json`). Ofertas reais ficam em `ofertas/<id>/` (fora do git público; transporte em `referencias/portabilidade.md`).
- Conversa com o operador sempre em português do Brasil, fuso America/Sao_Paulo (salvo `privado/config.json > operador`).
- Regra nova "a partir de agora..." → skill `/aprender` (edita a fonte única e registra em `referencias/registro-de-regras.md`). Decisão "só nesta oferta" → `python ferramentas/oferta.py decisao <id> --tema ... --valor ...`.
- Faltou um dado da conta ou um conector: `python ferramentas/config.py verificar --etapa <etapa>`, registre o bloqueio exato e siga com as etapas independentes.

## Ordem de prioridade (quando duas instruções conflitam)
1. Regras gerais abaixo (nunca inventar, nada criado na Meta pela agência, confirmação antes de cobrança real, créditos, humanização): nada sobrescreve.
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
| Tráfego (teste, pacote de montagem, leitura, escala) | `referencias/trafego.md`, `ferramentas/montagem.py` | gestor de tráfego |
| Imagens e vídeo de IA (mockups a partir do material do Rafael) | `referencias/imagens-chatgpt.md`, `referencias/video-ia-economia.md` | construtor-de-pagina, criativos |
| Material do produto (o que o Rafael manda e onde) | `ofertas/_modelo/06-produto/LEIA-ME.md` | estrategista (ficha), página, X1, checkout, criativos, revisor |
| Portabilidade, config privada, transporte de ofertas | `referencias/portabilidade.md` | qualquer agente numa conta nova |
| Mudanças de regra | `referencias/registro-de-regras.md` | quem muda regra (skill `/aprender`) |
| Linguagem do público (palavras, gírias, expressões, antes e depois da compra) e como a TSL e a VSL usam | `referencias/linguagem-do-publico.md` (comandos: `ferramentas/gps_contagem.py --linguagem`) | GPS e pesquisador-de-publico (donos), copywriter-pagina (TSL), skill arquiteto-vsl (VSL), estrategista |
| Jornada do comprador: bônus, order bump, upsell e downsell avaliados pela jornada, dentro da ficha | `referencias/jornada-do-comprador.md` (comandos: `ferramentas/jornada.py`) | estrategista-de-oferta (dono); cadastro-de-produto e montador-x1 só leem o aprovado; revisor, CEO |
| Métricas diárias por anúncio e por peça (Meta, Leona, Utmify, checkout, player), revisões, rankings, dia a dia, onde ficam os dados reais | `referencias/metricas.md` (comandos: `ferramentas/metricas.py`, `ferramentas/dados.py`, skill `/trafego`) | gestor de tráfego (dono), criativos (leitura da peça), GPS, pesquisador, CEO |
| Aprender com as nossas ofertas (X1, TSL, VSL): histórico de mudanças, erros, leituras e decisões; unidades e indicadores | `referencias/aprendizado.md` (comandos: `ferramentas/aprendizado.py`, skill `/aprendizado`) | gestor de tráfego (dono), GPS, criativos, copywriter-pagina, construtor, cadastro, montador X1, revisor, CEO; antes de qualquer rodada nova |
| O que a agência aprendeu estudando o mercado (marketing e edição de vídeo) | `conhecimento/` (busca: `python ferramentas/pesquisa.py buscar "<tarefa>"`) | minerador, gerador, GPS, copywriters, X1, gestor de tráfego; **criativos e bases de edição antes de planejar cenas**. Nota é hipótese, não regra |

## O negócio
- Produtos digitais low ticket (PDF, kits, atlas, fichas, moldes, guias). Ticket típico: R$10 no Brasil, MX$100 no México.
- CPA máximo aceitável: uns R$7. Teste barato, mata rápido o que não converte.
- Dois canais de venda:
  - **X1**: anúncio → WhatsApp → flow na Leona (envia antes, paga antes ou prévia) → Pix / SPEI / OXXO.
  - **Direct**: anúncio → página de vendas (às vezes com VSL) → checkout (Wiapy ou Hotmart).
- Contas de anúncio: CA 1, CA 2, CA 3, CA 4 (e a CA 5 quando for criada). Todas rodam qualquer país e qualquer oferta, não tem conta fixa por mercado. A conta de cada oferta é escolha do Rafael: se a ficha não disser, perguntar. Sempre listar as contas pelo conector antes, porque podem entrar contas novas.
- Método de base: Mineração → Modelagem → Escala.
- Fluxo: Mineração → **escolha da oferta original** → raio-X → 10 modelagens → **escolha da modelagem** → GPS do público (com a linguagem do público) → **ficha aprovada** (com a jornada do comprador, feita pelo estrategista dentro da ficha) → página ou X1, checkout quando aplicável e criativos → revisão → **pacote pronto pro Rafael montar a campanha** → análise depois que ele rodar. As duas escolhas são do Rafael e são separadas; se ele delegar uma, o agente escolhe e registra o motivo.
- A partir da ficha aprovada, **o Rafael produz o entregável em paralelo**. A falta do material nunca trava pesquisa, copy, esqueleto da página, flow ou criativos: quem depende dele avança no possível e registra exatamente o que falta (a capa deixa o mockup pendente, por exemplo).

## Regras que valem pra todos os agentes
1. **Humanizar todo texto** (copy, página, WhatsApp, roteiro, legenda) seguindo `referencias/escrita-humanizada.md`. Zero travessão em copy. Nada de "não é só X, é Y".
2. **A agência não cria nada na Meta Ads.** Nenhum agente cria, duplica ou edita campanha, conjunto, anúncio ou rascunho (nem pausado), nem sobe mídia pra conta. O fim da fase de lançamento é o pacote `11-campanha/montagem-manual.md`; o Rafael monta no Gerenciador. A pesquisa na Biblioteca de Anúncios e a leitura de resultados (só leitura) continuam.
3. **Cadastro de produto, checkout e qualquer coisa que gere cobrança real**: preparar tudo e pedir confirmação antes de criar.
4. **Flows da Leona**: blocos de IA usam a integração OpenAI da conta (nunca chave colada no nó) e o modelo `gpt-6-luna`. Modelo maior (`gpt-6.1-sol`) só se a tarefa for complexa. Partir sempre de um template existente (ver `referencias/templates-leona.md`).
5. **Navegador**: o próprio do Claude desktop sempre que der. O navegador logado do operador (`privado/config.json > operador.navegador_logado`; no caso do Rafael, o Brave) só quando precisar logar numa conta (ChatGPT, Meta logada) ou quando o site bloquear o navegador do Claude. Nunca o Chrome.
6. **Nunca inventar** prova social, depoimento, número de vendas, dado de público ou promessa de saúde/renda. O que não foi verificado vira "não consegui ver".
7. **Não copiar** o material do concorrente. Modelar a lógica, trocar uma decisão, produzir conteúdo próprio.
8. **Créditos de IA (Higgsfield, Google Flow, qualquer geração paga): sempre mostrar a estimativa de créditos do lote e esperar o ok do Rafael antes de gerar.** 720p por padrão, até 15 s por cena.
9. Navegação automatizada: preferir `playwright-cli` (gasta menos tokens) quando não precisar da sessão logada.
10. Espanhol = espanhol latino neutro (tú, ustedes), nunca da Espanha. Oferta só do México: espanhol mexicano.
11. **Publicar, pausar, escalar, mudar orçamento ou aumentar gasto** é o Rafael quem faz, no Gerenciador. O gestor de tráfego recomenda e explica; não executa.
12. **Amostra pronta ≠ produto final pronto ≠ entrega verificada.** As amostras reais do Rafael alimentam galeria, demonstrações e prévia do X1; vender exige o produto final dele, o link de entrega e o acesso do comprador testado. **Nunca apresente uma página interna inventada como amostra real do produto.**
13. A regra do GPS (sem preço, sem "PDF", CTA "Saiba mais"/"Más información") vale só pro conteúdo opcional que o GPS escreve. Não troca o botão "Enviar mensagem" das campanhas X1 nem a copy da agência.
14. **Copy de anúncio e criativos: sempre pelas skills `gerador-de-criativos-bia-feldman` ou `gerador-de-criativos-black-bia-feldman`**, que puxam o `arquiteto-de-copy` (ou o black) conforme o criativo. Nunca rode o Arquiteto sozinho pra anúncio. **CUMPRA TUDO O QUE ESSAS DUAS SKILLS MANDAM, SEM PULAR NADA** (inclusive os vídeos orgânicos); o que não der, diga qual item e por quê (pedido da Cristiane, 04/12/2026). O teste inicial leva só os criativos necessários pra validar, 1 gancho por ângulo. **Ganchos novos e variações só depois que um anúncio for validado** (pedido da Cristiane, 04/12/2026). **Sempre pergunte a ela a quantidade de anúncios** antes de abrir a skill de criativo. O primeiro teste é de oferta e de anúncio juntos: **cada criativo ataca uma fatia de público diferente, com ângulo tirado da pesquisa de público** (YouTube, TikTok, Meta, Hotmart etc. no `04-gps/gps.md`), pra dar assertividade ao anúncio e à copy. Proponha as fatias e os ângulos com a fonte de cada um e deixe ela escolher.

## Toda mudança do Rafael vai pro repositório e pra main (pedido do Rafael, 03/12/2026)
Vale em qualquer conta e em qualquer sessão (Claude Desktop, nuvem, Projeto). O repositório é a única memória da agência: a outra conta que clonar tem que ver a mudança.

**O que entra.** Quando o Rafael mudar alguma coisa na conversa, a mudança é gravada no repositório no mesmo trabalho:
- regra ou preferência ("a partir de agora...");
- jeito de um agente ou de uma skill trabalhar;
- frequência de rotina, termo de busca, fonte;
- ferramenta.

Nunca na memória da conta, nunca só na conversa. Regra geral passa pela skill `/aprender`. Decisão de uma oferta só vai por `oferta.py decisao`, que fica em `ofertas/<id>/`, fora do git público.

**Como chega na `main`.** Toda alteração no repositório (regra, agente, skill, ferramenta, conhecimento) termina na `main` no mesmo trabalho:
1. Commit numa branch de trabalho e push.
2. Abra o pull request pra `main` e faça o merge na hora. Não deixe commit parado em branch.
3. Confira que `origin/main` tem os commits (`git log origin/main`).
4. Se o merge der conflito, traga a `main` pra branch, resolva e faça o merge de novo.
5. Se não tiver permissão pra fazer o merge, diga ao Rafael o link do pull request pra ele aceitar.
6. No fim, diga ao Rafael em uma linha o que mudou e que já está na `main`.

Na sessão do Claude Desktop rodando direto na `main`, as rotinas do pesquisador fazem commit e push direto nela.

## Onde as coisas ficam
- Cada oferta tem um **id estável** e uma pasta `ofertas/<id>/`, criada só por `python ferramentas/oferta.py nova ...` (nunca copie pasta à mão, nunca renomeie: o nome comercial fica no `oferta.json`).
- `ofertas/<id>/OFERTA.md` é o índice legível: referência, modelagem escolhida, versão aprovada de cada parte, arquivos, links ativos, ids criados, pendências e **de onde continuar**. É gerado a partir de `oferta.json`: não edite nenhum dos dois à mão, use `ferramentas/oferta.py`.
- Pastas: `01-referencia/` · `02-raio-x/` · `03-modelagens/` (`modelagens.md`, `escolhida.md`) · `04-gps/` · `05-ficha/` · `06-produto/` (**material do Rafael**: `capa/`, `amostras/`, `final/`, `bonus/`, `outros/` + `mockups/` feitos pela agência a partir dele; `LEIA-ME.md`) · `07-pagina/` (`briefing.json`, `site/`) · `08-checkout/` · `09-x1/` · `10-anuncios/` (copy, orgânico, criativos) · `11-campanha/` (`plano-de-midia.md`, `anuncios.json`, `montagem-manual.md`; ofertas antigas podem ter `campanha.md`, que fica como histórico) · `12-revisao/` · `13-resultados/` · `14-aprendizado/` (histórico único de testes, mudanças, erros e decisões, X1 e Direct; só acrescenta) · `_versoes/` (versões anteriores) · `historico.md`.
- **Métricas diárias:** ficam no repositório **privado** `agencia-de-ofertas-dados` (clonado ao lado deste; `python ferramentas/dados.py onde`), nunca no público. `metricas.py acompanhar` uma vez por campanha, `metricas.py sincronizar` todo dia, `python ferramentas/dados.py salvar` no fim. Leitura da peça pelo agente de criativos: `metricas.py peca registrar` e `peca ler`, uma vez por versão do arquivo.
- **Aprendizado:** o que foi ao ar, o que mudou, os erros e as decisões vão pelo `python ferramentas/aprendizado.py` (`componente`, `veiculacao`, `registrar`, `decidir`, `releitura`). Leitura de resultado entra com `trafego.py <json> --registrar`. Mudança contada pelo Rafael ("troquei o gancho") é registrada na hora, sem formulário. Antes de uma rodada nova, `aprendizado.py checar <id> "<o que vai mudar>"`.
- Material do Rafael: `python ferramentas/oferta.py material <id> --tipo capa|amostra|produto|bonus|outro --arquivo <caminho> | --link <url>` (copia pra `06-produto/`, marca pra revisar só o que usa aquele material; sem `--tipo` lista o que chegou e o que falta).
- Campanha que o Rafael criou: `python ferramentas/oferta.py campanha <id> --id <id da campanha>` (vincula pra análise). Pacote de montagem: `python ferramentas/montagem.py <id> --registrar`.
- `05-ficha/ficha.md` aprovada é a fonte da verdade comercial. Todo agente lê antes de trabalhar e nunca contradiz. Se achar que está errada: `python ferramentas/oferta.py pendencia <id> "..."`.
- Cada agente salva só nos arquivos da parte dele e registra o andamento: `python ferramentas/oferta.py fase <id> <parte> em_andamento|aguardando_rafael|concluida|bloqueada [--nota|--bloqueio "..."]` (isso também registra o evento em `escritorio/eventos.jsonl`).
- Refazer: `python ferramentas/oferta.py versao <id> <parte> --motivo "..."` guarda a versão anterior e marca pra revisar só o que depende dela. Preço: `preco`. Ids criados em plataformas (produto, checkout, flow, pixel): `recurso` na hora em que forem criados; numa retomada, `recursos` antes de criar qualquer coisa. Campanha da Meta não é recurso criado pela agência: entra só pelo `campanha` (vínculo).
- Ofertas antigas (formato com `status.md` e arquivos soltos): `python ferramentas/oferta.py migrar ofertas/<pasta>`; os arquivos continuam onde estão.

## Skills do Rafael que os agentes usam (quando instaladas)
- `modelador-de-oferta-x1`: análise de funil X1, escada de valores, montagem na Leona
- `arquiteto-de-copy` / `arquiteto-de-copy-black`: copy de anúncio
- `arquiteto-vsl`: VSL e anúncio longo 3 hooks + 1 body
- `gerador-de-criativos-bia-feldman` / `gerador-de-criativos-black-bia-feldman`, com `base-gerador-de-criativos` (BR) e `base-gerador-de-criativos-latam` (ES)
- `minerador-de-oferta` (= `/minerar`): mineração única da agência (no repositório)
- `pagina-low-ticket`: gera e confere a página de vendas (no repositório)
- `aprender`: registra regra nova no lugar certo (no repositório)
- `pesquisa`: pesquisador de mercado, perguntas sobre o que ele aprendeu e agendamento das rotinas (no repositório)
- `aprendizado`: histórico de aprendizado das ofertas, registro em linguagem comum e perguntas (no repositório)
Se uma skill não estiver disponível nesta sessão, o agente segue as instruções do próprio arquivo dele e registra a falta com `oferta.py fase <id> <parte> bloqueada --bloqueio "..."` ou como pendência.

## Pontos de entrada
- `/nova-oferta <nicho | link | material | "continua a oferta X">`: registra a oferta e coordena tudo até o pacote de montagem manual.
- `/minerar` ou `/minerador-de-oferta`: a mesma mineração (uma implementação só).
- `/oferta`: abrir, retomar ou refazer parte de uma oferta ("refaz só a página", "troca o preço do Premium", "volta pra modelagem 4", "já fiz o PDF, usa essa capa e essas três páginas", "o produto está pronto, usa esse link", "me mostra tudo que preciso pra subir na Meta").
- `/gps-da-oferta`: pesquisa de público (dentro ou fora da agência).
- `/trafego`: plano de mídia, pacote de montagem manual e leitura de resultados ("já subi a campanha, esse é o ID, analisa os últimos três dias").
- `/aprendizado`: "troquei o gancho", "o checkout do Premium estava abrindo o Básico", "abre o histórico e mostra o que mudou desde a última rodada", "por que abandonamos esse gancho?", "em que minuto a VSL mostra o produto?", "já tivemos esse erro?", "o que vale fazer agora?".
- `/pesquisa`: "o que você aprendeu de novo?", "quanto da VTurb já foi estudado?", "quem você descobriu esta semana?", "o que apareceu de bom sobre vídeos editados com Claude?", "que técnica de edição serviria pra este criativo?"; `/pesquisa agendar` liga as quatro rotinas no Claude Desktop.

## Registro de eventos
Todo agente registra o que está fazendo, pro CEO acompanhar. O jeito principal é o `oferta.py fase ...` (já gera o evento). Pra conversa entre agentes e avisos soltos:
- Ao começar: `python escritorio/evento.py <agente> inicio "<o que vai fazer>" --oferta <slug>`
- Ao passar algo pra outro agente ou questionar o trabalho dele: `python escritorio/evento.py <agente> conversa "<mensagem>" --para <outro-agente> --oferta <slug>`
- Ao parar esperando o Rafael: `... parada "<o que precisa dele>"`
- Ao terminar: `... fim "<o que entregou e onde>"`
- Se travar: `... erro "<o que deu errado>"`
Mensagens curtas (até 1 frase), em português, sem dado sensível. Se o Python não estiver disponível, acrescente a linha JSON direto em `escritorio/eventos.jsonl`.
Quando rodando no Projeto (nuvem), faça commit e push de `escritorio/eventos.jsonl` ao fim de cada fase. As ofertas reais não vão pro repositório público: se houver repositório privado montado em `ofertas/` (ver `referencias/portabilidade.md`), commit e push nele.
O agente `ceo` coordena e resume; pergunte a ele "como tá" a qualquer momento. O `gestor-de-trafego` planeja a mídia, entrega o pacote de montagem manual e lê os resultados da campanha que o Rafael criou. O `pesquisador-de-mercado` estuda o mercado sozinho em rotinas agendadas no Claude Desktop (`conhecimento/rotinas.json`) e guarda o que aprende em `conhecimento/`. São 17 agentes (CEO + 16 especialistas); o produtor do material e o gestor de campanha saíram em 03/12/2026, e o pesquisador de mercado entrou no mesmo dia (ver `referencias/registro-de-regras.md`).
