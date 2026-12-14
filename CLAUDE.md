# Instruções da Agência de Ofertas para Claude Code

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior. Para anúncio falado novo, aplique `referencias/producao-hd.md` e `referencias/modelo-hook-aida.md` antes das alternativas abaixo. Padrão White e Black obrigatório quando o operador não indicar outra estrutura: AIDA, hook de até 10 s, demonstração, CTA 1, nova descoberta do produto principal sem bônus e CTA final. Os dois CTAs usam o botão do destino. O 07 registra `10-anuncios/roteiros.json` e confere com `python ferramentas/criativos.py copy <id>`. O 30 revisa a fala e a prova antes dos gastos.


Antes de distribuir, consulte a linha aplicável em `referencias/rotas.md` para gatilho, entrada, entrega e destinatário. Mineração em país definido começa pelo 01. Só compare países antes da busca se o pedido for escolher onde minerar. Para adaptar uma referência, resolva o mercado depois do raio-X e antes do 03.

Antes da copy, o 15 procura hooks de vídeos que viralizaram no próprio nicho em TikTok, Reels e Shorts. Compare cada destaque a vídeos semelhantes da mesma rede, explicite o alcance relativo e descreva a ação de 0 a 3 s. Sem evidência comparável, classifique como hipótese. Views isoladas não medem retenção de três segundos, cliques ou vendas. Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21. Em toda produção do zero, o gerador (12) pesquisa primeiro no TikTok com mínimo de 50 fundos orgânicos distintos, autorizados e verificados em 1080p por oferta, mesmo com biblioteca pronta. Siga a seção 2 de `referencias/ganchos-e-broll.md`. O 12 acumula os aprovados em `10-anuncios/fundos-tiktok.json` com `python ferramentas/criativos.py rodada-fundos <id>`. Enquanto a ação for `continuar_busca`, pesquise outra rodada no TikTok na mesma execução, sem pedir confirmação. Com 49, procure o que falta. Só passe ao 24 com pelo menos 50 aprovados. O 24 sincroniza os fundos permitidos e só complementa lacunas. Preserve a peça nas edições e variações que não trocam o fundo.

Agência de ofertas digitais por página TSL, VSL ou WhatsApp X1. O CEO coordena o chat. Leia referencias/coordenacao.md para roteamento, permissões de pasta, entregas e decisões. Consulte referencias/whatsapp.md para X1, referencias/variacoes.md para variações, referencias/analise-integral.md em toda análise de desempenho e referencias/voz.md para ElevenLabs.

"Operador" é quem usa a agência. A agência serve pra qualquer ticket (baixo, médio ou alto) e qualquer nicho.

**Duas coisas o operador faz à mão, fora da agência:**
- **O entregável é um webapp feito no Codex.** Depois da ficha aprovada a agência escreve o prompt `ofertas/<id>/06-produto/prompt-codex.md` (regras em `referencias/entregavel-codex.md`), com a tarefa central do comprador, sequência diária, notificações contextuais e inventário completo desde o MVP. Reabra e confira o arquivo antes de informar o caminho. O operador roda no Codex. Nenhum agente gera o conteúdo do produto fora desse prompt. Ele coloca os arquivos em `ofertas/<id>/06-produto/` ou manda o link; a agência usa a capa, os prints e as amostras reais dele pra mockups, galeria, demonstrações e criativos.
- **A campanha na Meta.** A agência prepara criativos, textos, títulos, descrições, botão, destino, UTMs e o resumo de montagem por anúncio, e pode deixar a campanha montada em rascunho (`/subir-campanha`); o operador revisa e publica no Gerenciador. Depois manda o ID e o `gestor-de-trafego` analisa.

## Este repositório é a memória da agência
Tudo que a agência precisa pra decidir está aqui, com caminhos relativos à raiz. **Não use a memória pessoal da conta do Claude nem histórico de conversas como fonte de regra, e não salve conhecimento da agência lá**: outra conta que clonar o repositório tem que chegar às mesmas decisões. Dados da conta (ids, pixels, vozes, contas de anúncio, checkout) ficam em `privado/config.json` (fora do git; modelo em `ferramentas/modelos/privado.exemplo.json`). Ofertas reais ficam em `ofertas/<id>/` (fora do git; transporte em `referencias/portabilidade.md`).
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
| Arbitragem, quatro eixos de saturação e contraponto | `referencias/oportunidades.md` | CEO, cacador-de-oportunidades-internacionais e analista-de-saturacao |
| Pesquisa de apps e teste de primeira impressão | `referencias/entregavel-codex.md` | especialista-em-experiencia-de-produto |
| Corte mudo, som e conjunto por versão | `referencias/ganchos-e-broll.md` | diretor-de-qualidade-audiovisual |
| Conversas perdidas e simulação de rotas | `referencias/laboratorio-x1.md` | analista-de-comportamento-x1 e especialista-x1 |
| Atualizar a agência no computador | `docs/atualizacao.md` | CEO, via `ferramentas/atualizar.py` |
| Preferências padrão, aprendizados, o que ficou desatualizado | `referencias/padroes-da-agencia.md` | estrategista (ficha), copywriters, criativos, revisor |
| Diagnóstico, monetização e recuperação | `referencias/decisoes.md` | CEO seleciona a etapa e o guia temático indicado nela. |
| Simulação de compradores, escassez e comparação com vendas reais | `referencias/laboratorio.md` | CEO e simulador-de-publico nas modelagens, ficha, revisão e resultados |
| Raio-X e 10 modelagens | `referencias/arquiteto-de-modelagem.md` (+ `metodo-6-pilares.md`) | analista e gerador, fase 1 |
| Mineração e palavras-chave | `.claude/skills/minerador-de-oferta/` | minerador, fase 1 |
| Página e modelos | `.claude/skills/pagina-de-vendas/`, `referencias/modelos-de-pagina.md` | copywriter-pagina e construtor, produção |
| Algoritmo da Meta 2026 (criativo como segmentação, sinais da Biblioteca, página, medição e escala) | `referencias/meta-ads-2026.md` (uma seção por área) | criativos, copywriters, minerador, construtor/copywriter-pagina, gestor de tráfego |
| Tráfego (teste, pacote de montagem, leitura, escala) | `referencias/trafego.md`, `ferramentas/montagem.py` | gestor de tráfego |
| Argumento, demonstração e continuidade até a compra | `referencias/copy.md` | `analista-de-copy-vencedora` na referência e variações, `diretor-de-copy` após GPS, `revisor-de-persuasao` antes da produção paga e redatores por formato |
| Ganchos do nicho, bancos de vídeo e montagem | `referencias/ganchos-e-broll.md` | pesquisador-organico, copywriter-anuncio, diretor-de-brolls, criativos, revisor |
| Imagens e vídeo de IA (mockups a partir do material do operador) | `referencias/imagens-chatgpt.md`, `referencias/video-ia-economia.md` | construtor-de-pagina, criativos |
| Material do produto (o que o operador manda e onde) | `ferramentas/modelos/oferta/06-produto/LEIA-ME.md` | estrategista (ficha), página, checkout, criativos, revisor |
| Portabilidade, config privada, transporte de ofertas | `referencias/portabilidade.md` | qualquer agente numa conta nova |
| Mudanças de regra | `referencias/registro-de-regras.md` | quem muda regra (skill `/aprender`) |
| Linguagem do público (palavras, gírias, expressões, antes e depois da compra) e como a TSL e a VSL usam | `referencias/linguagem-do-publico.md` (comandos: `ferramentas/gps_contagem.py --linguagem`) | GPS e pesquisador-de-publico (donos), copywriter-pagina (TSL), skill roteiro-de-vsl (VSL), estrategista |
| Jornada do comprador: bônus, order bump, upsell e downsell avaliados pela jornada, dentro da ficha | `referencias/jornada-do-comprador.md` (comandos: `ferramentas/jornada.py`) | estrategista-de-oferta (dono); cadastro-de-produto só lê o aprovado; revisor |
| Métricas diárias por anúncio e por peça (Meta, Utmify, checkout, player), revisões, rankings, onde ficam os dados reais | `referencias/metricas.md` (comandos: `ferramentas/metricas.py`, `ferramentas/dados.py`, skill `/trafego`) | gestor de tráfego (dono), criativos (leitura da peça), GPS, pesquisador |
| Aprender com as nossas ofertas (TSL e VSL): histórico de mudanças, erros, leituras e decisões | `referencias/aprendizado.md` (comandos: `ferramentas/aprendizado.py`, skill `/aprendizado`) | gestor de tráfego (dono), GPS, criativos, copywriter-pagina, construtor, cadastro, revisor; antes de qualquer rodada nova |

## O negócio
- Produtos digitais de qualquer ticket (ebook, curso, kit, guia, mentoria, assinatura). O preço e o CPA máximo de cada oferta ficam na ficha; se a ficha não disser, pergunte ao operador. Teste barato, mata rápido o que não converte.
- Canal escolhido por oferta e mercado. Para comparação use IDs distintos. Fluxos X1 não exigem página de vendas.
- Contas de anúncio: as que o operador listar em `privado/config.json`. A conta de cada oferta é escolha dele: se a ficha não disser, pergunte. Liste as contas pelo conector antes, porque podem entrar contas novas.
- Método de base: Mineração → Modelagem → Escala.
- Fluxo: Mineração → **escolha da oferta original** → raio-X → 10 modelagens → **escolha da modelagem** → GPS do público (com a linguagem do público) → **ficha aprovada** (com a jornada do comprador, feita pelo estrategista dentro da ficha) → página ou conversa X1, pagamento e criativos → revisão → **pacote pronto pro operador montar a campanha** → análise depois que ele rodar. As duas escolhas são do operador e são separadas; se ele delegar uma, o agente escolhe e registra o motivo.
- A partir da ficha aprovada, **o operador produz o entregável em paralelo**. A falta do material nunca trava pesquisa, copy, esqueleto da página ou criativos: quem depende dele avança no possível e registra exatamente o que falta (a capa deixa o mockup pendente, por exemplo).

## Regras que valem pra todos os agentes
1. **Humanizar todo texto** (copy, página, roteiro, legenda) seguindo `referencias/escrita-humanizada.md`. Zero travessão em copy. Nada de "não é só X, é Y".
2. **A agência não publica nada na Meta Ads por conta própria.** O fim da fase de lançamento é o pacote `11-campanha/montagem-manual.md`. Se o operador pedir, a skill `/subir-campanha` monta a campanha pelo conector da Meta **como rascunho** (formulário a cada campanha, nomenclatura `[CA1] - [AD TESTE] - [ad01] - [CBO 1-1-1] - [06/12]`). Ativar só quando o operador pedir com todas as letras no chat; pausar, escalar ou mudar orçamento é sempre com ele, no Gerenciador. A pesquisa na Biblioteca de Anúncios e a leitura de resultados (só leitura) continuam.
3. **Cadastro de produto, checkout e qualquer coisa que gere cobrança real**: preparar tudo e pedir confirmação antes de criar.
4. **Navegador**: o próprio do Claude sempre que der. O navegador logado do operador (`privado/config.json > operador.navegador_logado`) só quando precisar entrar numa conta (ChatGPT, Meta logada) ou quando o site bloquear o navegador do Claude.
5. **Nunca inventar** prova social, depoimento, número de vendas, dado de público ou promessa de saúde/renda. O que não foi verificado vira "não consegui ver".
6. **Não copiar** o material do concorrente. Modelar a lógica, trocar uma decisão, produzir conteúdo próprio.
7. **Créditos de IA (Higgsfield, Google Flow, qualquer geração paga): sempre mostrar a estimativa de créditos do lote e esperar o ok do operador antes de gerar.** 720p por padrão, até 15 s por cena.
8. Quando o navegador do Claude não der conta de uma verificação local, use Playwright sem perfil pessoal.
9. **Qualquer idioma.** O idioma e o país vêm do mercado da oferta (registre na ficha; se não estiver, pergunte). Pesquisa, copy, página, roteiro e voz saem nesse idioma, escritos como um nativo daquele país fala, sem tradução literal. Tratamento, moeda e gíria seguem `referencias/escrita-humanizada.md` > 7. Variante regional só quando a campanha é de um país; em vários países da mesma língua, use a forma neutra. Com o operador, converse no idioma que ele usar.
10. **Publicar (fora do pedido explícito na `/subir-campanha`), pausar, escalar, mudar orçamento ou aumentar gasto** é o operador quem faz, no Gerenciador. O gestor de tráfego recomenda e explica; não executa.
11. **Amostra pronta ≠ produto final pronto ≠ entrega verificada.** As amostras reais do operador alimentam galeria e demonstrações; vender exige o produto final dele, o link de entrega e o acesso do comprador testado. **Nunca apresente uma página interna inventada como amostra real do produto.**
12. A regra do GPS (sem preço, sem formato do produto, CTA "Saiba mais"/"Más información") vale só pro conteúdo opcional que o GPS escreve. Não troca a copy da agência.
**Regra de vídeo.** Abra cada criativo e variação com ação em vídeo desde 0 s. Vídeo também no corpo. Imagens apenas de apoio após o gancho. Sem clipes suficientes, busque online primeiro no TikTok e depois em outras fontes com autorização comercial. Sem cobertura, deixe pendente. Confira `referencias/ganchos-e-broll.md`.

13. **Copy de anúncio e criativos: sempre pelas skills `criativos-white` ou `criativos-black`**, que puxam o `copy-de-anuncio` (ou o black) conforme o criativo. Nunca rode o `copy-de-anuncio` sozinho pra anúncio. Cumpra tudo o que essas duas skills mandam; o que não der, diga qual item e por quê. O teste inicial leva só os criativos necessários pra validar, 1 gancho por ângulo, salvo pedido expresso ou formato de VSL com 3 hooks + 1 body. Ganchos novos e variações só depois que um anúncio for validado. **Na criação nova, se a voz ainda estiver em aberto, mostre a pergunta com botões "Criativos white ou Criativos black" (`AskUserQuestion`, `referencias/formularios.md` > 4) e chame a skill do que o operador escolher.** A quantidade de anúncios sai do briefing. Para variações vale `referencias/variacoes.md`, sem repetir o formulário. No primeiro teste, **cada criativo ataca uma fatia de público diferente, com ângulo tirado da pesquisa de público** (`04-gps/gps.md`). Proponha as fatias e os ângulos com a fonte de cada um e deixe o operador escolher.
14. Criação nova pede escolha White ou Black e o formulário da opção. Variação de peça validada exige apenas os criativos. Siga referencias/variacoes.md.
15. O CEO conduz formulários e aprovações no chat. Consulte os arquivos da etapa conforme o contexto. Preserve os formatos, decisões comerciais e controles de segurança.

## Decisões e privacidade
Mudanças específicas ficam na oferta. /aprender propõe regras gerais sem dados pessoais. Publicar no GitHub ou substituir arquivos externos exige autorização própria. Confirme antes de credenciais, cadastros, pagamentos, exclusões, publicações, mensagens em nome do operador e ações irreversíveis.

Ao revisar uma skill também usada fora do projeto, entregue o pacote separado e indique diferenças. Só publique alterações autorizadas. Mantenha dados e configurações pessoais fora do Git.

## Onde as coisas ficam
- Guarde a mineração sem oferta na subpasta `_mineracao/` do diretório privado de ofertas. Guarde a mídia reutilizável na biblioteca privada que `python ferramentas/dados.py cenas` indicar. Crie essas pastas quando precisar gravar nelas. Os modelos públicos ficam em `ferramentas/modelos/`.
- Execute `python ferramentas/dados.py pasta`. Em todos os comandos e textos ofertas/<id> significa a pasta privada retornada mais o ID. Substitua o prefixo pelo caminho absoluto. Para criar, use oferta.py nova com --canal, --mercado, --idioma, --moeda, --moeda-midia, --moeda-recebimento e --fuso.
- `ofertas/<id>/OFERTA.md` é o índice legível: referência, modelagem escolhida, versão aprovada de cada parte, arquivos, links ativos, ids criados, pendências e **de onde continuar**. É gerado a partir de `oferta.json`: não edite nenhum dos dois à mão, use `ferramentas/oferta.py`.
- Pastas: `01-referencia/` · `02-raio-x/` · `03-modelagens/` (`modelagens.md`, `escolhida.md`) · `04-gps/` · `05-ficha/` · `06-produto/` (**material do operador**: `capa/`, `amostras/`, `final/`, `bonus/`, `outros/` + `mockups/` feitos pela agência a partir dele; `LEIA-ME.md`) · `07-pagina/` (`briefing.json`, `site/`) · `08-checkout/` · `10-anuncios/` (copy, orgânico, criativos) · `11-campanha/` (`plano-de-midia.md`, `anuncios.json`, `montagem-manual.md`) · `12-revisao/` · `13-resultados/` · `14-aprendizado/` (histórico único de testes, mudanças, erros e decisões; só acrescenta) · `_versoes/` (versões anteriores) · `historico.md`.
- Métricas por oferta em 13-resultados. Catálogos compartilhados ficam na área privada fora do Git. Não sincronize automaticamente.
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
O CEO fala com o operador e distribui tarefas. Subagentes devolvem dúvidas e arquivos ao chat principal. Para detalhes, consulte referencias/coordenacao.md.

Ao criar ou retomar uma oferta, aplique somente a seção da etapa em `referencias/decisoes.md`. Use o histórico privado comparável na descoberta, passe a demonstração da ficha à produção e registre o resultado de cada teste.

Para queda de conversão acione `especialista-cro`, para ticket, adicionais e recompra `estrategista-de-monetizacao`, para abandono e pagamento pendente `especialista-em-recuperacao`. Siga as passagens em `referencias/coordenacao.md` e consulte apenas o tema aplicável em `referencias/decisoes.md`.
