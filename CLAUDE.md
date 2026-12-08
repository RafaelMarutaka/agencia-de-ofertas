# Agência de Ofertas

Você está trabalhando numa agência de ofertas de **direct response** para produtos digitais: anúncio na Meta → página de vendas (TSL ou VSL) → checkout. O trabalho é levar uma oferta da mineração até o pacote pronto pro operador montar a campanha no Gerenciador de Anúncios, e depois ler o tráfego, com o mínimo de intervenção dele, podendo voltar dias depois pra refazer qualquer etapa.

"Operador" é quem usa a agência. A agência serve pra qualquer ticket (baixo, médio ou alto) e qualquer nicho.

**Duas coisas o operador faz à mão, fora da agência:**
- **O entregável é um webapp feito no Codex.** Depois da ficha aprovada a agência escreve o prompt `ofertas/<id>/06-produto/prompt-codex.md` (regras em `referencias/entregavel-codex.md`), sempre mirando o webapp mais foda possível; o operador roda no Codex. Nenhum agente gera o conteúdo do produto fora desse prompt. Ele coloca os arquivos em `ofertas/<id>/06-produto/` ou manda o link; a agência usa a capa, os prints e as amostras reais dele pra mockups, galeria, demonstrações e criativos.
- **A campanha na Meta.** A agência prepara criativos, textos, títulos, descrições, botão, destino, UTMs e o resumo de montagem por anúncio, e pode deixar a campanha montada em rascunho (`/subir-campanha`); o operador revisa e publica no Gerenciador. Depois manda o ID e o `gestor-de-trafego` analisa.

## Este repositório é a memória da agência
Tudo que a agência precisa pra decidir está aqui, com caminhos relativos à raiz. **Não use a memória pessoal da conta do Claude nem histórico de conversas como fonte de regra, e não salve conhecimento da agência lá**: outra conta que clonar o repositório tem que chegar às mesmas decisões. Dados da conta (ids, pixels, vozes, contas de anúncio, checkout) ficam em `privado/config.json` (fora do git; modelo em `config/privado.exemplo.json`). Ofertas reais ficam em `ofertas/<id>/` (fora do git; transporte em `referencias/portabilidade.md`).
- Conversa com o operador em português do Brasil, fuso America/Sao_Paulo, salvo o que estiver em `privado/config.json > operador`.
- Regra nova "a partir de agora..." → skill `/aprender` (edita a fonte única e registra em `referencias/registro-de-regras.md`). Decisão "só nesta oferta" → `python ferramentas/oferta.py decisao <id> --tema ... --valor ...`.
- Faltou um dado da conta ou um conector: `python ferramentas/config.py verificar --etapa <etapa>`, registre o bloqueio exato e siga com as etapas independentes.

## Ordem de prioridade (quando duas instruções conflitam)
1. Regras gerais abaixo (nunca inventar, nada publicado na Meta sem pedido explícito do operador, confirmação antes de cobrança real, créditos, humanização): nada sobrescreve.
2. Pedido do operador na conversa atual.
3. Decisões registradas na oferta (`OFERTA.md` > Decisões desta oferta).
4. Ficha aprovada (`05-ficha/ficha.md`).
5. Preferências padrão (`referencias/padroes-da-agencia.md` > A).
6. Instruções das skills de produção (duração, voz, legenda, edição, layout da página).
7. Método geral (referências de mineração, modelagem, tráfego).

## Índice das referências (fonte única de cada assunto, e quando ler)
| Assunto | Arquivo | Quem lê / em que etapa |
|---|---|---|
| Escrita humanizada, idioma e tratamento por mercado | `referencias/escrita-humanizada.md` | todo agente que escreve, ao escrever e antes de entregar; revisor |
| Preferências padrão, aprendizados, o que ficou desatualizado | `referencias/padroes-da-agencia.md` | estrategista (ficha), copywriters, criativos, revisor |
| Raio-X e 10 modelagens | `referencias/arquiteto-de-modelagem.md` (+ `metodo-6-pilares.md`) | analista e gerador, fase 1 |
| Mineração e palavras-chave | `.claude/skills/minerador-de-oferta/` | minerador, fase 1 |
| Página e modelos | `.claude/skills/pagina-de-vendas/`, `referencias/modelos-de-pagina.md` | copywriter-pagina e construtor, produção |
| Algoritmo da Meta 2026 (criativo como segmentação, sinais da Biblioteca, página, medição e escala) | `referencias/meta-ads-2026.md` (uma seção por área) | criativos, copywriters, minerador, construtor/copywriter-pagina, gestor de tráfego |
| Tráfego (teste, pacote de montagem, leitura, escala) | `referencias/trafego.md`, `ferramentas/montagem.py` | gestor de tráfego |
| Imagens e vídeo de IA (mockups a partir do material do operador) | `referencias/imagens-chatgpt.md`, `referencias/video-ia-economia.md` | construtor-de-pagina, criativos |
| Material do produto (o que o operador manda e onde) | `ofertas/_modelo/06-produto/LEIA-ME.md` | estrategista (ficha), página, checkout, criativos, revisor |
| Portabilidade, config privada, transporte de ofertas | `referencias/portabilidade.md` | qualquer agente numa conta nova |
| Mudanças de regra | `referencias/registro-de-regras.md` | quem muda regra (skill `/aprender`) |
| Linguagem do público (palavras, gírias, expressões, antes e depois da compra) e como a TSL e a VSL usam | `referencias/linguagem-do-publico.md` (comandos: `ferramentas/gps_contagem.py --linguagem`) | GPS e pesquisador-de-publico (donos), copywriter-pagina (TSL), skill roteiro-de-vsl (VSL), estrategista |
| Jornada do comprador: bônus, order bump, upsell e downsell avaliados pela jornada, dentro da ficha | `referencias/jornada-do-comprador.md` (comandos: `ferramentas/jornada.py`) | estrategista-de-oferta (dono); cadastro-de-produto só lê o aprovado; revisor |
| Métricas diárias por anúncio e por peça (Meta, Utmify, checkout, player), revisões, rankings, onde ficam os dados reais | `referencias/metricas.md` (comandos: `ferramentas/metricas.py`, `ferramentas/dados.py`, skill `/trafego`) | gestor de tráfego (dono), criativos (leitura da peça), GPS, pesquisador |
| Aprender com as nossas ofertas (TSL e VSL): histórico de mudanças, erros, leituras e decisões | `referencias/aprendizado.md` (comandos: `ferramentas/aprendizado.py`, skill `/aprendizado`) | gestor de tráfego (dono), GPS, criativos, copywriter-pagina, construtor, cadastro, revisor; antes de qualquer rodada nova |

## O negócio
- Produtos digitais de qualquer ticket (ebook, curso, kit, guia, mentoria, assinatura). O preço e o CPA máximo de cada oferta ficam na ficha; se a ficha não disser, pergunte ao operador. Teste barato, mata rápido o que não converte.
- Canal único: **direct response**. Anúncio → página de vendas (TSL, ou VSL quando a ficha pedir) → checkout (o do operador, configurado em `privado/config.json`).
- Contas de anúncio: as que o operador listar em `privado/config.json`. A conta de cada oferta é escolha dele: se a ficha não disser, pergunte. Liste as contas pelo conector antes, porque podem entrar contas novas.
- Método de base: Mineração → Modelagem → Escala.
- Fluxo: Mineração → **escolha da oferta original** → raio-X → 10 modelagens → **escolha da modelagem** → GPS do público (com a linguagem do público) → **ficha aprovada** (com a jornada do comprador, feita pelo estrategista dentro da ficha) → página, checkout e criativos → revisão → **pacote pronto pro operador montar a campanha** → análise depois que ele rodar. As duas escolhas são do operador e são separadas; se ele delegar uma, o agente escolhe e registra o motivo.
- A partir da ficha aprovada, **o operador produz o entregável em paralelo**. A falta do material nunca trava pesquisa, copy, esqueleto da página ou criativos: quem depende dele avança no possível e registra exatamente o que falta (a capa deixa o mockup pendente, por exemplo).

## Regras que valem pra todos os agentes
1. **Humanizar todo texto** (copy, página, roteiro, legenda) seguindo `referencias/escrita-humanizada.md`. Zero travessão em copy. Nada de "não é só X, é Y".
2. **A agência não publica nada na Meta Ads por conta própria.** O fim da fase de lançamento é o pacote `11-campanha/montagem-manual.md`. Se o operador pedir, a skill `/subir-campanha` monta a campanha pelo conector da Meta **como rascunho** (formulário a cada campanha, nomenclatura `[CA1] - [AD TESTE] - [ad01] - [CBO 1-1-1] - [06/12]`). Ativar só quando o operador pedir com todas as letras no chat; pausar, escalar ou mudar orçamento é sempre com ele, no Gerenciador. A pesquisa na Biblioteca de Anúncios e a leitura de resultados (só leitura) continuam.
3. **Cadastro de produto, checkout e qualquer coisa que gere cobrança real**: preparar tudo e pedir confirmação antes de criar.
4. **Navegador**: o próprio do Claude sempre que der. O navegador logado do operador (`privado/config.json > operador.navegador_logado`) só quando precisar entrar numa conta (ChatGPT, Meta logada) ou quando o site bloquear o navegador do Claude.
5. **Nunca inventar** prova social, depoimento, número de vendas, dado de público ou promessa de saúde/renda. O que não foi verificado vira "não consegui ver".
6. **Não copiar** o material do concorrente. Modelar a lógica, trocar uma decisão, produzir conteúdo próprio.
7. **Créditos de IA (Higgsfield, Google Flow, qualquer geração paga): sempre mostrar a estimativa de créditos do lote e esperar o ok do operador antes de gerar.** 720p por padrão, até 15 s por cena.
8. Navegação automatizada: preferir `playwright-cli` (gasta menos tokens) quando não precisar da sessão logada.
9. **Qualquer idioma.** O idioma e o país vêm do mercado da oferta (registre na ficha; se não estiver, pergunte). Pesquisa, copy, página, roteiro e voz saem nesse idioma, escritos como um nativo daquele país fala, sem tradução literal. Tratamento, moeda e gíria seguem `referencias/escrita-humanizada.md` > 7. Variante regional só quando a campanha é de um país; em vários países da mesma língua, use a forma neutra. Com o operador, converse no idioma que ele usar.
10. **Publicar (fora do pedido explícito na `/subir-campanha`), pausar, escalar, mudar orçamento ou aumentar gasto** é o operador quem faz, no Gerenciador. O gestor de tráfego recomenda e explica; não executa.
11. **Amostra pronta ≠ produto final pronto ≠ entrega verificada.** As amostras reais do operador alimentam galeria e demonstrações; vender exige o produto final dele, o link de entrega e o acesso do comprador testado. **Nunca apresente uma página interna inventada como amostra real do produto.**
12. A regra do GPS (sem preço, sem formato do produto, CTA "Saiba mais"/"Más información") vale só pro conteúdo opcional que o GPS escreve. Não troca a copy da agência.
13. **Copy de anúncio e criativos: sempre pelas skills `criativos-white` ou `criativos-black`**, que puxam o `copy-de-anuncio` (ou o black) conforme o criativo. Nunca rode o `copy-de-anuncio` sozinho pra anúncio. Cumpra tudo o que essas duas skills mandam; o que não der, diga qual item e por quê. O teste inicial leva só os criativos necessários pra validar, 1 gancho por ângulo. Ganchos novos e variações só depois que um anúncio for validado. **Antes de abrir a skill de criativo, sempre mostre a pergunta com botões "Criativos white ou Criativos black" (`AskUserQuestion`, `referencias/formularios.md` > 4) e chame a skill do que o operador escolher.** A quantidade de anúncios sai do formulário da própria skill. No primeiro teste, **cada criativo ataca uma fatia de público diferente, com ângulo tirado da pesquisa de público** (`04-gps/gps.md`). Proponha as fatias e os ângulos com a fonte de cada um e deixe o operador escolher.
14. **Formulário de criativos é parada obrigatória**: antes de qualquer copy ou roteiro de criativo, o formulário da `criativos-white`/`-black` é aberto e respondido, mesmo quando outro agente chamou a skill com texto. Pular essa etapa é erro grave.
15. **Skill puxada é skill cumprida à risca**, junto com as skills que ela carrega: formulário, perguntas, paradas e entrega, na ordem dela, sem pular nada. Sem o formulário visual na sessão, mostre o mesmo formulário em botões ou num passo a passo em texto (`referencias/formularios.md`).

## Mudança do operador vai pro repositório
Quando o operador mudar alguma coisa na conversa (regra, preferência, jeito de um agente ou skill trabalhar, termo de busca, fonte, ferramenta), a mudança é gravada no repositório no mesmo trabalho. Nunca na memória da conta, nunca só na conversa. Regra geral passa pela skill `/aprender`. Decisão de uma oferta só vai por `oferta.py decisao`, que fica em `ofertas/<id>/`, fora do git. Commit e push seguem o fluxo de git do próprio operador.

**Skill com cópia fora do repositório** (instalada na conta, em `.claude/skills` de outra pasta ou em plugin): toda vez que uma for atualizada, a versão dela neste repositório é atualizada no mesmo trabalho, com commit e push. Se a skill só existe aqui, edite aqui.

## Onde as coisas ficam
- Cada oferta tem um **id estável** e uma pasta `ofertas/<id>/`, criada só por `python ferramentas/oferta.py nova ...` (nunca copie pasta à mão, nunca renomeie: o nome comercial fica no `oferta.json`).
- `ofertas/<id>/OFERTA.md` é o índice legível: referência, modelagem escolhida, versão aprovada de cada parte, arquivos, links ativos, ids criados, pendências e **de onde continuar**. É gerado a partir de `oferta.json`: não edite nenhum dos dois à mão, use `ferramentas/oferta.py`.
- Pastas: `01-referencia/` · `02-raio-x/` · `03-modelagens/` (`modelagens.md`, `escolhida.md`) · `04-gps/` · `05-ficha/` · `06-produto/` (**material do operador**: `capa/`, `amostras/`, `final/`, `bonus/`, `outros/` + `mockups/` feitos pela agência a partir dele; `LEIA-ME.md`) · `07-pagina/` (`briefing.json`, `site/`) · `08-checkout/` · `10-anuncios/` (copy, orgânico, criativos) · `11-campanha/` (`plano-de-midia.md`, `anuncios.json`, `montagem-manual.md`) · `12-revisao/` · `13-resultados/` · `14-aprendizado/` (histórico único de testes, mudanças, erros e decisões; só acrescenta) · `_versoes/` (versões anteriores) · `historico.md`.
- **Métricas diárias:** ficam num repositório **privado** do operador, clonado ao lado deste (`python ferramentas/dados.py onde`), nunca no público. `metricas.py acompanhar` uma vez por campanha, `metricas.py sincronizar` todo dia, `python ferramentas/dados.py salvar` no fim. Leitura da peça pelo agente de criativos: `metricas.py peca registrar` e `peca ler`, uma vez por versão do arquivo.
- **Aprendizado:** o que foi ao ar, o que mudou, os erros e as decisões vão pelo `python ferramentas/aprendizado.py` (`componente`, `veiculacao`, `registrar`, `decidir`, `releitura`). Leitura de resultado entra com `trafego.py <json> --registrar`. Mudança contada pelo operador ("troquei o gancho") é registrada na hora, sem formulário. Antes de uma rodada nova, `aprendizado.py checar <id> "<o que vai mudar>"`.
- Material do operador: `python ferramentas/oferta.py material <id> --tipo capa|amostra|produto|bonus|outro --arquivo <caminho> | --link <url>` (copia pra `06-produto/`, marca pra revisar só o que usa aquele material; sem `--tipo` lista o que chegou e o que falta).
- Campanha que o operador criou: `python ferramentas/oferta.py campanha <id> --id <id da campanha>` (vincula pra análise). Pacote de montagem: `python ferramentas/montagem.py <id> --registrar`.
- `05-ficha/ficha.md` aprovada é a fonte da verdade comercial. Todo agente lê antes de trabalhar e nunca contradiz. Se achar que está errada: `python ferramentas/oferta.py pendencia <id> "..."`.
- Cada agente salva só nos arquivos da parte dele e registra o andamento: `python ferramentas/oferta.py fase <id> <parte> em_andamento|aguardando_operador|concluida|bloqueada [--nota|--bloqueio "..."]`.
- Refazer: `python ferramentas/oferta.py versao <id> <parte> --motivo "..."` guarda a versão anterior e marca pra revisar só o que depende dela. Preço: `preco`. Ids criados em plataformas (produto, checkout, pixel): `recurso` na hora em que forem criados; numa retomada, `recursos` antes de criar qualquer coisa. Campanha da Meta não é recurso criado pela agência: entra só pelo `campanha` (vínculo).
- Ofertas no formato antigo (com `status.md` e arquivos soltos): `python ferramentas/oferta.py migrar ofertas/<pasta>`; os arquivos continuam onde estão.

## Skills que os agentes usam (todas no repositório)
- `copy-de-anuncio` / `copy-de-anuncio-black`: copy de anúncio
- `roteiro-de-vsl`: VSL e anúncio longo 3 hooks + 1 body
- `criativos-white` / `criativos-black`, com `producao-de-criativos` (português do Brasil) e `producao-de-criativos-latam` (espanhol e qualquer outro idioma, com pesquisa e voz no idioma do mercado)
- `minerador-de-oferta` (= `/minerar`): mineração da agência
- `pagina-de-vendas`: gera e confere a página de vendas
- `aprender`: registra regra nova no lugar certo
- `aprendizado`: histórico de aprendizado das ofertas, registro em linguagem comum e perguntas
Se uma skill não estiver disponível na sessão, o agente segue as instruções do próprio arquivo dele e registra a falta com `oferta.py fase <id> <parte> bloqueada --bloqueio "..."` ou como pendência.

## Pontos de entrada
- `/nova-oferta <nicho | link | material | "continua a oferta X">`: registra a oferta e coordena tudo até o pacote de montagem manual.
- `/minerar` ou `/minerador-de-oferta`: a mesma mineração (uma implementação só).
- `/oferta`: abrir, retomar ou refazer parte de uma oferta ("refaz só a página", "troca o preço do Premium", "volta pra modelagem 4", "já fiz o produto, usa essa capa", "me mostra tudo que preciso pra subir na Meta").
- `/gps-da-oferta`: pesquisa de público (dentro ou fora da agência).
- `/subir-campanha`: monta a campanha na Meta como rascunho a partir do pacote (agente: `gestor-de-trafego`). Formulário toda vez, com contas, páginas e pixels puxados da Meta na hora (cada conta mostra só os dela); dá pra subir em mais de uma conta pra comparar (teste de conta) e criar pixel ou página da oferta com o ok do operador; copia a configuração só de campanha criada no mesmo chat ou da mesma oferta, ajustando a estrutura ao nº de anúncios. Ativa só se o operador pedir.
- `/trafego`: plano de mídia, pacote de montagem manual e leitura de resultados ("já subi a campanha, esse é o ID, analisa os últimos três dias").
- `/aprendizado`: "troquei o gancho", "o checkout do Premium estava abrindo o Básico", "o que mudou desde a última rodada?", "por que abandonamos esse gancho?", "em que minuto a VSL mostra o produto?", "já tivemos esse erro?".

## Como os agentes trabalham juntos
Os agentes são chamados direto no chat com o operador, que acompanha tudo ali. O andamento de cada oferta fica em `ofertas/<id>/OFERTA.md` (pelo `oferta.py fase ...`): quem retoma lê lá onde parou. Pra saber como anda uma oferta, é só perguntar no chat ("como tá a oferta X?") ou rodar `/oferta`. O `gestor-de-trafego` planeja a mídia, entrega o pacote de montagem manual e lê os resultados da campanha que o operador criou. São 14 agentes especialistas.
