## Etapa 1: formulário de mineração

### Quando abrir

- Skill chamada sem texto nenhum (só o comando): abre o formulário.
- Com briefing parcial, mostre o resumo editável e ofereça usar os filtros ou ajustar. Se houver ordem explícita para buscar com os filtros informados, prossiga. Link específico já escolhido inicia o raio-X.

### Como abrir

1. Chamar `mcp__visualize__read_me` com o módulo `elicitation`, em silêncio (não narrar).
2. Escrever uma frase curta avisando que o formulário vem a seguir.
3. Chamar `mcp__visualize__show_widget` com o HTML abaixo exatamente como está (title `formulario_mineracao_ofertas`).
4. Parar e esperar. As respostas chegam numa mensagem que começa com "Detalhes da mineração". Usar como briefing, sem perguntar de novo o que veio.
5. Se vier "(Skipped the form...)", perguntar em texto, numa mensagem curta, país, nicho (ou "qualquer coisa boa"), canais e faixa de ticket.
6. Se `mcp__visualize__show_widget` não existir na sessão, siga `referencias/formularios.md` > 2: perguntas com botões (`AskUserQuestion`) ou, sem elas, o passo a passo em texto, sempre com todas as perguntas, opções e condições deste formulário, na mesma ordem, sem tirar nenhuma.

A ordem das perguntas segue a ordem em que a mineração decide: onde buscar, o que buscar, em que faixa de ticket, que sinal vale mais e até onde ir. Se o componente aceitar estilo inline nas pílulas, pode usar o acabamento das skills `criativos-white`/`criativos-black` (borda de 12px, ícone Tabler à esquerda, sombra leve). Perguntas e valores não mudam.

```html
<h2 class="sr-only">Formulário de mineração de ofertas: país, ponto de partida, nicho, formato, ticket, sinal procurado, fontes, profundidade, exclusões e observações.</h2>
<form class="elicit">
  <div class="elicit-header">
    <i class="ti ti-pick" style="font-size:20px" aria-hidden="true"></i>
    <span>Detalhes da mineração</span>
  </div>
  <div class="elicit-body">
    <div class="elicit-group">
      <label class="elicit-question">Quais canais pesquisar? Marque um ou mais. Mínimo de 10 ofertas por canal.</label>
      <div class="elicit-pills" data-name="canal" data-multi="true">
        <button type="button" class="elicit-pill" data-value="WhatsApp X1"><i class="ti ti-brand-whatsapp" aria-hidden="true"></i> WhatsApp X1 · 5+ anúncios</button>
        <button type="button" class="elicit-pill" data-value="TSL"><i class="ti ti-file-text" aria-hidden="true"></i> TSL · compra disponível · 10+ anúncios</button>
        <button type="button" class="elicit-pill" data-value="VSL"><i class="ti ti-player-play" aria-hidden="true"></i> VSL · assistir até liberar a compra · 10+ anúncios</button>
      </div>
      <small>Ofertas com pelo menos 3 dias no ar. Nota de 0 a 10. Vídeo de apoio em página de texto conta como TSL.</small>
    </div>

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
        <button type="button" class="elicit-pill" data-value="low ticket (até R$47 / MX$300)"><i class="ti ti-coins" aria-hidden="true"></i> Baixo: até R$47 ou MX$300</button>
        <button type="button" class="elicit-pill" data-value="Mid ticket (R$47 a R$497)"><i class="ti ti-stairs-up" aria-hidden="true"></i> Médio: R$47 a R$497</button>
        <button type="button" class="elicit-pill" data-value="high ticket (acima de R$497)"><i class="ti ti-diamond" aria-hidden="true"></i> Alto: acima de R$497</button>
        <button type="button" class="elicit-pill" data-value="Qualquer ticket"><i class="ti ti-wand" aria-hidden="true"></i> Qualquer um</button>
        <button type="button" class="elicit-pill" data-value="Outro" data-other><i class="ti ti-pencil" aria-hidden="true"></i> Outra faixa</button>
      </div>
      <input type="text" class="elicit-other" data-for="ticket" placeholder="Qual faixa? Ex.: R$997 a R$2.000, US$27" hidden>
    </div>

    <div class="elicit-group">
      <label class="elicit-question">Que sinal pesa mais pra você?</label>
      <div class="elicit-pills" data-name="sinal" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Novas subindo"><i class="ti ti-rocket" aria-hidden="true"></i> Novas subindo (3 a 14 dias, muita duplicação)</button>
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
        <button type="button" class="elicit-pill" data-value="Só a lista"><i class="ti ti-list-search" aria-hidden="true"></i> Só a lista de cada canal</button>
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

- **Canais de pesquisa.** Preserve cada escolha em `canais` no JSON. Normalize WhatsApp X1 para `x1`. “Todos” ou a antiga opção “Comparar página e WhatsApp” inclui `x1`, `tsl` e `vsl`. Se indicou só dois, mantenha os dois. Sem preferência e com ordem de prosseguir, pesquise os três. O canal da oferta própria é uma decisão separada. Siga `referencias/mineracao.md`.
- País e idioma são independentes. Pesquise termos no idioma do público e traduza o relatório para PT-BR. Para canal X1 ou comparação siga referencias/whatsapp.md.
- **Ponto de partida:**
  - Garimpo aberto: a matriz de `references/palavras-chave.md` só dá a partida; a maior parte vem da busca funda de `referencias/mineracao.md` (cauda longa, bola de neve, construtores sem nicho, exterior), com nichos fora da lista.
  - Nicho definido: todas as buscas giram em torno do nicho digitado, variando formato e termo de oferta.
  - Concorrente: o link dele já é a oferta escolhida. Pular a mineração ampla, montar o cartão da referência (etapa 6) e passar pro raio-X da agência.
  - Vizinho de oferta minha: ler a ficha da oferta (`ofertas/<id>/05-ficha/ficha.md`, ou `ofertas/<id>/ficha.md` em oferta antiga) e minerar públicos vizinhos, conteúdos próximos e datas seguintes do mesmo motor.
- **Formato:** filtra o top e orienta as buscas. "Qualquer um" = sem filtro.
- **Ticket:** define a faixa que a mineração procura. Preço da nova oferta só aparece depois, como preço sugerido nas modelagens. Mais de uma faixa marcada = uma tabela por faixa. A faixa muda palavras-chave, descartes, sinais, filtros da modelagem e o tipo de bônus e upsell:
  - low ticket: regras padrão. Oferta acima da faixa só entra se o motor couber recortado (ex.: 13 ebooks viram 1 volume).
  - Mid ticket: aceita curso curto, kit grande, comunidade barata, desafio pago, bundle. Destino costuma ser página com VSL ou checkout direto.
  - high ticket: aceita curso completo, mentoria, consultoria, imersão, comunidade cara e serviço. Destino costuma ser VSL longa, aula gratuita ou webinar. Não recortar a oferta pra caber em low ticket: modelar no mesmo patamar.
  - Qualquer ticket: não filtra por preço; anotar a faixa de cada achado na tabela.
- **Sinal:** decide a ordem do ranking. "As duas separadas" = tabela de novas subindo e tabela de consolidadas.
- **Orgânico:** quais fontes conferir na etapa 4. "Não, só a Biblioteca" pula a etapa 4 (a pesquisa de público é feita depois pelo GPS, sobre a modelagem escolhida).
- **Profundidade:** para exatamente onde o operador pediu.
  - Só a lista: para após os rankings completos por canal (e grava o cartão da referência se ele escolher).
  - Lista + raio-x: depois da escolha, segue a esteira da agência até a parada "Qual das 10 modelagens você escolhe?" (analista + gerador, `referencias/arquiteto-de-modelagem.md`).
  - Esteira completa: depois da escolha, segue o `/nova-oferta` inteiro.
- **Excluir:** filtro duro.
- **Mais alguma coisa:** ordem do operador pra este lote. Se bater numa regra fixa (nada inventado, sem promessa de renda ou saúde, sem copiar material), seguir a regra e avisar numa linha.

### Antes de começar o trabalho

Mostrar em 2 ou 3 linhas o que entendeu (países, nicho, ticket, canais, quantidade por canal, alcance do pedido) e começar na mesma resposta. Não esperar confirmação.

### Padrões quando o operador não disser

Use o mercado selecionado. Sem contexto, ofereça países e busca regional com resultados separados por país. Ticket: qualquer um (anotar a faixa de cada achado), a não ser que ele cite uma faixa ou um produto. Formato: qualquer um. Sinal: as duas, separadas. Orgânico: todas as fontes acessíveis. Profundidade: parar na escolha (etapa 5); depois que ele escolher, gravar a referência e seguir até as 10 modelagens.

---
