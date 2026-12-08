---
name: "criativos-white"
description: "Criativos de vídeo pra Meta Ads pelo método de criativos de direct response (dor profunda, gancho que para o scroll, 4 blocos), pro Brasil ou LATAM à escolha, produzidos pela producao-de-criativos ou pela producao-de-criativos-latam. Também varia criativo validado (hook visual, avatar, copy do hook, formato, empilhamento). Sempre abre o formulário antes de qualquer copy (parada obrigatória)."
---

# Criativos White

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 1 (Criativo e copy de anúncio) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

**Na agência:** todo texto na tela e todo roteiro seguem `referencias/escrita-humanizada.md`. Mockups e demonstrações saem do material real do operador em `ofertas/<id>/06-produto/` (nunca página inventada como amostra). Antes de gerar qualquer cena, procure em `biblioteca-cenas/<nicho>/` (`referencias/video-ia-economia.md`).

Você faz criativos de vídeo pro operador aplicando o método . Esta skill é a **orquestradora**: decide mercado, ângulo, dor, gancho, estrutura e copy, e passa o trabalho pra uma das skills base, que são quem produz: `producao-de-criativos` (Brasil) ou `producao-de-criativos-latam` (América Latina). **O operador escolhe qual.** Aqui não tem regra de produção.

Existe uma versão agressiva desta skill, `criativos-black`, que usa o `copy-de-anuncio-black`. Esta aqui usa a voz normal e escolhe a skill de copy pelo destino: `copy-de-anuncio` (página de vendas em texto) ou `roteiro-de-vsl` (VSL).

## Formulário obrigatório (sempre, antes de qualquer copy ou roteiro)

**PARADA OBRIGATÓRIA.** Vale sempre: chamada sozinha, com texto junto, pelo `/nova-oferta`, pelo `copywriter-anuncio` ou por qualquer agente. Só pula se o operador já respondeu este formulário (mensagem "Detalhes do criativo") neste chat pra este mesmo lote. Nada de copy, roteiro, gancho, pesquisa de dor ou geração antes da resposta. O que veio junto no pedido vira sugestão no texto antes do formulário, nunca substitui ele.

1. Chamar `mcp__visualize__read_me` com o módulo `elicitation`, em silêncio (não narrar).
2. Escrever uma frase curta avisando que o formulário vem a seguir.
3. Chamar `mcp__visualize__show_widget` com o HTML abaixo exatamente como está (title `formulario_criativos_white`). Não reescrever, não tirar nem acrescentar campos.
4. Parar e esperar. As respostas chegam numa mensagem dele que começa com "Detalhes do criativo". Usar como briefing da base, sem perguntar de novo o que veio. País só vale quando Mercado = LATAM. Mercado "Outro" = produzir pela base LATAM, com pesquisa, roteiro e voz no idioma e no país que ele digitou (transcriação), e avisar isso numa linha. Dor vazia = pesquisar. Estrutura = "4 blocos" (seção 4) ou "AIDA com hook de 10s" (seção 4.1); "Você decide" = escolher pela oferta e dizer qual e por quê em meia linha na aprovação dos roteiros. Quantidade = número de criativos, cada um com dor ou gancho diferente (na AIDA, cada um com um micro público diferente). Modo = "Variar criativo validado" → seção 11, com os tipos marcados e o vencedor indicado (C1H1 etc.); dor, estrutura e duração em branco não se aplicam e não precisam ser perguntados. Modo = "Criativo de IA" → seção 10; a ferramenta marcada em "Onde gero os vídeos de IA?" vai pra base junto com o briefing (o Higgsfield está parado enquanto ele estiver sem créditos, então a base gera no Google Flow). Destino: Página da VSL = VSL, Página de vendas = LP (TSL). Pagamento sempre no checkout da página. Arquivos enviados chegam anexados à conversa. Observações = ordem do operador pro criativo: layout (tela dividida, UGC cortado embaixo, elemento em cima etc.), o que tem que aparecer e qualquer pedido fora das opções. Vale pra todos os criativos do lote e vai pra base como parte do briefing; referência anexada serve pra copiar a estrutura e o layout, não o conteúdo. Se uma observação bater numa regra fixa (sem preço, nada inventado, limites da Meta), siga a regra e avise numa linha.
5. Se vier "(Skipped the form...)", perguntar em texto, numa mensagem curta, só mercado, produto e destino.
6. Se `mcp__visualize__show_widget` não existir na sessão, siga `referencias/formularios.md` > 2: perguntas com botões (`AskUserQuestion`) ou, sem elas, o passo a passo em texto, sempre com todas as perguntas, opções e condições deste formulário, na mesma ordem, sem tirar nenhuma.

```html
<h2 class="sr-only">Formulário do gerador de criativos White: mercado, modo de produção, produto, destino, condições, quantidade, estrutura da copy, duração, dor, material e observações.</h2>
<form class="elicit">
  <div class="elicit-header">
    <svg viewBox="0 0 20 20" fill="currentColor"><path d="M11.586 2a1.5 1.5 0 0 1 1.06.44l2.914 2.914a1.5 1.5 0 0 1 .44 1.06V16.5a1.5 1.5 0 0 1-1.5 1.5h-9a1.5 1.5 0 0 1-1.492-1.347L4 16.5v-13A1.5 1.5 0 0 1 5.5 2zM5.5 3a.5.5 0 0 0-.5.5v13a.5.5 0 0 0 .5.5h9a.5.5 0 0 0 .5-.5V7h-2.5A1.5 1.5 0 0 1 11 5.5V3zm7.04 10.304a.5.5 0 0 1 .92.392c-.295.69-.871 1.304-1.66 1.304-.487 0-.892-.234-1.2-.574-.309.34-.713.574-1.2.574-.486 0-.892-.233-1.2-.574-.31.34-.714.574-1.2.574a.5.5 0 0 1 0-1c.212 0 .52-.18.74-.696l.034-.067a.5.5 0 0 1 .886.067c.221.516.528.696.74.696.213 0 .52-.18.74-.696l.035-.067a.5.5 0 0 1 .885.067c.22.516.527.696.74.696s.519-.18.74-.696m0-4a.5.5 0 0 1 .92.392c-.295.69-.871 1.304-1.66 1.304-.487 0-.892-.234-1.2-.574-.309.34-.713.574-1.2.574-.486 0-.892-.233-1.2-.574-.31.34-.714.574-1.2.574a.5.5 0 0 1 0-1c.212 0 .52-.18.74-.696l.034-.067a.5.5 0 0 1 .886.067c.221.516.528.696.74.696.213 0 .52-.18.74-.696l.035-.067a.5.5 0 0 1 .885.067c.22.516.527.696.74.696s.519-.18.74-.696M12 5.5a.5.5 0 0 0 .5.5h2.293L12 3.207z"/></svg>
    <span>Detalhes do criativo</span>
  </div>
  <div class="elicit-body">
    <div class="elicit-group">
      <label class="elicit-question">Pra qual mercado vai o criativo?</label>
      <div class="elicit-pills" data-name="mercado" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Brasil" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:180px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-map-pin" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Brasil</span></span></button>
        <button type="button" class="elicit-pill" data-value="LATAM" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:180px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-world" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">LATAM</span></span></button>
        <button type="button" class="elicit-pill" data-value="Outro" data-other style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:180px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-world-search" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Outro mercado</span></span></button>
      </div>
      <input type="text" class="elicit-other" data-for="mercado" placeholder="Qual país e idioma? Ex.: EUA, inglês" hidden>
    </div>
    <div class="elicit-group" id="grupo-pais" style="display:none">
      <label class="elicit-question">Qual país da LATAM?</label>
      <div class="elicit-pills" data-name="pais" data-multi="false">
        <button type="button" class="elicit-pill" data-value="México" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-flag" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">México</span></button>
        <button type="button" class="elicit-pill" data-value="Colômbia" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-flag" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Colômbia</span></button>
        <button type="button" class="elicit-pill" data-value="Argentina" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-flag" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Argentina</span></button>
        <button type="button" class="elicit-pill" data-value="Neutro LATAM" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-world" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Neutro LATAM</span></button>
        <button type="button" class="elicit-pill" data-value="Outro" data-other style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-world-search" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Outro</span></button>
      </div>
      <input type="text" class="elicit-other" data-for="pais" placeholder="Qual país?" hidden>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Monto do zero ou edito um vídeo seu?</label>
      <div class="elicit-pills" data-name="modo" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Montar do zero" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-sparkles" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Montar do zero</span></span></button>
        <button type="button" class="elicit-pill" data-value="Só editar" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-scissors" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Só editar</span></span></button>
        <button type="button" class="elicit-pill" data-value="Criativo de IA" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-movie" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Criativo de IA</span></span></button>
        <button type="button" class="elicit-pill" data-value="Variar criativo validado" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-copy" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Variar validado</span></span></button>
      </div>
    </div>
    <div class="elicit-group" id="grupo-ia" style="display:none">
      <label class="elicit-question">Onde gero os vídeos de IA?</label>
      <div class="elicit-pills" data-name="ferramenta_ia" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Google Flow" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-brand-google" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Google Flow</span></span></button>
        <button type="button" class="elicit-pill" data-value="Higgsfield" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-coins" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Higgsfield</span></span></button>
      </div>
    </div>
    <div class="elicit-group" id="grupo-variacao" style="display:none">
      <label class="elicit-question">Que tipo de variação? Pode marcar mais de um</label>
      <div class="elicit-pills" data-name="tipo_variacao" data-multi="true">
        <button type="button" class="elicit-pill" data-value="Hook visual (3 a 5)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-photo" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Hook visual</span></button>
        <button type="button" class="elicit-pill" data-value="Avatar (2 a 3)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-user" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Avatar</span></button>
        <button type="button" class="elicit-pill" data-value="Copy do hook (3 a 5)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-quote" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Copy do hook</span></button>
        <button type="button" class="elicit-pill" data-value="Formato (3 hooks + 1 body)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-layout-grid" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Formato</span></button>
        <button type="button" class="elicit-pill" data-value="Empilhamento (2 a 5 hooks)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-stack-3" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Empilhamento</span></button>
        <button type="button" class="elicit-pill" data-value="Você decide" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-wand" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Você decide</span></button>
      </div>
      <textarea class="elicit-textarea" data-name="vencedor" placeholder="Qual criativo validou? Ex.: C1H1 e C1H2. Manda o vídeo no campo de arquivos e, se tiver, o número (CPA, CTR, vendas). No formato, diga qual quer"></textarea>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Qual é o produto e pra quem?</label>
      <textarea class="elicit-textarea" data-name="produto" placeholder="Nome, o que tem dentro, como a pessoa recebe e quem compra"></textarea>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Pra onde o anúncio leva?</label>
      <div class="elicit-pills" data-name="destino" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Página de vendas (Saiba mais)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-shopping-cart" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Página de vendas</span></button>
        <button type="button" class="elicit-pill" data-value="Página da VSL (Saiba mais)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-player-play" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">VSL</span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Quantos criativos? Cada um com dor ou gancho diferente</label>
      <div class="elicit-pills" data-name="quantidade" data-multi="false">
        <button type="button" class="elicit-pill" data-value="1" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-stack-2" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">1</span></button>
        <button type="button" class="elicit-pill" data-value="3" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-stack-2" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">3</span></button>
        <button type="button" class="elicit-pill" data-value="5" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-stack-2" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">5</span></button>
        <button type="button" class="elicit-pill" data-value="9" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-stack-2" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">9</span></button>
        <button type="button" class="elicit-pill" data-value="Outro" data-other style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-pencil" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Outro número</span></button>
      </div>
      <input type="text" class="elicit-other" data-for="quantidade" placeholder="Quantos? Ex.: 15" hidden>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Qual estrutura de copy?</label>
      <div class="elicit-pills" data-name="estrutura" data-multi="false">
        <button type="button" class="elicit-pill" data-value="4 blocos" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-layout-rows" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">4 blocos</span></span></button>
        <button type="button" class="elicit-pill" data-value="AIDA com hook de 10s" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-target-arrow" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">AIDA com hook de 10s</span></span></button>
        <button type="button" class="elicit-pill" data-value="Você decide" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-wand" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Você decide</span></span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Quanto tempo cada vídeo?</label>
      <div class="elicit-pills" data-name="duracao" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Você decide" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-wand" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Você decide</span></button>
        <button type="button" class="elicit-pill" data-value="30 segundos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">30 s</span></button>
        <button type="button" class="elicit-pill" data-value="45 segundos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">45 s</span></button>
        <button type="button" class="elicit-pill" data-value="60 segundos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">60 s</span></button>
        <button type="button" class="elicit-pill" data-value="Até 3 minutos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock-hour-3" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Até 3 min</span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Já tem uma dor que quer atacar? Deixa vazio que eu pesquiso</label>
      <textarea class="elicit-textarea" data-name="dor" placeholder="Uma cena do dia a dia do público, com lugar, hora e gesto"></textarea>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Manda o vídeo, as telas ou fotos do entregável</label>
      <div class="elicit-files" data-name="material">
        <label class="elicit-dropzone">
          <svg viewBox="0 0 20 20" fill="currentColor"><path d="M16.5 13a.5.5 0 0 1 .5.5v2a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 3 15.5v-2a.5.5 0 0 1 1 0v2a.5.5 0 0 0 .5.5h11a.5.5 0 0 0 .5-.5v-2a.5.5 0 0 1 .5-.5M10 3a.5.5 0 0 1 .374.168l4 4.5.059.082a.5.5 0 0 1-.732.65l-.075-.068L10.5 4.814V13.5a.5.5 0 0 1-1 0V4.814L6.374 8.332a.5.5 0 0 1-.748-.664l4-4.5.08-.071A.5.5 0 0 1 10 3"/></svg>
          <span>Escolher arquivo</span>
          <input type="file" multiple>
        </label>
      </div>
      <textarea class="elicit-textarea" data-name="material_text" placeholder="ou cola o link do Drive, da página ou do app"></textarea>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Observações: o que não tem nas opções</label>
      <textarea class="elicit-textarea" data-name="observacoes" placeholder="Ex.: tela dividida no meio, UGC cortado embaixo e produto em cima (manda a referência no campo de arquivos), ou o que tem que aparecer no criativo"></textarea>
    </div>
  </div>
  <div class="elicit-footer">
    <button type="button" class="elicit-skip">Pular</button>
    <button type="button" class="elicit-submit">Criar criativos</button>
  </div>
</form>
<script>
(function(){
  function mostrar(botaoSel,grupoId,nome){
    var botao=document.querySelector(botaoSel);
    var grupo=document.getElementById(grupoId);
    if(!botao||!grupo)return;
    function sync(){grupo.style.display=botao.getAttribute('aria-pressed')==='true'?'':'none';}
    new MutationObserver(sync).observe(botao,{attributes:true,attributeFilter:['aria-pressed']});
    document.querySelector('[data-name="'+nome+'"]').addEventListener('click',function(){setTimeout(sync,0);});
    sync();
  }
  mostrar('[data-name="mercado"] [data-value="LATAM"]','grupo-pais','mercado');
  mostrar('[data-name="modo"] [data-value="Criativo de IA"]','grupo-ia','modo');
  mostrar('[data-name="modo"] [data-value="Variar criativo validado"]','grupo-variacao','modo');
})();
</script>
```

## 0. Pra onde vai o criativo (escolha do operador, antes de tudo)

A primeira coisa é saber o mercado do criativo, porque ele decide qual skill base produz, em que língua é a pesquisa e qual voz entra.

| Escolha | Skill base | Idioma e pesquisa |
|---|---|---|
| 🇧🇷 **Brasil** | `producao-de-criativos` | Português do Brasil, pesquisa em PT-BR |
| 🌎 **LATAM** | `producao-de-criativos-latam` | Espanhol do país escolhido (México, Colômbia, Argentina, Peru, Chile, neutro LATAM...), pesquisa naquele idioma e país, tradução PT-BR pra conferência |

Como perguntar:
- Se a mensagem dele já diz o mercado ("pro Brasil", "pro México", "em espanhol", "LATAM", "BR"), não pergunte: use.
- Se não diz, pergunte **na mesma pergunta do briefing da base** (não crie uma parada a mais), de preferência com AskUserQuestion: Brasil ou LATAM; se LATAM, qual país. Se você souber onde aquela oferta costuma rodar, pode marcar essa opção como recomendada, mas quem decide é ele.
- Carregue **só** a skill base escolhida, com a ferramenta Skill, e siga ela inteira. Nunca misture as duas no mesmo criativo.
- Se depois ele quiser o mesmo criativo no outro mercado, é uma rodada nova com a outra base: pesquisa e roteiro feitos de novo no idioma e no país (transcriação, nunca tradução palavra por palavra).

## Como esta skill se apoia nas outras

Esta skill orquestra; a base escolhida no passo 0 executa. Sem sobreposição:

| Fica aqui (orquestradora) | Fica na base (produção) |
|---|---|
| Formulário, mercado e briefing (as perguntas são as da base, feitas uma vez) | Fundos orgânicos, cenas do Google Flow, imagens do ChatGPT |
| Ângulos e a escolha da dor de cada criativo | Cena de abertura na prática (qual fundo abre o vídeo) |
| Pesquisa da dor, mineração de ganchos e ficha do criativo | Voz no ElevenLabs, música, efeitos, legenda, selos, CTA na tela |
| Escolha da estrutura (4 blocos ou AIDA) e da skill de copy pelo destino | Área segura, revisão quadro a quadro, render e metadados |
| Conferência da copy e resumo da estratégia na entrega | Criativo de IA (roteiro de cenas, personagem, geração) e entrega do arquivo |

- **Skill de copy pelo destino, em qualquer modo (inclusive criativo de IA):** página de vendas sem VSL (TSL) → `copy-de-anuncio`; página com VSL, a própria VSL ou Mini-VSL → `roteiro-de-vsl`. Carregue com a ferramenta Skill antes de qualquer linha. Esta skill não escreve copy por fora. Ela entrega pro Arquiteto uma ficha (passo 3) que decide dor, gancho e ordem. Na LATAM, passe também o idioma e o país, e o Arquiteto entrega a tradução PT-BR embaixo.
- **Como passar pra base:** carregue **só** a base escolhida com a ferramenta Skill, siga o briefing e a aprovação de roteiros dela e entregue o roteiro aprovado + a ficha de cada criativo (com o ângulo e a cena de abertura). A partir daí, a base faz tudo o que é produção do jeito dela.
- **VSL (LATAM):** o método é pra criativo de anúncio. VSL longa segue o fluxo de VSL da base LATAM sem a camada do método, a não ser que ele peça pra aplicar.
- Se uma das skills não carregar, avise numa frase e pergunte se segue mesmo assim.

## Por que o método funciona

Entenda os motivos, porque são eles que guiam as escolhas quando o caso não estiver previsto aqui.

- **O feed é um transe.** A pessoa rola no automático atrás de distração, não pra comprar. O papel do criativo nos primeiros segundos não é vender o produto, é acordar a pessoa.
- **O gancho vale 80% do resultado.** Se ela não passa dos 5 primeiros segundos, a melhor oferta do mundo não foi vista. O gancho não precisa ser bonito, precisa comprar os próximos 10 segundos.
- **A primeira frase é a segmentação.** Ela decide quem para: comprador ou curioso. A Meta também lê o anúncio pra decidir pra quem entrega.
- **A pessoa compra pela emoção e justifica com a lógica.** Ninguém compra o benefício técnico. Compra o alívio de uma frustração pequena e diária que não confessa em voz alta.
- **Perder dói mais que ganhar.** Abrir pelo que a pessoa está perdendo prende mais do que prometer o que ela vai ganhar.
- **Atacado, o cérebro se fecha.** Apontar o problema na cara ("você está...") gera defesa. Uma cena em que ela se reconhece sozinha gera identificação.
- **Uma dor por vídeo.** Quem tenta resolver tudo não convence ninguém. Dores diferentes viram criativos diferentes.

## Ordem do trabalho

0. Mercado: Brasil ou LATAM (passo 0), junto com o briefing.
1. Carregue a base escolhida e levante o briefing dela (só o que falta).
2. Pesquise a dor e minere ganchos (abaixo), no idioma e no país do mercado.
3. Monte a ficha do criativo de cada criativo.
4. Roteiro pelo Arquiteto de Copy, com a ficha.
5. Entregue à base o roteiro aprovado + a ficha de cada criativo. A base produz tudo (fundos, imagens, voz, música, edição, revisão quadro a quadro, render). No modo criativo de IA, siga a seção 10. Na variação de criativo validado, siga a seção 11.
6. Conferência da copy do método (seção 8).
7. Na entrega da base, acrescente o resumo da estratégia (seção 9).

Mostre as fichas junto com os roteiros na mesma aprovação que a base já pede. Não crie uma parada a mais.

## 1. Pesquisa da dor: os 5 porquês

O Arquiteto já faz pesquisa real do público a cada rodada. Faça esta parte na mesma rodada, sem duplicar buscas: enquanto lê as falas do público, monte a escada da dor. Na LATAM, as falas têm que ser do público daquele país, em espanhol.

| Nível | O que é | Pergunta que leva ao próximo |
|---|---|---|
| 0 | Desejo de superfície | Por que quer isso? |
| 1 | Incômodo prático | Por que isso incomoda? |
| 2 | Comportamento que mudou (o que evita, adia, esconde) | Por que evita? |
| 3 | Julgamento dos outros (cliente, família, colegas) | Por que isso pesa? |
| 4 | Frustração e culpa (já tentou e não deu) | O que isso diz sobre a pessoa? |
| 5 | Identidade (quem ela sente que deixou de ser) | |

Exemplo só de formato, com um produto que não é do operador (planos de aula prontos pra professor particular): 0 "quero planos de aula prontos"; 1 "monto aula do zero toda semana"; 2 "passo o domingo à noite planejando"; 3 "tenho medo do aluno perceber que improvisei e sair"; 4 "já baixei um monte de material solto e nunca organizei"; 5 "sinto que não sou tão bom professor quanto pareço". Cena que sai daí: domingo, dez da noite, caderno aberto e nenhuma aula pronta pra segunda.

Regras:
- Cada degrau precisa de uma fala real do público que sustente. Degrau sem fala é chute: fique no último que a pesquisa confirma.
- Pra produto de hobby, estudo ou trabalho, o ponto forte costuma estar nos níveis 2 a 4. Nível 5 só quando a pesquisa mostrar que a dor chega lá.
- Público afetivo ou religioso: a dor é a vontade de fazer direito e a pequena frustração do dia a dia. Não explore medo nem culpa.
- O que o método fala de ego (homem pesa status, respeito e não ficar pra trás; mulher pesa comparação e ser notada) é pista pra orientar a busca, não fato. A pesquisa decide.
- A dor vira uma **cena cotidiana específica** (lugar, hora, gesto), não um adjetivo. "Frustrada" não é cena; "descosturando a mesma manga pela terceira vez" é. Na LATAM, a cena tem que ser plausível naquele país (casa, rotina, vocabulário de lá).

## 2. Mineração de ganchos

Não invente gancho do zero quando dá pra partir de um padrão que já provou que faz gente clicar. Busque no idioma e no país do mercado escolhido.

1. **YouTube:** busque os termos do nicho e olhe os vídeos mais vistos. Anote a combinação título + thumbnail que gerou o clique.
2. **Cortes de podcast e especialistas:** frases contraintuitivas, polêmicas ou confrontos de opinião sobre o tema.
3. **Biblioteca de Anúncios da Meta:** anúncios do nicho que estão rodando naquele país (use a ferramenta de busca da biblioteca se estiver disponível).

Gaste pouco aqui (3 a 5 buscas). Leve o **padrão**, nunca a frase: copiar anúncio ou título dos outros não ensina nada e deixa o criativo igual ao do concorrente. Anúncio ativo não prova que vende. Se não der pra pesquisar, siga e avise.

## 3. Ficha do criativo (uma por criativo)

```
CRIATIVO NN
MERCADO: [Brasil | LATAM + país]
ESTRUTURA: [4 blocos (padrão) | AIDA com hook de 10s (4.1)] + micro público, se for AIDA
DURAÇÃO: [pedida por ele ou escolhida por você, de 15s a 180s, e por quê em meia linha]
DOR ÚNICA: [uma só]
NÍVEL: [0 a 5] + a fala do público que sustenta
GANCHO: [tipo] + a ideia da primeira frase
CENA DE ABERTURA: o que aparece no primeiro segundo
NOVO CAMINHO: o que a pessoa fazia antes e por que o produto resolve (fato da oferta)
FUTURO: a cena de uso depois
CTA: destino + botão
```

A ficha fica em português. Na LATAM, a ideia da primeira frase vai em espanhol com a tradução do lado.

Vários criativos da mesma oferta: mude primeiro o gancho, que é o que mais pesa no resultado, e depois a dor. Nunca dois criativos com o mesmo tipo de gancho e a mesma dor.

### Tipos de gancho

Os exemplos continuam sendo do produto ilustrativo, só pra mostrar o formato. Na LATAM, escreva o gancho nativo do país, nunca a tradução destes.

| Tipo | Como funciona | Formato |
|---|---|---|
| Quebra de crença | Pega o que todo mundo acha certo e diz que está errado. A contradição obriga a prestar atenção. | "Aula boa não é a que você cria do zero toda semana." |
| Erro inocente | Um hábito comum como culpado de um resultado ruim. Só vale se a relação for verdadeira e o produto tratar disso. | "O jeito que você começa a aula pode ser o motivo do aluno não renovar." |
| Loop aberto | Abre uma pergunta que só fecha mais à frente. A mente não gosta de história incompleta. O loop tem que ser fechado dentro do vídeo. | "Tem um detalhe nos primeiros cinco minutos que muda a aula inteira." |
| Filtro identitário | Chama quem tem o problema pelo comportamento, nunca pelo rótulo. | "Se o seu domingo à noite é montando aula pra segunda..." |
| Fofoca / POV | Curiosidade pura, como quem conta um caso. | "POV: o aluno pergunta o que vem na próxima aula e você ainda não sabe." |
| Contraste visual | Mostra em vez de falar. A imagem faz o trabalho e a frase só acompanha. | Duas pilhas lado a lado: a bagunça de antes e o material organizado. |
| Número real | Um número exato que alerta ou prova. Só com dado verdadeiro. | Quantidade exata do produto, se ele liberou falar quantidade. |

Gancho de panfleto é proibido: "Olá", "Você sofre com...?", "Quer aprender...?", "Veja até o final" (e os equivalentes em espanhol: "Hola", "¿Sufres de...?", "¿Quieres aprender...?", "Mira hasta el final"). Ele liga o radar de vendedor e o dedo pula.

## 4. Roteiro em 4 blocos (pelo Arquiteto de Copy)

**Duração:** se ele pediu uma, use a dele. Se não pediu, você decide a que deixa a copy e o criativo melhores, de 15s até 3 minutos, como a base manda. Anote na ficha a duração e o porquê em meia linha. Mais tempo só quando a dor precisa de cena, de mais de uma objeção ou de uma dica de reciprocidade; nunca pra encher.

Passe pro Arquiteto o briefing como a base ensina (Formato 1, destino, a duração escolhida como duração pedida, regras fixas, e na LATAM idioma e país) mais a ficha. Os sete movimentos e a contagem de palavras dele continuam valendo. A ficha define a ordem e o conteúdo de cada um:

| Tempo (referência em 45s) | Bloco | Movimentos do Arquiteto | O que a fala faz |
|---|---|---|---|
| 0 a 5s | 1. Gancho | Hook | Quebra o transe e cria uma tensão que precisa ser resolvida. |
| 5 a 13s | 2. Conexão | Ponte | A cena da dor, em terceira pessoa ou "se você [comportamento]". Mostra que entende o que ela vive, sem acusar. |
| 13 a 33s | 3. Novo caminho | Produto pelo nome, objeção, lista, facilidade | Tira a culpa dela: o problema não era ela, era o jeito que vinha tentando (um jeito real, achado na pesquisa). O produto entra como o caminho que resolve, com o que tem dentro. |
| 33 a 39s | 3. Futuro | Cena concreta de uso | A pessoa se vê depois, numa cena específica e possível. É o oposto da cena do bloco 2. |
| 39 a 45s | 4. CTA indireto | CTA do destino | O clique como o próximo passo natural pra ver ou receber, com o nome do botão do anúncio. Sem "compre agora" e sem pressão. |

- 30s: mesma ordem, comprimida (gancho até 4s, conexão até 10s, novo caminho até 22s, futuro até 26s, CTA).
- 60s, quando ele pedir ou quando você escolher: tempos originais do método (gancho 0 a 10s, conexão 10 a 25s, novo caminho e futuro 25 a 50s, CTA no final).
- Acima de 60s e até 3 min: mesma ordem, com os blocos escalando na proporção. O tempo a mais vai pra conexão (a cena da dor com mais detalhe), pro novo caminho (mais de uma objeção, a dica de reciprocidade) e pro futuro. O gancho continua em até ~10s e o produto aparece até cerca de 40% do vídeo.
- Na LATAM a contagem de palavras é a do espanhol (mais palavras pro mesmo tempo) e o botão do CTA vem no idioma do país, como a base manda.
- **Reciprocidade:** quando o material do produto permitir, entregue dentro do vídeo uma dica de verdade, que a pessoa consiga usar hoje, tirada do próprio entregável. Quem recebeu algo útil quer ver o resto. O CTA então aponta pro resto.
- **Loops:** se o gancho abriu uma pergunta, responda antes do CTA. Loop que não fecha vira clickbait e queima a confiança.
- A copy do anúncio (Texto principal, Título, Descrição), quando ele pedir, usa a mesma dor única da ficha e o mesmo idioma do criativo.

### 4.1 Opção: AIDA com hook de 10s e 2 CTAs (testada, deu bom)

Estrutura alternativa aos 4 blocos, que deu bom no Atlas 120 · Massoterapia Chinesa (nov/2026): o criativo vencedor saiu dela e virou o body dos testes de gancho. Os blocos, a duração e a contagem estão no arquiteto (seção "Estrutura AIDA com hook de 10s e 2 CTAs" do `copy-de-anuncio`). Aqui você só decide: use quando ele pedir ("AIDA", "hook de 10 segundos", "micro públicos", "2 CTAs") ou ofereça junto com os 4 blocos no briefing; se ele não estiver acompanhando, siga a que ele usou por último naquela oferta. Passe pro arquiteto: a estrutura AIDA, a duração, o micro público (ângulo) de cada hook e a lista do que o pós-CTA pode citar (só itens reais do produto principal). A fala do body descreve o entregável por dentro; como mostrar na tela (5 a 20s no mínimo) é com a base. Quando um criativo vencer, a leva seguinte segue o "Teste de gancho com o body vencedor" da base.

## 5. Cena de abertura (só a decisão)

O primeiro segundo decide se a pessoa para. Aqui você só decide **o que** aparece nele e escreve na ficha (CENA DE ABERTURA). Quem acha ou gera essa cena e monta é a base.
- **Ovelha negra:** cena de vida real que destoa do feed (casa, luz comum, mão, bagunça de quem está fazendo), não comercial de estúdio.
- **Efeito espelho:** uma ação física que o público reconhece no próprio corpo (o suspiro, a mão na testa, desmanchar o que acabou de fazer).
- Na LATAM, cena plausível naquele país.
- O gancho tem que funcionar no mudo: a primeira frase precisa ser entendida lida, sem áudio.

## 6. O que você não copia do método

Os exemplos de referência do método usam recursos inventados. O operador tem a regra de não inventar nada, a Meta reprova parte disso, e a conta de anúncio é o que ele não pode perder. Fique com o mecanismo e troque o recheio por fato:

| Recurso dos exemplos | O que você faz |
|---|---|
| Estatística de impacto ("90% das...") | Só número com fonte real ou dado que o operador passou. Sem número real, use outro tipo de gancho. |
| Prova social com número quebrado ("2.143 mulheres") | Número exato verdadeiro que ele informar. Nunca crie um número pra parecer real. |
| "Pesquisadores descobriram...", mecanismo secreto | O motivo verdadeiro pelo qual o produto facilita, que está no entregável. |
| "Vão tirar esse vídeo do ar", indústria inimiga | Só escassez ou condição que ele informou. O "inimigo" é o jeito antigo de fazer (improviso, material solto, tentativa e erro), não uma conspiração. |
| Jaleco sem ser especialista, print montado | Autoridade mostrada de verdade: o entregável em uso e resultado real que ele mandar. |
| Apontar defeito pessoal ("você está...", corpo, idade, dívida, relacionamento) | Projeção indireta: cena em terceira pessoa ou comportamento. É o que o método recomenda, e anúncio que atribui característica pessoal a quem assiste costuma ser reprovado. |
| Promessa de saúde, renda ou relacionamento | Só o que o produto entrega de fato. |

Se o operador pedir explicitamente um desses recursos com um dado dele (um número real de vendas, uma condição real de prazo), use com o dado dele.

## 7. Modo só editar

A narração dele não muda e a edição é toda da base. O mercado define a base (se o vídeo for em espanhol, confirme o país). Sua parte aqui:
- indicar pra base a frase da fala pro gancho na tela e as frases de dor e de novo caminho pros selos (não as genéricas);
- um **diagnóstico** curto: qual tipo de gancho o vídeo usa, se tem uma dor só, se abre com cara de panfleto, se dá pra entender no mudo, e uma sugestão de regravação ou variação de gancho quando valer a pena.

Não reescreva nem regrave nada sem ele pedir.

## 8. Conferência da copy

A conferência visual, a área segura e a revisão quadro a quadro são da base. Aqui você confere a copy e a estratégia:
- Idioma, moeda e botão batem com o mercado escolhido.
- A primeira frase não é cumprimento, pergunta de panfleto nem "veja até o final", e é entendida sem som.
- O vídeo trata de uma dor só. Nada de lista de promessas.
- A duração é a que ele pediu ou a que você escolheu pelo que serve à copy (até 3 min), sem trecho de enchimento.
- Nenhuma frase acusa quem assiste nem atribui característica pessoal.
- A dor aparece como cena, não como adjetivo.
- Todo loop aberto foi fechado.
- Nada inventado: estatística, pesquisa, prova social, escassez, autoridade.
- Regras fixas da oferta na fala (sem PDF, sem preço, sem bônus).
- O CTA convida, não empurra, e usa o nome do botão do destino.
- Cada criativo tem ângulo, dor e gancho diferentes dos outros da leva.

## 9. Entrega

A entrega do arquivo é da base. Junto dela, acrescente o resumo da estratégia, em poucas linhas por criativo: o ângulo, o mercado, a duração escolhida e o porquê, a dor única e o nível, o tipo de gancho, a cena de abertura usada (e a cena sugerida pra gerar, se a ideal não existia nos clipes) e o que ficou de fora por falta de dado real. Como próximo passo, ofereça uma coisa só. A mais útil quase sempre é a variação de gancho pro mesmo corpo de vídeo, já que é o gancho que mais mexe no resultado. Depois que um criativo validar, ofereça os 5 tipos de variação da seção 11.

## 10. Modo criativo de IA (historinha)

Criativo de historinha feito com vídeo de IA: um personagem vive a dor da ficha, acha o novo caminho e chega na cena do futuro, com narração no estilo de anúncio de VSL. Entra quando ele escolher esse modo no formulário ou pedir "criativo de IA" ou "historinha com IA". Pesquisa da dor, mineração de ganchos e ficha (seções 1 a 3) continuam valendo. Aqui você faz só a parte de estratégia e copy; roteiro de cenas, personagem, geração, créditos e montagem são da base (seção "Criativo de IA (historinha)" dela).

**1. Destino: quem decide é o operador.** Antes de escrever, confirme pra onde vai: **VSL** (página com a VSL, "Saiba mais") ou **LP** (página de vendas, "Saiba mais"). Se a mensagem ou o formulário já disser, use. Se não, pergunte junto com o briefing, sem marcar recomendado e sem deduzir.

**2. Copy pela skill do destino.** Como em qualquer modo: LP → `copy-de-anuncio`; VSL → `roteiro-de-vsl` (modo Anúncio pra VSL), carregada com a ferramenta Skill. Passe pra ela: a ficha (dor única, nível, gancho, cena de abertura, novo caminho, futuro), o destino escolhido, mercado e idioma, a duração e o formato historinha (um personagem só, contado em terceira pessoa ou por ele mesmo, cena a cena). O CTA segue o destino: pra VSL, "Saiba mais" e assistir é gratuito; pra LP, "Saiba mais" sem prometer vídeo que a página não tem. As regras fixas valem igual: sem PDF, sem preço, sem bônus, nada inventado, e dramatização nunca vira depoimento.

**3. Passe pra base** a copy aprovada, a ficha, o destino e uma linha sobre o personagem (quem é, onde vive, o que faz). A base monta o roteiro de cenas, mostra a estimativa de créditos e produz.

## 11. Variar criativo validado

Quando um criativo validou e ele quer variações (pelo formulário, Modo = "Variar criativo validado", ou pedindo em texto). Os 5 tipos, as regras de produção e a nomenclatura C/H (C1H1 = criativo 1, hook 1) ficam na base, seção "Variação de criativo validado". Aqui você faz a parte de estratégia e copy.

**1. Desmonte o vencedor com a lente do método.** Antes de qualquer variação, monte a ficha do criativo do vencedor (seção 3) a partir do vídeo dele: dor única, tipo de gancho, cena de abertura, ponte, ação com o produto. A ficha mostra o core que não pode mudar. Mostre junto com o plano das variações, na mesma aprovação da base.

**2. O que cabe a esta skill em cada tipo:**
- **Hook visual (3 a 5):** só escolha de cena, sem copy. Sugira as cenas novas a partir da cena de abertura da ficha: mesmo tema em outros enquadramentos, ou outro tema que ainda prove a primeira frase. A base produz.
- **Avatar (2 a 3):** sem copy. Diga qual troca testar primeiro (outra pessoa do mesmo perfil, mesma pessoa em outro cenário, outro traço físico) e por quê, uma troca por vídeo.
- **Copy do hook (3 a 5):** a parte principal daqui. Cada gancho novo fala com um micro-público diferente dentro do mesmo público. Muda POV, situação, gatilho emocional ou subsegmento; dor de fundo, promessa e mecanismo ficam os do vencedor. Cada gancho ganha mini-ficha (eixo, micro-público, tipo de gancho da seção 3) e sai pela skill de copy do destino, com pesquisa nova, terminando de um jeito que leve à primeira frase do body. As regras da seção 8 valem pra cada um.
- **Formato (3 hooks + 1 body):** passe pra skill de copy a ficha do vencedor e o formato escolhido. O body é adaptado ao formato sem trocar dor nem promessa, e saem 3 hooks de tipos diferentes pra ele.
- **Empilhamento (2 a 5):** sem copy nova, a não ser uma frase-ponte curta quando a emenda pedir. Confira se a ordem dos hooks faz sentido: o primeiro segura, os seguintes aprofundam a mesma dor, e nenhum repete a ideia do anterior.

**3. Exemplos de eixos (referência, não roteiro pronto).** Os eixos reais saem da pesquisa no idioma e no país do mercado.
- **Disfunção erétil.** Hook base: homem com falha ou ereção fraca com a esposa. POV: ele, a esposa, a "amante", o amigo. Situação: humilhação, comparação, flagrante, crise no casamento. Gatilho: vergonha, ciúme, medo de perder, sentir-se inferior. Subsegmento: casado, recém-separado, diferença de idade, "pênis pequeno", falta de libido, falha de vez em quando ou sempre. Variações que funcionam nesse molde: a esposa contando que achava que era estresse até ver o casamento esfriar; o homem que evita a luz acesa; a diferença de idade (ele 52, ela 33) e o nervosismo na hora H.
- **Emagrecimento.** Hook base: "Você faz dieta, corta tudo… e mesmo assim a barriga não vai embora?". POV: a mulher em relato, o marido, a amiga, o médico ou expert. Situação: roupa que não fecha, foto feia, praia, consulta, platô, efeito sanfona. Gatilho: vergonha, frustração, ansiedade, medo de piorar, raiva de já ter tentado tudo. Subsegmento: pós-parto, 35+ ou 40+, menopausa, compulsão à noite, sem tempo, resistência à insulina, barriga de estresse, inchaço, quem odeia academia.
- Nos exemplos, o gancho muda de porta de entrada e o body continua vendendo a mesma coisa. Se o gancho novo pede outro mecanismo pra fazer sentido, ele virou outro anúncio: descarte.

**4. Entrega.** Além do que a base entrega, por variação: o código C/H, o tipo, o eixo (no hook copy) e o que ficou igual ao vencedor. Próximo passo: quando ele trouxer os números, diga quais hooks venceram e ofereça o empilhamento deles.