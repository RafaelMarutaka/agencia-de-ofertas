---
name: minerador-de-oferta
description: "Minera ofertas na Biblioteca de Anúncios da Meta e no orgânico (TikTok, Shorts, Reels), separa cada oferta por produto, valida sinais de procura e escala, ranqueia e para pro Rafael escolher a oferta original. Da escolhida grava o cartão da referência (fontes, destino e evidências) que a agência usa no raio-X e nas 10 modelagens. É a mesma implementação de /minerar e do agente minerador. Chamada sozinha abre um formulário."
---

# Minerador de oferta (versão da agência)

Implementação única da mineração da agência. `/minerar`, `/minerador-de-oferta`, o agente `minerador` e a fase 1 do `/nova-oferta` chegam todos aqui: **uma rodada de buscas, uma lista, uma escolha**. Não rodar as buscas duas vezes.

O que esta skill faz:
1. Minerar ofertas da faixa pedida que estão rodando agora na Biblioteca de Anúncios da Meta.
2. Procurar sinais de procura e de escala fora da Biblioteca (TikTok, Shorts, Reels, comentários, buscas).
3. Separar cada oferta por produto, validar, ranquear e parar pro Rafael escolher **a oferta original** (top 5).
4. Gravar o cartão da referência escolhida (`ofertas/<id>/01-referencia/referencia.md`) com fontes, destino e evidências.

O que vem depois da escolha **não é desta skill**: o raio-X e as 10 modelagens são do `analista-de-oferta` + `gerador-de-ideias` (`referencias/arquiteto-de-modelagem.md`), a pesquisa de público é do `gps-da-oferta`, a escada e os preços confirmados são da ficha do `estrategista-de-oferta`. (A versão antiga desta skill fazia raio-X, público, modelagem vertical/horizontal e oferta sugerida aqui dentro; isso foi unificado com a agência pra não haver dois métodos.)

O dia a dia é low ticket, mas a faixa de cada mineração vem do formulário ou do que o Rafael disser. Nunca puxar de volta pro low ticket quando ele pedir médio ou high.

## Arquivos de apoio (ler na etapa indicada)

| Arquivo | Quando ler |
|---|---|
| `references/palavras-chave.md` | Etapa 2, plano de busca |
| `references/sinais-e-pontuacao.md` | Etapas 3 a 5, mineração, orgânico, nota |
| `references/links-biblioteca.md` | Etapa 3, antes de citar qualquer anunciante |
| `references/formatos-de-saida.md` | Antes de salvar a mineração e o cartão da referência |
| `referencias/escrita-humanizada.md` (raiz do repositório) | Antes de escrever nomes, resumos e o top 5 |

Filtro de concepção (seção logo abaixo): reler nas etapas 3 e 5.

---

## Filtro de concepção (aula 1, Rota do Low Ticket, Thierry Serafim)

Régua de qualidade da concepção, valendo quando o ticket é low (R$17 a R$97 na régua dele; R$5 a R$10 é "ultra low", dá pouco lucro sem order bump e upsell). É heurística de um mentor, não fato do mercado: nos relatórios entra com o rótulo **Leitura** e a expressão "leitura pelo filtro de concepção". Aplicar nas etapas 3 (busca) e 5 (nota); o raio-X da agência usa o molde de concepção também. Quando o ticket pedido for médio ou high, usar só como pergunta de apoio, sem descartar nem tirar ponto.

**Princípio:** vender o que a pessoa já quer resolver, não o que ela precisa. Quem precisa de nutricionista quer cardápio pronto. O produto chega como a solução de uma dor que já existe, nunca como algo inventado.

**Os 7 testes (cada oferta candidata responde um a um, com evidência da página ou do anúncio):**
1. Necessidade real: a dor já existe no dia a dia da pessoa ou foi inventada?
2. Motivo de compra concreto: ela usa isso numa tarefa, prova ou trabalho real?
3. Específico: resolve uma coisa só, num subnicho (não "tudo do nicho")?
4. Utilidade prática: serve pra consultar, estudar, organizar ou executar?
5. Fácil de começar: dá pra usar na hora, sem preparação?
6. Preço acessível pra essa ajuda?
7. Entrega cumpre a promessa: o conteúdo mostrado bate com o anunciado? (a quantidade de páginas sozinha não explica valor)

**Molde de descrição (usar no raio-x):** `necessidade + conteúdo organizado + forma de uso`. Ex.: dúvida específica no trabalho + referência visual + consulta rápida.

**Três perguntas ao olhar a página:** qual necessidade atende, como o produto ajuda e se a entrega combina com a promessa. Pensar como a persona que compraria, sem o "isso não vende" de cara antes de analisar a concepção.

**Concepção é a planta antes do produto:** para quem, qual dor, qual solução, qual formato de entrega (guia visual, resumo, planilha, modelo). Produto (o material), oferta (embalagem: ângulo, nome, pacote, preço) e página (onde se explica) são coisas separadas. O mesmo produto muda de resultado conforme o ângulo e o nome (ex.: "Resumo CFC" vs "Mapa da Aprovação CFC").

**Padrões observados nas ofertas que ele mostrou (sinal pra procurar, não regra):**
- Formato: guia visual, ficha de consulta, apostila visual, resumo ilustrado, fórmulas ou configurações prontas, passo a passo com fotos, material pra abrir ao lado do trabalho.
- Público: profissionais de ofício (cabeleireira, mecânico, técnico de eletrônica, técnico de som de igreja) e estudantes ou concurseiros.
- Promessa de tempo e simplicidade: "consulte em 10 segundos", "em menos de 30 segundos", "uma página por conceito".
- Mecanismo único no recorte: "as matérias que mais travam", em vez do genérico "resumos de X". Oferta "mais do mesmo" cai no oceano vermelho.
- Página: dois planos (básico e completo com bônus de apoio: tabela de parede, ficha pra imprimir, casos resolvidos), seção "veja por dentro do material" com páginas reais, garantia, prova social, urgência de data em nicho de prova.
- Funil: página com checkout ou WhatsApp com Pix depois de enviar o material (ex.: R$9,90).
- Mineração: anúncios ativos ordenados pelos mais recentes e com selo de baixo volume de impressões pra achar oferta começando a rodar; buscar por termo de formato ("guia visual").

---

## Etapa 1: formulário de mineração

### Quando abrir

- Skill chamada sem texto nenhum (só o comando): abre o formulário.
- Skill chamada com texto ("minera crochê no México pra X1", um link, um print): NÃO abre o formulário. Usa o que veio, assume o resto pelos padrões (abaixo) e pergunta só o indispensável, no máximo uma pergunta curta. Se vier link de concorrente, essa é a oferta escolhida: não minera; monta o cartão da referência (etapa 6) e a esteira segue no raio-X.

### Como abrir

1. Chamar `mcp__visualize__read_me` com o módulo `elicitation`, em silêncio (não narrar).
2. Escrever uma frase curta avisando que o formulário vem a seguir.
3. Chamar `mcp__visualize__show_widget` com o HTML abaixo exatamente como está (title `formulario_mineracao_ofertas`).
4. Parar e esperar. As respostas chegam numa mensagem que começa com "Detalhes da mineração". Usar como briefing, sem perguntar de novo o que veio.
5. Se vier "(Skipped the form...)", perguntar em texto, numa mensagem curta, só: país, nicho (ou "qualquer coisa boa") e se é X1 ou Direct.
6. Se `mcp__visualize__show_widget` não existir na sessão, usar `AskUserQuestion` com as 4 perguntas principais (país, ponto de partida, canal, até onde ir) e assumir o resto pelos padrões. Sem `AskUserQuestion`, fazer as mesmas perguntas numa lista curta numerada.

A ordem das perguntas segue a ordem em que a mineração decide: onde buscar, o que buscar, por qual canal (muda as palavras-chave), que sinal vale mais e até onde ir. Se o componente aceitar estilo inline nas pílulas, pode usar o acabamento da skill da Bia (borda de 12px, ícone Tabler à esquerda, sombra leve). Perguntas e valores não mudam.

```html
<h2 class="sr-only">Formulário de mineração de ofertas: país, ponto de partida, nicho, canal, formato, ticket, sinal procurado, fontes, profundidade, exclusões e observações.</h2>
<form class="elicit">
  <div class="elicit-header">
    <i class="ti ti-pick" style="font-size:20px" aria-hidden="true"></i>
    <span>Detalhes da mineração</span>
  </div>
  <div class="elicit-body">

    <div class="elicit-group">
      <label class="elicit-question">Em que país eu procuro? Pode marcar mais de um</label>
      <div class="elicit-pills" data-name="pais" data-multi="true">
        <button type="button" class="elicit-pill" data-value="Brasil"><i class="ti ti-map-pin" aria-hidden="true"></i> Brasil</button>
        <button type="button" class="elicit-pill" data-value="México"><i class="ti ti-flag" aria-hidden="true"></i> México</button>
        <button type="button" class="elicit-pill" data-value="Colômbia"><i class="ti ti-flag" aria-hidden="true"></i> Colômbia</button>
        <button type="button" class="elicit-pill" data-value="Argentina"><i class="ti ti-flag" aria-hidden="true"></i> Argentina</button>
        <button type="button" class="elicit-pill" data-value="Chile e Peru"><i class="ti ti-flag" aria-hidden="true"></i> Chile e Peru</button>
        <button type="button" class="elicit-pill" data-value="EUA (espanhol)"><i class="ti ti-flag" aria-hidden="true"></i> EUA hispano</button>
        <button type="button" class="elicit-pill" data-value="Outro" data-other><i class="ti ti-world-search" aria-hidden="true"></i> Outro</button>
      </div>
      <input type="text" class="elicit-other" data-for="pais" placeholder="Qual país e idioma?" hidden>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">De onde eu parto?</label>
      <div class="elicit-pills" data-name="partida" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Garimpo aberto"><i class="ti ti-sparkles" aria-hidden="true"></i> Garimpo aberto: me traz o que tá escalando</button>
        <button type="button" class="elicit-pill" data-value="Nicho definido"><i class="ti ti-target" aria-hidden="true"></i> Tenho um nicho em mente</button>
        <button type="button" class="elicit-pill" data-value="Concorrente"><i class="ti ti-link" aria-hidden="true"></i> Tenho um concorrente pra destrinchar</button>
        <button type="button" class="elicit-pill" data-value="Vizinho de oferta minha"><i class="ti ti-arrows-split" aria-hidden="true"></i> Quero vizinhos de uma oferta que já rodo</button>
      </div>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Qual nicho, link ou oferta? Vazio = eu escolho pela lista de palavras-chave</label>
      <textarea class="elicit-textarea" data-name="alvo" placeholder="Ex.: moldes de feltro, atlas de fisioterapia, link da Biblioteca ou da página, nome da sua oferta (Nacimiento MX)"></textarea>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Vende por onde? Isso muda as buscas</label>
      <div class="elicit-pills" data-name="canal" data-multi="false">
        <button type="button" class="elicit-pill" data-value="X1"><i class="ti ti-brand-whatsapp" aria-hidden="true"></i> X1 (WhatsApp): busco com "api" no fim</button>
        <button type="button" class="elicit-pill" data-value="Direct"><i class="ti ti-shopping-cart" aria-hidden="true"></i> Direct (página + checkout)</button>
        <button type="button" class="elicit-pill" data-value="Os dois"><i class="ti ti-arrows-shuffle" aria-hidden="true"></i> Os dois, separados</button>
      </div>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Que tipo de produto você topa fazer?</label>
      <div class="elicit-pills" data-name="formato" data-multi="true">
        <button type="button" class="elicit-pill" data-value="Moldes"><i class="ti ti-scissors" aria-hidden="true"></i> Moldes</button>
        <button type="button" class="elicit-pill" data-value="Atlas e mapas visuais"><i class="ti ti-map-2" aria-hidden="true"></i> Atlas e mapas</button>
        <button type="button" class="elicit-pill" data-value="Fichas e cartões"><i class="ti ti-cards" aria-hidden="true"></i> Fichas</button>
        <button type="button" class="elicit-pill" data-value="Kit ou pack em PDF"><i class="ti ti-package" aria-hidden="true"></i> Kit em PDF</button>
        <button type="button" class="elicit-pill" data-value="Atividades para imprimir"><i class="ti ti-printer" aria-hidden="true"></i> Atividades</button>
        <button type="button" class="elicit-pill" data-value="Guia ou manual"><i class="ti ti-book" aria-hidden="true"></i> Guia</button>
        <button type="button" class="elicit-pill" data-value="Planilha ou template"><i class="ti ti-table" aria-hidden="true"></i> Planilha</button>
        <button type="button" class="elicit-pill" data-value="Curso ou treinamento"><i class="ti ti-school" aria-hidden="true"></i> Curso</button>
        <button type="button" class="elicit-pill" data-value="Mentoria ou consultoria"><i class="ti ti-users" aria-hidden="true"></i> Mentoria</button>
        <button type="button" class="elicit-pill" data-value="Comunidade ou assinatura"><i class="ti ti-users-group" aria-hidden="true"></i> Comunidade</button>
        <button type="button" class="elicit-pill" data-value="Qualquer um"><i class="ti ti-wand" aria-hidden="true"></i> Qualquer um</button>
      </div>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Qual o ticket do produto que você quer achar?</label>
      <div class="elicit-pills" data-name="ticket" data-multi="true">
        <button type="button" class="elicit-pill" data-value="Low ticket padrão (R$10 / MX$100)"><i class="ti ti-coin" aria-hidden="true"></i> Low ticket padrão: R$10 ou MX$100</button>
        <button type="button" class="elicit-pill" data-value="Low ticket até R$47 / MX$300"><i class="ti ti-coins" aria-hidden="true"></i> Low ticket até R$47 ou MX$300</button>
        <button type="button" class="elicit-pill" data-value="Médio ticket (R$47 a R$497)"><i class="ti ti-stairs-up" aria-hidden="true"></i> Médio: R$47 a R$497</button>
        <button type="button" class="elicit-pill" data-value="High ticket (acima de R$497)"><i class="ti ti-diamond" aria-hidden="true"></i> High ticket: acima de R$497</button>
        <button type="button" class="elicit-pill" data-value="Qualquer ticket"><i class="ti ti-wand" aria-hidden="true"></i> Qualquer um</button>
        <button type="button" class="elicit-pill" data-value="Outro" data-other><i class="ti ti-pencil" aria-hidden="true"></i> Outra faixa</button>
      </div>
      <input type="text" class="elicit-other" data-for="ticket" placeholder="Qual faixa? Ex.: R$997 a R$2.000, US$27" hidden>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Que sinal pesa mais pra você?</label>
      <div class="elicit-pills" data-name="sinal" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Novas subindo"><i class="ti ti-rocket" aria-hidden="true"></i> Novas subindo (poucos dias, muita duplicação)</button>
        <button type="button" class="elicit-pill" data-value="Consolidadas"><i class="ti ti-shield-check" aria-hidden="true"></i> Consolidadas (30+ dias no ar)</button>
        <button type="button" class="elicit-pill" data-value="As duas separadas"><i class="ti ti-layout-columns" aria-hidden="true"></i> As duas, em tabelas separadas</button>
      </div>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Confiro procura no orgânico também?</label>
      <div class="elicit-pills" data-name="organico" data-multi="true">
        <button type="button" class="elicit-pill" data-value="TikTok"><i class="ti ti-brand-tiktok" aria-hidden="true"></i> TikTok</button>
        <button type="button" class="elicit-pill" data-value="YouTube e Shorts"><i class="ti ti-brand-youtube" aria-hidden="true"></i> YouTube e Shorts</button>
        <button type="button" class="elicit-pill" data-value="Reels"><i class="ti ti-brand-instagram" aria-hidden="true"></i> Reels</button>
        <button type="button" class="elicit-pill" data-value="Google Trends"><i class="ti ti-trending-up" aria-hidden="true"></i> Google Trends</button>
        <button type="button" class="elicit-pill" data-value="Só a Biblioteca"><i class="ti ti-brand-meta" aria-hidden="true"></i> Não, só a Biblioteca</button>
      </div>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Até onde eu vou?</label>
      <div class="elicit-pills" data-name="profundidade" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Só a lista"><i class="ti ti-list-search" aria-hidden="true"></i> Só a lista com top 5</button>
        <button type="button" class="elicit-pill" data-value="Lista + raio-x"><i class="ti ti-x-ray" aria-hidden="true"></i> + raio-X e as 10 modelagens do que você escolher</button>
        <button type="button" class="elicit-pill" data-value="Esteira completa"><i class="ti ti-file-check" aria-hidden="true"></i> Esteira completa (/nova-oferta)</button>
      </div>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">O que eu deixo de fora?</label>
      <textarea class="elicit-textarea" data-name="excluir" placeholder="Ex.: nichos que você já roda, alfabetização (saturado), anunciantes que você já conhece, saúde"></textarea>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Mais alguma coisa?</label>
      <textarea class="elicit-textarea" data-name="observacoes" placeholder="Ex.: produto que eu consiga fazer em 2 dias, de olho no Dia das Mães, só ideias com concorrente em pesos"></textarea>
    </div>

  </div>
  <div class="elicit-footer">
    <button type="button" class="elicit-skip">Pular</button>
    <button type="button" class="elicit-submit">Começar mineração</button>
  </div>
</form>
```

### Como ler as respostas

- **País:** cada país vira uma rodada de buscas no idioma dele (Brasil em português, os outros em espanhol). País "Outro": buscar no idioma digitado e avisar numa linha que as palavras-chave foram traduzidas pela skill e podem render menos.
- **Ponto de partida:**
  - Garimpo aberto: buscas pela matriz de `references/palavras-chave.md`, cruzando os formatos marcados com nichos da lista.
  - Nicho definido: todas as buscas giram em torno do nicho digitado, variando formato e termo de oferta.
  - Concorrente: o link dele já é a oferta escolhida. Pular a mineração ampla, montar o cartão da referência (etapa 6) e passar pro raio-X da agência.
  - Vizinho de oferta minha: ler a ficha da oferta (`ofertas/<id>/05-ficha/ficha.md`, ou `ofertas/<id>/ficha.md` em oferta antiga) e minerar públicos vizinhos, conteúdos próximos e datas seguintes do mesmo motor.
- **Canal:** decide as palavras-chave (regra do `api`). X1 = toda busca com `api` no fim. Direct = sem `api`. Os dois = cada busca rodada duas vezes, com e sem `api`, achados em duas tabelas (X1 e Direct).
- **Formato:** filtra o top e orienta as buscas. "Qualquer um" = sem filtro.
- **Ticket:** define a faixa que a mineração procura. Preço da nova oferta só aparece depois, como preço sugerido nas modelagens. Mais de uma faixa marcada = uma tabela por faixa. A faixa muda palavras-chave, descartes, sinais, filtros da modelagem e o tipo de bônus e upsell:
  - Low ticket: regras padrão. Oferta acima da faixa só entra se o motor couber recortado (ex.: 13 ebooks viram 1 volume).
  - Médio ticket: aceita curso curto, kit grande, comunidade barata, desafio pago, bundle. Destino costuma ser página com VSL ou checkout direto.
  - High ticket: aceita curso completo, mentoria, consultoria, imersão, comunidade cara e serviço. Destino costuma ser aula gratuita, webinar, formulário de aplicação, sessão estratégica ou WhatsApp de closer. Não recortar a oferta pra caber em low ticket: modelar no mesmo patamar.
  - Qualquer ticket: não filtra por preço; anotar a faixa de cada achado na tabela.
- **Sinal:** decide a ordem do ranking. "As duas separadas" = tabela de novas subindo e tabela de consolidadas.
- **Orgânico:** quais fontes conferir na etapa 4. "Não, só a Biblioteca" pula a etapa 4 (a pesquisa de público é feita depois pelo GPS, sobre a modelagem escolhida).
- **Profundidade:** para exatamente onde o Rafael pediu.
  - Só a lista: para no top 5 (e grava o cartão da referência se ele escolher).
  - Lista + raio-x: depois da escolha, segue a esteira da agência até a parada "Qual das 10 modelagens você escolhe?" (analista + gerador, `referencias/arquiteto-de-modelagem.md`).
  - Esteira completa: depois da escolha, segue o `/nova-oferta` inteiro.
- **Excluir:** filtro duro.
- **Mais alguma coisa:** ordem do Rafael pra este lote. Se bater numa regra fixa (nada inventado, sem promessa de renda ou saúde, sem copiar material), seguir a regra e avisar numa linha.

### Antes de começar o trabalho

Mostrar em 2 ou 3 linhas o que entendeu (países, nicho ou modo, canal, ticket, até onde vai) e começar na mesma resposta. Não esperar confirmação.

### Padrões quando o Rafael não disser

País: Brasil e México. Canal: os dois. Ticket: low ticket padrão (R$10 no Brasil, MX$100 no México), a não ser que ele cite outra faixa ou um produto que claramente não é low ticket. Formato: qualquer um. Sinal: as duas, separadas. Orgânico: todas as fontes acessíveis. Profundidade: parar na escolha (etapa 5); depois que ele escolher, gravar a referência e seguir até as 10 modelagens.

---

## Etapa 0: preparação (silenciosa, antes da busca)

1. Ler o `CLAUDE.md` do repositório e `python ferramentas/oferta.py lista` + `ofertas/_mineracao/`, pra saber o que já foi minerado, que ofertas já rodam e o que foi descartado. Achado repetido só entra marcado "já minerado em <data>" e com o que mudou.
2. Oferta da agência: se veio de `/nova-oferta`, já existe `ofertas/<id>/` (o id vem no pedido). Se a skill foi chamada sozinha e o Rafael escolher uma referência, criar a oferta na hora da escolha: `python ferramentas/oferta.py nova <slug> --entrada nicho "<nicho>" --mercado <BR|MX|...> --canal <x1|direct|os-dois>`.
3. Ferramentas:
   - Biblioteca de Anúncios: `ads_library_search` do conector Meta Ads. Sem ela, navegador.
   - Navegador: o próprio do Claude desktop (`Claude_Browser__*`); o navegador logado do operador (`privado/config.json > operador.navegador_logado`) só quando precisar de login ou quando o navegador do Claude for bloqueado; nunca o Chrome. Página sem login e nenhum navegador do Claude: `playwright-cli`.
   - Download de vídeo: `yt-dlp` no PC do Rafael. Na nuvem costuma não ter.
   - A nuvem não abre `*.netlify.app` e às vezes bloqueia TikTok: abrir pelo PC dele. O que não der vira "não consegui ver". Nunca travar a mineração por uma fonte.
4. Registro: com oferta, `python ferramentas/oferta.py fase <id> referencia em_andamento --agente minerador --nota "minerando <tema>"`; sem oferta, `python escritorio/evento.py minerador inicio "<tema>"`.

## Etapa 2: plano de busca

Ler `references/palavras-chave.md`. Resumo do que importa:

- Combinar **um termo de formato + um nicho + (às vezes) um termo de oferta ou domínio de página**.
- Em low ticket, incluir algumas buscas só pelo termo de formato, sem nicho ("guia visual", "fichas de consulta", "fórmulas prontas", "configurações prontas", "resumos ilustrados"), pra achar concepção nova em qualquer nicho (filtro de concepção).
- 8 a 15 buscas por mercado (até 20 quando o nicho é aberto), variando os três eixos.
- Busca sempre no idioma do país. Só a busca fica em espanhol; tudo que volta pro Rafael é traduzido.
- **Regra do `api` pra X1:** toda frase de busca na Biblioteca termina com `api`, uma vez, no fim, sem traduzir (`moldes para fieltro pdf api`). Direct sem `api`. "Os dois" = cada busca duas vezes.
- Médio e high ticket: trocar boa parte dos termos de formato e oferta pelos da seção 5.10 do arquivo.
- Data no radar: somar o termo da data às buscas.
- Registrar cada busca (termo exato, tradução, país, idioma, data, nº de resultados, inclusive "0 resultados").

## Etapa 3: mineração na Biblioteca de Anúncios

Ler `references/sinais-e-pontuacao.md` e `references/links-biblioteca.md`.

Pra cada busca: país do mercado, só anúncios ativos.

**Uma oferta por linha.** Quando uma página anuncia vários produtos, separar cada oferta (produto + destino) ANTES de contar anúncios, duplicação ou dias no ar e antes de dar nota. Anúncios de produtos irmãos nunca somam pro mesmo achado; o irmão vira outra linha (ou "produto irmão" no cartão). Abrir os anunciantes que parecem da faixa pedida e consultar todos os anúncios ativos da página (`view_all_page_id`) pra contar de verdade. Anotar por anunciante os campos listados em `sinais-e-pontuacao.md` (produto separado dos irmãos, ativos, duplicação, dias no ar mínimos, variações, páginas espelho, países e moedas, botão e destino, preço, formato, nicho, público, alcance quando houver, links).

Nenhum anunciante aparece em tabela, top 5, raio-x, comparável ou base sem o link da página na Biblioteca. Sem page_id: escrever "não consegui ver o page_id" e dar o link da busca que achou o anúncio.

Aplicar os descartes imediatos da faixa de ticket (estão em `sinais-e-pontuacao.md`).

Em cada busca, olhar também a lista ordenada pelos mais recentes: anunciante com poucos dias e o selo "baixo volume de impressões" é indício de oferta começando a rodar. Entra como **Observado** (o selo e a data) e nunca como prova de que vende.

## Etapa 4: sinais fora da Biblioteca

Pular se o Rafael marcou "só a Biblioteca". A Biblioteca mostra quem anuncia; o orgânico mostra se o público procura sozinho. Os dois juntos pesam muito mais que um.

- TikTok, Shorts, Reels: 6 a 12 buscas no idioma do mercado; vídeos dos últimos 60 dias com views pelo menos 10x os seguidores do perfil (régua da agência). Vários perfis estourando no mesmo tema = demanda.
- Comentários pedindo o material ("vende o PDF?", "¿cómo puedo adquirir?"): contar nos 3 a 6 vídeos mais vistos, guardar até 10 frases com link, traduzidas com "(tradução)".
- Google Trends (12 meses e 5 anos), autocomplete do Google, YouTube e TikTok, marketplaces de digital.
- Download com `yt-dlp` só se o Rafael pediu ou se a profundidade vai até a ficha, e só como referência interna.

Detalhes, campos a anotar e a tabela de sinais (fraco, bom, forte, e a régua de médio e high ticket) estão em `references/sinais-e-pontuacao.md`. A régua é heurística da agência, não fato do mercado: escrever assim no relatório.

## Etapa 5: validação, ranking e parada da escolha

Nota de 1 a 5 e checagens que tiram ponto: `references/sinais-e-pontuacao.md`.

Em low ticket, passar cada candidata pelos 7 testes do filtro de concepção. Oferta que reprova 3 ou mais perde ponto e entra com o motivo ("leitura pelo filtro de concepção: reprova em específico, fácil de começar e entrega"). Não descartar só por parecer "mais uma": julgar pela concepção. No top 5, cada linha pode levar a concepção no molde `necessidade + conteúdo organizado + forma de uso` quando couber.

Em todo achado separar com rótulo: **Observado**, **Alegação do anunciante**, **Leitura**, **Não consegui ver**. Sinal comercial não é venda: escrever "sinal" ou "indício", nunca "está vendendo X" ou "fatura Y".

Salvar o arquivo de mineração (formato em `references/formatos-de-saida.md`).

**Parada da escolha:** mostrar o top 5 curto e parar pro Rafael escolher a **oferta original**. Esta escolha é dele; a da modelagem vem depois e é outra. Se ele delegar ("pode escolher"), seguir com a #1, dizer qual foi e por quê numa linha e registrar com `--delegada --motivo`.

Formato da parada, tudo em português com o nome do produto traduzido, uma linha por achado (um produto por linha, nunca o anunciante inteiro somado):
`1. <anunciante>: <produto traduzido> (<mercado>, <canal>), <sinal principal, ex.: 35 ativos, mesmo título, 1,5 dia>, nota <n>. <link da Biblioteca> · destino: <link>`
No fim: "Qual eu destrincho?"

### Trava da oferta escolhida

Depois que o Rafael escolhe (ou manda um link), a oferta original fica travada:
- **Não minerar ofertas novas** nem trazer outras opções. Busca de apoio (comparáveis do mesmo motor, comentários) pode, sempre rotulada **comparável**, nunca como opção nova.
- **Achado lateral:** se a busca de apoio achar algo muito melhor, citar numa linha no fim da entrega, com link da Biblioteca, sem mudar o rumo.
- Trocar de referência depois só se o Rafael pedir: `python ferramentas/oferta.py escolha <id> referencia "<novo link>"` (a ferramenta marca raio-X e o que vem depois pra revisar).

## Etapa 6: cartão da referência escolhida

Assim que o Rafael escolher (número do top 5, link, texto da página, prints ou transcrição de X1):

1. Registrar a escolha: `python ferramentas/oferta.py escolha <id> referencia "<link da Biblioteca ou do destino>" --titulo "<produto traduzido> (<anunciante>)"` (com `--delegada --motivo "<por quê>"` se ele delegou).
2. Preencher `ofertas/<id>/01-referencia/referencia.md` (modelo em `ofertas/_modelo/01-referencia/`): identificação, **fontes** (Biblioteca da página, anúncio mais antigo ativo, busca que achou, destino, checkout público), **destino** (página ou WhatsApp, com link), **evidências só deste produto** (ativos, duplicação, dias no ar, variações, espelhos, orgânico, preço visto) com os rótulos Observado / Alegação do anunciante / Leitura / Não consegui ver, e o que o raio-X ainda precisa ver.
3. Material que o Rafael mandou (texto da página, prints, transcrição de X1) vai pra `ofertas/<id>/01-referencia/fontes/` sem edição. Se ele estiver mandando em partes, esperar ele dizer que terminou.
4. Destino WhatsApp (X1): entregar o caminho pra virar lead (ver `references/links-biblioteca.md`) e pedir que ele percorra os caminhos **sim**, **não/sem dinheiro** e **silêncio**. Quem conversa é ele.
5. `python ferramentas/oferta.py fase <id> referencia concluida --nota "<produto> escolhido"` e passar a bola: `python escritorio/evento.py minerador conversa "referência pronta pro raio-X" --para analista-de-oferta --oferta <id>`.

Daqui em diante a esteira segue conforme a profundidade (etapa 1): só a lista para aqui; "+ raio-X" vai até as 10 modelagens; "esteira completa" segue o `/nova-oferta`.

## Mensagem final no chat

Curta, em português: o top 5 (ou a referência gravada), onde salvou, o que não conseguiu ver e o que o Rafael precisa fazer (escolher a oferta original, abrir tal link no PC, entrar no funil X1 do concorrente). Se houver, a linha de "Achado lateral".

---

## Regras fixas (toda etapa)

1. **Nunca inventar** número de vendas, faturamento, prova social, depoimento, dado de público, tamanho de mercado ou promessa de saúde ou renda. Não verificado vira "não consegui ver". Alegação do anunciante leva "alegação, não verificada".
2. **Link da Biblioteca de todo anunciante citado**, sem exceção (página e, quando der, o anúncio).
3. **Sinal não é venda.** "Sinal", "indício", nunca "está vendendo" ou "fatura".
4. **Uma oferta por linha:** página com vários produtos é separada antes de contar ou recomendar.
5. **Não copiar** material do concorrente. Modelar a lógica, conteúdo próprio.
6. **Não comprar**, não preencher checkout, não iniciar conversa com concorrente ou lead.
7. **Tudo volta em português do Brasil** (nome do produto, promessa, gancho, comentário traduzidos, com "(tradução)"). Fica no original só o termo de busca (com tradução), o nome da página, links e palavras sem tradução boa. Moeda como está, com o valor aproximado em reais quando ajudar.
8. **Texto humanizado** nos nomes e resumos (`referencias/escrita-humanizada.md`).
9. **As duas escolhas são do Rafael e são separadas:** aqui ele escolhe a oferta original; a modelagem ele escolhe depois, entre as 10. Escolha delegada: fazer, registrar o motivo.
10. **Créditos pagos:** esta skill não gera imagem nem vídeo.
11. **Contas de anúncio:** "a definir pelo Rafael".
12. **Saúde, educação, técnico:** "precisa revisão profissional". **Religião e temas sensíveis:** nada sobre a fé ou característica pessoal do público.
13. **Repetição:** achado anterior só com "já minerado em <data>" e o que mudou.
14. **Falha de ferramenta:** registrar, seguir, listar no fim.
15. **Nicho de educação fora** (pedido do Rafael, 05/12/2026): não buscar nem listar oferta de escola, professor, gestor escolar, aluno, concurseiro, alfabetização, atividade pedagógica infantil ou planejamento escolar, mesmo com sinal forte. Só entra se ele pedir esse nicho na conversa. Material técnico de ofício (mecânico, eletricista, artesanato) continua valendo.

## Checklist final (rodar antes de entregar)

- [ ] Todo anunciante citado tem link da Biblioteca (página; anúncio quando der) e o destino.
- [ ] Uma linha por produto; irmãos separados; contagens só do produto.
- [ ] Toda frase entre aspas tem link de fonte.
- [ ] Observado, alegação, leitura e "não consegui ver" separados.
- [ ] Buscas usadas listadas, incluindo as de 0 resultado; buscas de X1 com `api` no fim.
- [ ] Mineração na faixa de ticket pedida.
- [ ] Top 5 com o porquê e a pergunta "Qual eu destrincho?".
- [ ] Depois da escolha: escolha registrada no `oferta.json`, cartão `01-referencia/referencia.md` preenchido, fontes salvas.
- [ ] Zero travessão e nenhum molde de IA.
