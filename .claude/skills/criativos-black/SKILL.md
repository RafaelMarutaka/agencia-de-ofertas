---
name: "criativos-black"
description: "Criativos na versão BLACK: método com copy agressiva do copy-de-anuncio-black, pro Brasil ou LATAM à escolha, produzidos pela producao-de-criativos ou pela producao-de-criativos-latam. Também varia criativo validado (hook visual, avatar, copy do hook, formato, empilhamento). Use quando pedir criativo black ou mais agressivo. Sempre abre o formulário antes de qualquer copy (parada obrigatória)."
---

# Gerador de Criativos Black o método

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 1 (Criativo e copy de anúncio) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

**Na agência:** todo texto na tela e todo roteiro seguem `referencias/escrita-humanizada.md`. Mockups e demonstrações saem do material real do operador em `ofertas/<id>/06-produto/` (nunca página inventada como amostra). Antes de gerar qualquer cena, procure em `biblioteca-cenas/<nicho>/` (`referencias/video-ia-economia.md`).

É a `criativos-white` com a copy trocada pela `copy-de-anuncio-black`. O método continua decidindo **qual dor, qual gancho, qual cena de abertura e em que ordem**. O que muda é a voz: em vez de acolher e tirar a culpa, a fala **confronta o hábito** de quem assiste, mostra o custo de continuar igual e segura a pressão até o CTA. Esta skill é a **orquestradora**: decide mercado, ângulo, dor, gancho, estrutura e copy, e passa o trabalho pra uma das skills base, que são quem produz (o operador escolhe qual). Aqui não tem regra de produção.

Black aqui é muito agressivo de propósito, não um white mais duro: golpe direto em segunda pessoa na dor, ataque sem dó ao inimigo em comum (curso tradicional, teoria inútil, jeito antigo) e o produto sempre como o único atalho prático pro resultado já no próximo uso, com fricção antes do CTA e sem consolo. Sem amaciar por medo de perder conversão ou de reprovação na Meta. O limite é xingar o lead e mentir sobre o produto.

## Formulário obrigatório (sempre, antes de qualquer copy ou roteiro)

**PARADA OBRIGATÓRIA.** Vale sempre: chamada sozinha, com texto junto, pelo `/nova-oferta`, pelo `copywriter-anuncio` ou por qualquer agente. Só pula se o operador já respondeu este formulário (mensagem "Detalhes do criativo") neste chat pra este mesmo lote. Nada de copy, roteiro, gancho, pesquisa de dor ou geração antes da resposta. O que veio junto no pedido vira sugestão no texto antes do formulário, nunca substitui ele.

1. Chamar `mcp__visualize__read_me` com o módulo `elicitation`, em silêncio (não narrar).
2. Escrever uma frase curta avisando que o formulário vem a seguir.
3. Chamar `mcp__visualize__show_widget` com o HTML abaixo exatamente como está (title `formulario_criativos_black`). Não reescrever, não tirar nem acrescentar campos.
4. Parar e esperar. As respostas chegam numa mensagem dele que começa com "Detalhes do criativo". Usar como briefing da base, sem perguntar de novo o que veio. País só vale quando Mercado = LATAM. Mercado "Outro" = produzir pela base LATAM, com pesquisa, roteiro e voz no idioma e no país que ele digitou (transcriação), e avisar isso numa linha. Dor vazia = pesquisar. Estrutura = "4 blocos BLACK" (seção 4) ou "AIDA com hook de 10s" (seção 4.1); "Você decide" = escolher pela oferta e dizer qual e por quê em meia linha na aprovação dos roteiros. Quantidade = número de criativos, cada um com dor ou gancho diferente (na AIDA, cada um com um micro público diferente). Modo = "Variar criativo validado" → seção 11, com os tipos marcados e o vencedor indicado (C1H1 etc.); dor, estrutura e duração em branco não se aplicam e não precisam ser perguntados. Modo = "Criativo de IA" → seção 10; a ferramenta marcada em "Onde gero os vídeos de IA?" vai pra base junto com o briefing (o Higgsfield está parado enquanto ele estiver sem créditos, então a base gera no Google Flow). Destino: Página da VSL = VSL, Página de vendas = LP (TSL). Pagamento sempre no checkout da página. Arquivos enviados chegam anexados à conversa. Observações = ordem do operador pro criativo: layout (tela dividida, UGC cortado embaixo, elemento em cima etc.), o que tem que aparecer e qualquer pedido fora das opções. Vale pra todos os criativos do lote e vai pra base como parte do briefing; referência anexada serve pra copiar a estrutura e o layout, não o conteúdo. Se uma observação bater numa regra fixa (sem preço, nada inventado, limites da Meta), siga a regra e avise numa linha.
5. Se vier "(Skipped the form...)", perguntar em texto, numa mensagem curta, só mercado, produto e destino.
6. Se `mcp__visualize__show_widget` não existir na sessão, siga `referencias/formularios.md` > 2: perguntas com botões (`AskUserQuestion`) ou, sem elas, o passo a passo em texto, sempre com todas as perguntas, opções e condições deste formulário, na mesma ordem, sem tirar nenhuma.

```html
<h2 class="sr-only">Formulário do gerador de criativos Black: mercado, modo de produção, produto, destino, condições, quantidade, estrutura da copy, duração, dor, material e observações.</h2>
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
        <button type="button" class="elicit-pill" data-value="4 blocos BLACK" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-layout-rows" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">4 blocos BLACK</span></span></button>
        <button type="button" class="elicit-pill" data-value="AIDA com hook de 10s" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-target-arrow" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">AIDA com hook de 10s</span></span></button>
        <button type="button" class="elicit-pill" data-value="Você decide" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-wand" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Você decide</span></span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Quanto tempo cada vídeo? No black é sempre acima de 30 s</label>
      <div class="elicit-pills" data-name="duracao" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Você decide" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-wand" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Você decide</span></button>
        <button type="button" class="elicit-pill" data-value="45 segundos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">45 s</span></button>
        <button type="button" class="elicit-pill" data-value="60 segundos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">60 s</span></button>
        <button type="button" class="elicit-pill" data-value="90 segundos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">90 s</span></button>
        <button type="button" class="elicit-pill" data-value="Até 3 minutos" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-clock-hour-3" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Até 3 min</span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Já tem um hábito ou dor que quer confrontar? Deixa vazio que eu pesquiso</label>
      <textarea class="elicit-textarea" data-name="dor" placeholder="O que o público faz no automático, com lugar, hora e gesto"></textarea>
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
    <button type="button" class="elicit-submit">Criar criativos black</button>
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

| Escolha | Skill base | Idioma e pesquisa |
|---|---|---|
| 🇧🇷 **Brasil** | `producao-de-criativos` | Português do Brasil, pesquisa em PT-BR |
| 🌎 **LATAM** | `producao-de-criativos-latam` | Espanhol do país escolhido (México, Colômbia, Argentina, Peru, Chile, neutro LATAM...), pesquisa naquele idioma e país, tradução PT-BR pra conferência |

- Se a mensagem dele já diz o mercado, não pergunte: use.
- Se não diz, pergunte **na mesma pergunta do briefing da base** (sem parada extra), de preferência com AskUserQuestion: Brasil ou LATAM; se LATAM, qual país. Pode marcar como recomendado o mercado onde a oferta costuma rodar, mas quem decide é ele.
- Carregue **só** a base escolhida, com a ferramenta Skill, e siga ela inteira. Nunca misture as duas.
- Mesmo criativo pro outro mercado = rodada nova com a outra base, pesquisa e roteiro refeitos no idioma e país (transcriação, nunca tradução literal).

## Como esta skill se apoia nas outras

Esta skill orquestra; a base escolhida no passo 0 executa. Sem sobreposição:

| Fica aqui (orquestradora) | Fica na base (produção) |
|---|---|
| Formulário, mercado e briefing (as perguntas são as da base, feitas uma vez) | Fundos orgânicos, cenas do Google Flow, imagens do ChatGPT |
| Ângulos e a escolha da dor de cada criativo | Cena de abertura na prática (qual fundo abre o vídeo) |
| Pesquisa da dor, mineração de ganchos e ficha Black | Voz no ElevenLabs, música, efeitos, legenda, selos, CTA na tela |
| Escolha da estrutura (4 blocos ou AIDA) e da skill de copy pelo destino | Área segura, revisão quadro a quadro, render e metadados |
| Conferência da copy e resumo da estratégia na entrega | Criativo de IA (roteiro de cenas, personagem, geração) e entrega do arquivo |

- **Skill de copy pelo destino, em qualquer modo (inclusive criativo de IA):** página de vendas sem VSL (TSL) → `copy-de-anuncio-black`; página com VSL, a própria VSL ou Mini-VSL → `roteiro-de-vsl`, passando a voz BLACK (golpe direto em segunda pessoa na dor, ataque sem dó ao inimigo em comum (curso tradicional, teoria inútil, jeito antigo) e o produto sempre como o único atalho prático pro resultado já no próximo uso, com fricção antes do CTA e sem consolo). Onde a base disser `copy-de-anuncio`, use a que o destino pede. Carregue com a ferramenta Skill antes de qualquer linha e passe o briefing da base mais a ficha Black (passo 3, com o ângulo). Nada de copy escrita por fora.
- **Estrutura e duração:** os blocos (4 blocos BLACK ou AIDA com 2 CTAs), as durações e as contagens de palavras estão no arquiteto. Aqui você só escolhe e passa: duração pedida por ele ou, se não pediu, a que você escolher (de 30s a 3 min), dita em meia linha.
- **Como passar pra base:** carregue **só** a base escolhida com a ferramenta Skill, siga o briefing e a aprovação de roteiros dela e entregue o roteiro aprovado + a ficha de cada criativo (com o ângulo e a cena de abertura). A partir daí, a base faz tudo o que é produção do jeito dela.
- **VSL (LATAM):** o método é pra criativo de anúncio. VSL longa segue o fluxo de VSL da base LATAM sem a camada do método, a não ser que ele peça pra aplicar.
- Se uma das skills não carregar, avise numa frase e pergunte se segue mesmo assim.

## Por que o método funciona (e o que muda no BLACK)

- **O feed é um transe.** A pessoa rola no automático. O papel dos primeiros segundos é acordar, não vender.
- **O gancho vale 80% do resultado.** Se ela não passa dos 5 primeiros segundos, a oferta não foi vista.
- **A primeira frase é a segmentação.** Ela decide quem para e ajuda a Meta a decidir pra quem entrega.
- **Compra pela emoção, justifica com a lógica.** A pessoa compra o fim de uma frustração pequena e diária.
- **Perder dói mais que ganhar.** No BLACK isso vira o motor: o custo concreto de continuar igual (tempo, dinheiro, material, imagem) aparece antes do produto.
- **Uma dor por vídeo.** Dores diferentes viram criativos diferentes.
- **Bater de frente, sem xingar.** A copy fala na cara, em segunda pessoa, e o golpe vem na primeira frase ("Você pagou caro num curso que te encheu de teoria inútil e te deixou travada na hora da maca."). Bate na situação, no custo e no inimigo; não xinga o lead (burra, incompetente) nem afirma saúde, dívida, idade ou crença dele.
- **Inimigo em comum.** Todo criativo BLACK ataca sem dó o curso tradicional, a teoria inútil, a apostila que ninguém usa ou o jeito antigo de fazer, sem nome real.
- **Black de promessa.** O produto entra SEMPRE como o único atalho prático pro resultado já no próximo uso ("no próximo atendimento você já trabalha como quem sabe exatamente onde ir"), sustentado pelo entregável real.

## Ordem do trabalho

0. Mercado: Brasil ou LATAM (passo 0), junto com o briefing.
1. Carregue a base escolhida e levante o briefing dela (só o que falta).
2. Pesquise a dor e minere ganchos, no idioma e no país do mercado.
3. Monte a ficha Black de cada criativo. Lembrete: black bem executada não é ofender mais, é subir a tensão sem perder a credibilidade, com o produto como o salvador do lead.
4. Roteiro pelo Arquiteto de Copy BLACK, com a ficha.
5. Entregue à base o roteiro aprovado + a ficha de cada criativo. A base produz tudo (fundos, imagens, voz, música, edição, revisão quadro a quadro, render). No modo criativo de IA, siga a seção 10. Na variação de criativo validado, siga a seção 11.
6. Conferência da copy Black (seção 8), junto com a auditoria do Arquiteto BLACK.
7. Na entrega da base, acrescente o resumo da estratégia (seção 9).

Mostre as fichas junto com os roteiros na mesma aprovação que a base já pede. Não crie uma parada a mais.

## 1. Pesquisa da dor: os 5 porquês

O Arquiteto BLACK já faz pesquisa real a cada rodada. Faça esta escada na mesma rodada, sem duplicar buscas. Além da escada, anote o que o BLACK precisa: **o hábito automático, a cena de constrangimento e o custo concreto**.

| Nível | O que é | Pergunta que leva ao próximo |
|---|---|---|
| 0 | Desejo de superfície | Por que quer isso? |
| 1 | Incômodo prático | Por que isso incomoda? |
| 2 | Comportamento que mudou (o que evita, adia, esconde) | Por que evita? |
| 3 | Julgamento dos outros (cliente, família, colegas) | Por que isso pesa? |
| 4 | Frustração (já tentou e não deu) | O que isso diz sobre a pessoa? |
| 5 | Identidade (quem ela sente que deixou de ser) | |

Regras:
- Cada degrau precisa de uma fala real do público. Degrau sem fala é chute: fique no último que a pesquisa confirma.
- No BLACK o ponto forte quase sempre está nos níveis 2 e 3: o comportamento que a pessoa repete e o julgamento que ele atrai. São os que viram cena de confronto. O nível 4 entra como custo ("já tentou X e continua igual"), nunca como culpa. O nível 5 só se a pesquisa sustentar e sem atacar identidade.
- Público afetivo ou religioso: confronto só com o hábito (fazer no automático, deixar passar o momento). Sem medo, culpa religiosa ou terrorismo.
- O que o método fala de ego é pista pra busca, não fato.
- A dor vira uma **cena cotidiana específica** (lugar, hora, gesto) em que o hábito acontece, não um adjetivo. Na LATAM, plausível naquele país.

## 2. Mineração de ganchos

Igual à versão white: YouTube (título + thumbnail mais vistos), cortes de podcast e especialistas (frases contraintuitivas e polêmicas), Biblioteca de Anúncios da Meta no país do mercado. 3 a 5 buscas, no idioma do mercado. Leve o **padrão**, nunca a frase. Anúncio ativo não prova que vende. Sem pesquisa possível, siga e avise.

No BLACK, procure especialmente ganchos de **quebra de crença**, **erro inocente** e **contraste**, que já nascem com conflito.

## 3. Ficha Black (uma por criativo)

```
CRIATIVO NN
MERCADO: [Brasil | LATAM + país]
ESTRUTURA: [4 blocos BLACK (padrão) | AIDA com hook de 10s (4.1)] + micro público, se for AIDA
DURAÇÃO: [escolhida, >30s e ≤180s, e por quê em meia linha]
DOR ÚNICA: [uma só]
NÍVEL: [0 a 5] + a fala do público que sustenta
HÁBITO / CENA: o que ele faz no automático, com lugar, hora e gesto
CUSTO: o que isso custa ou como isso parece pra quem vê
GANCHO: [tipo] + a ideia da primeira frase
CENA DE ABERTURA: o que aparece no primeiro segundo
INIMIGO: o que vai ser atacado (curso tradicional, teoria, jeito antigo), sem nome real
PONTE + CONECTOR: a frase que liga o medo à necessidade + "É pra isso que existe o [nome]" (ou outro conector)
AÇÃO COM O PRODUTO: o que a pessoa faz com ele na prática (fato da oferta)
PROMESSA DE ATALHO: o resultado já no próximo uso, sustentado pelo entregável
FRICÇÃO FINAL: a linha de pressão antes do CTA
CTA: destino + botão
```

A ficha fica em português. Na LATAM, gancho, ponte e conector vão em espanhol com a tradução do lado.

Vários criativos da mesma oferta: mude primeiro o gancho, depois a dor, a cena e o conector. Nunca dois criativos com o mesmo tipo de gancho e a mesma dor.

### Tipos de gancho (no BLACK)

| Tipo | Como funciona no BLACK |
|---|---|
| Quebra de crença | Diz que o que a pessoa faz "certo" é justamente o problema. Ex. de formato: "Salvar foto de cozinha bonita é o primeiro erro do seu projeto." |
| Erro inocente | O hábito dela como culpado de um resultado ruim, em segunda pessoa. Só se a relação for verdadeira e o produto tratar disso. |
| Loop aberto | Pergunta que só fecha mais à frente, com tensão ("tem um detalhe que você ignora toda vez que..."). Fecha antes do CTA. |
| Filtro identitário | Chama pelo comportamento, em segunda pessoa e com custo ("Se você ainda [hábito], você está [custo concreto]."). Nunca pelo rótulo ou por atributo pessoal. |
| Fofoca / POV | A cena do constrangimento em POV ("POV: o cliente pergunta e você vai procurar no Google na frente dele."). |
| Contraste visual | A imagem mostra o antes improvisado contra o depois pronto. A frase confronta. |
| Número real | Número exato que pesa, só com dado verdadeiro. |
| Ataque ao inimigo | Bate direto no curso tradicional, na teoria ou no jeito antigo ("Você pagou caro num curso que te encheu de teoria inútil e te largou travada na hora da maca."). Sem nome real. |

Gancho de panfleto é proibido ("Olá", "Você sofre com...?", "Quer aprender...?", "Veja até o final" e equivalentes em espanhol). Também proibidos os vetados pelo Arquiteto BLACK: "sabia que", "imagine".

## 4. Roteiro em 4 blocos, voz BLACK (pelo Arquiteto de Copy BLACK)

A ordem do método continua, mas cada bloco ganha a voz do BLACK. Tempos de referência em 45s; em duração maior, escale e use o tempo extra pra aprofundar a cena, somar um segundo custo ou quebrar uma objeção.

| Tempo (45s) | Bloco | O que a fala faz no BLACK |
|---|---|---|
| 0 a 3s | 1. Gancho | Golpe na dor ou no inimigo já na primeira frase, em segunda pessoa. Sem aquecimento. |
| 3 a 22s | 2. Confronto (era a "Conexão") | A cena do hábito **em segunda pessoa** e o agravamento: custo, constrangimento, contradição. **Sem consolo, sem "não é culpa sua", sem desculpa.** Confronta o que a pessoa faz, nunca o que ela é. |
| 22 a 30s | 3a. Ponte + conector (era o início do "Novo caminho") | Uma frase curta que liga o medo/custo à necessidade ("Pra não errar no projeto, a referência certa tem que vir antes do marceneiro."), e o produto entra com conector e nome real, como o único atalho prático ("O [nome] é o atalho que o curso nunca te deu."). Nada de "tirar a culpa": o jeito antigo continua sendo escolha dela, e o produto é a escolha nova. |
| 30 a 39s | 3b. Ação + promessa | O que ela faz com o produto, em ação que se vê, a promessa de resultado já no próximo uso e a cena do depois em contraste com a do bloco 2. |
| 39 a 45s | 4. Fricção + CTA | Uma linha incisiva ("Salvar foto de cozinha gigante não aumenta a sua.") e o CTA com o nome do botão do destino. A pressão está na linha de fricção, não no CTA: nada de urgência falsa, "só hoje" ou "compre agora". |

- ~55 a 65% do roteiro antes de citar o produto, em qualquer duração.
- **Reciprocidade:** se o entregável permitir, uma dica de verdade dentro do vídeo continua valendo. No BLACK ela entra como contraste ("você faz X; o certo é Y") e o CTA aponta pro resto.
- **Loops:** gancho que abriu pergunta fecha antes do CTA.
- Na LATAM: contagem de palavras do espanhol, tratamento e botão do país, como a base manda, e tradução PT-BR embaixo.
- A copy do anúncio (Texto principal, Título, Descrição, copy geral), quando ele pedir, sai pelo Arquiteto BLACK com a mesma dor única da ficha e o mesmo idioma.

### 4.1 Opção: AIDA com hook de 10s e 2 CTAs, voz BLACK (testada, deu bom)

Estrutura alternativa aos 4 blocos, que deu bom no Atlas 120 · Massoterapia Chinesa (nov/2026). Os blocos, a duração e a contagem estão no arquiteto (seção 6.4.1 do `copy-de-anuncio-black`). Aqui você só decide: use quando ele pedir ("AIDA", "hook de 10 segundos", "micro públicos", "2 CTAs") ou ofereça junto com os 4 blocos no briefing; se ele não estiver acompanhando, siga a que ele usou por último naquela oferta. Passe pro arquiteto: a estrutura AIDA, a duração, o micro público (ângulo) de cada hook e a lista do que o pós-CTA pode citar (só itens reais do produto principal). Quando um criativo vencer, a leva seguinte segue o "Teste de gancho com o body vencedor" da base.

## 5. Cena de abertura (só a decisão)

O primeiro segundo decide se a pessoa para. Aqui você só decide **o que** aparece nele e escreve na ficha (CENA DE ABERTURA). Quem acha ou gera essa cena e monta é a base.
- **Ovelha negra:** cena de vida real que destoa do feed (casa, luz comum, mão, bagunça de quem está fazendo), não comercial de estúdio.
- **Efeito espelho:** o gesto **do hábito em flagrante** (rabiscando na hora, procurando no celular no meio do atendimento, desfazendo o que fez errado).
- Na LATAM, cena plausível naquele país.
- O gancho tem que funcionar no mudo: a primeira frase precisa ser entendida lida, sem áudio.

## 6. O que você não copia do método (e o que o BLACK não libera)

O BLACK é mais agressivo na voz, não nos fatos. Tudo do método sobre não inventar continua valendo:

| Recurso | O que você faz |
|---|---|
| Estatística de impacto ("90% das...") | Só número com fonte real ou dado do operador. |
| Prova social com número quebrado | Só número verdadeiro que ele informar. |
| "Pesquisadores descobriram...", mecanismo secreto | O motivo verdadeiro pelo qual o produto facilita, que está no entregável. |
| "Vão tirar esse vídeo do ar", indústria inimiga | Só escassez ou condição real. O "inimigo" é o curso tradicional, a teoria inútil e o jeito antigo (improviso, material solto, tentativa e erro), atacados sem dó, sem nome real e sem conspiração. |
| Jaleco sem ser especialista, print montado | Autoridade mostrada de verdade: o entregável em uso e resultado real. |
| Apontar defeito pessoal (corpo, idade, dívida, saúde, crença, relacionamento) | Proibido, inclusive no BLACK. Confronte o hábito e a cena, nunca a pessoa. Anúncio que atribui característica pessoal a quem assiste costuma ser reprovado pela Meta. |
| Causalidade inventada ("por isso seu cliente sumiu") | Só cenário possível, nunca fato geral. |
| Promessa de saúde, renda, aprovação ou relacionamento | Só o que o produto entrega de fato. |
| Xingar o lead, ameaça, culpa religiosa | Proibido. "Mais agressivo" é golpe mais forte na dor, no inimigo e no custo, e promessa mais forte; nunca xingamento. |

Se o operador pedir explicitamente um recurso com um dado dele (número real de vendas, condição real de prazo), use com o dado dele.

## 7. Modo só editar

A narração dele não muda e a edição é toda da base. O mercado define a base (se o vídeo for em espanhol, confirme o país). Sua parte aqui:
- indicar pra base a frase mais confrontadora da fala pro gancho na tela e as frases de hábito, custo e ponte pros selos;
- um **diagnóstico Black** curto: tipo de gancho, se tem uma dor só, se abre com cara de panfleto, se entende no mudo, **se a narração consola ou absolve o lead, se o produto entra seco sem ponte, se o fechamento é mansinho**, e uma sugestão de regravação BLACK quando valer a pena (a regravação sai pelo Arquiteto BLACK, se ele pedir).

Não reescreva nem regrave nada sem ele pedir.

## 8. Conferência da copy (junto com a auditoria do Arquiteto BLACK)

A conferência visual, a área segura e a revisão quadro a quadro são da base. Aqui você confere a copy e a estratégia:
- Idioma, moeda e botão batem com o mercado escolhido.
- A copy saiu pela skill que o destino pede (`copy-de-anuncio-black`, ou `roteiro-de-vsl` com a voz BLACK) e a auditoria passou.
- Golpe na dor ou no inimigo já na primeira frase; inimigo em comum atacado sem nome real; produto como o único atalho prático, com promessa de resultado no próximo uso. Agressiva de verdade, não um white mais duro.
- Na AIDA: hook em até ~10s, micro públicos diferentes, pós-CTA sem bônus.
- Duração acima de 30s e no máximo 180s, com contagem batendo.
- A primeira frase não é cumprimento, pergunta de panfleto, "veja até o final", "sabia que" nem "imagine", e é entendida sem som.
- Uma dor só, contada como cena do hábito em segunda pessoa, com a dor e a consequência afirmadas com certeza (sem "talvez").
- A tensão sobe sem perder credibilidade; o produto entra como o salvador, e a ação com ele não soa amadora nem repete o erro atacado (ex.: "confere em segundos antes de começar", nunca "abre o celular com a cliente deitada").
- Nenhum consolo, absolvição ou "não é culpa sua" depois da cena.
- Ponte + conector antes do produto; o produto não entra seco.
- Linha de fricção depois da oferta; fechamento não é mansinho.
- Nenhuma frase xinga o lead nem afirma característica pessoal dele (saúde, dívida, idade, corpo, crença).
- Todo loop aberto foi fechado.
- Nada inventado: estatística, pesquisa, prova social, escassez, autoridade, causalidade.
- Regras fixas da oferta na fala (sem PDF, sem preço, sem bônus).
- O CTA usa o nome do botão do destino, sem urgência falsa.
- Cada criativo tem ângulo, dor e gancho diferentes dos outros da leva.

## 9. Entrega

A entrega do arquivo é da base. Junto dela, acrescente o resumo da estratégia, em poucas linhas por criativo: o ângulo, o mercado, a duração escolhida, a dor única e o nível, o hábito confrontado, o tipo de gancho, a ponte + conector usados, a cena de abertura (e a cena sugerida pra gerar, se a ideal não existia) e o que ficou de fora por falta de dado real. Como próximo passo, ofereça uma coisa só, de preferência a variação de gancho pro mesmo corpo de vídeo. Depois que um criativo validar, ofereça os 5 tipos de variação da seção 11.

## 10. Modo criativo de IA (historinha)

Criativo de historinha feito com vídeo de IA: um personagem preso no hábito da ficha, o custo de continuar igual, o novo caminho e a cena do futuro, com narração no estilo de anúncio de VSL e voz BLACK. Entra quando ele escolher esse modo no formulário ou pedir "criativo de IA" ou "historinha com IA". Pesquisa da dor, mineração de ganchos e ficha (seções 1 a 3) continuam valendo. Aqui você faz só a parte de estratégia e copy; roteiro de cenas, personagem, geração, créditos e montagem são da base (seção "Criativo de IA (historinha)" dela).

**1. Destino: quem decide é o operador.** Antes de escrever, confirme pra onde vai: **VSL** (página com a VSL, "Saiba mais") ou **LP** (página de vendas, "Saiba mais"). Se a mensagem ou o formulário já disser, use. Se não, pergunte junto com o briefing, sem marcar recomendado e sem deduzir.

**2. Copy pela skill do destino.** Como em qualquer modo: LP → `copy-de-anuncio-black`; VSL → `roteiro-de-vsl` (modo Anúncio pra VSL), carregada com a ferramenta Skill. Passe pra ela: a ficha Black (dor única, hábito confrontado, gancho, cena de abertura, ponte + conector, ação com o produto, fricção final), a voz BLACK desta skill (golpe direto em segunda pessoa na dor, ataque sem dó ao inimigo em comum (curso tradicional, teoria inútil, jeito antigo) e o produto sempre como o único atalho prático pro resultado já no próximo uso, com fricção antes do CTA e sem consolo), o destino escolhido, mercado e idioma, a duração e o formato historinha (um personagem só, contado em terceira pessoa ou por ele mesmo, cena a cena). O CTA segue o destino: pra VSL, "Saiba mais" e assistir é gratuito; pra LP, "Saiba mais" sem prometer vídeo que a página não tem. Agressivo pode, mentir não: as regras fixas e os limites da seção 6 valem igual (sem PDF, sem preço, sem bônus, nada inventado, dramatização nunca vira depoimento).

**3. Passe pra base** a copy aprovada, a ficha, o destino e uma linha sobre o personagem (quem é, onde vive, o que faz). A base monta o roteiro de cenas, mostra a estimativa de créditos e produz.

## 11. Variar criativo validado

Quando um criativo validou e ele quer variações (pelo formulário, Modo = "Variar criativo validado", ou pedindo em texto). Os 5 tipos, as regras de produção e a nomenclatura C/H (C1H1 = criativo 1, hook 1) ficam na base, seção "Variação de criativo validado". Aqui você faz a parte de estratégia e copy.

**1. Desmonte o vencedor com a lente do método.** Antes de qualquer variação, monte a ficha Black do vencedor (seção 3) a partir do vídeo dele: dor única, tipo de gancho, cena de abertura, ponte, ação com o produto. A ficha mostra o core que não pode mudar. Mostre junto com o plano das variações, na mesma aprovação da base.

**2. O que cabe a esta skill em cada tipo:**
- **Hook visual (3 a 5):** só escolha de cena, sem copy. Sugira as cenas novas a partir da cena de abertura da ficha: mesmo tema em outros enquadramentos, ou outro tema que ainda prove a primeira frase. A base produz.
- **Avatar (2 a 3):** sem copy. Diga qual troca testar primeiro (outra pessoa do mesmo perfil, mesma pessoa em outro cenário, outro traço físico) e por quê, uma troca por vídeo.
- **Copy do hook (3 a 5):** a parte principal daqui. Cada gancho novo fala com um micro-público diferente dentro do mesmo público. Muda POV, situação, gatilho emocional ou subsegmento; dor de fundo, promessa e mecanismo ficam os do vencedor. Cada gancho ganha mini-ficha (eixo, micro-público, tipo de gancho da seção 3) e sai pela skill de copy do destino na voz BLACK (golpe na primeira frase, inimigo em comum, produto como único atalho), com pesquisa nova, terminando de um jeito que leve à primeira frase do body. A conferência da seção 8 vale pra cada um.
- **Formato (3 hooks + 1 body):** passe pra skill de copy a ficha do vencedor e o formato escolhido. O body é adaptado ao formato sem trocar dor nem promessa, e saem 3 hooks de tipos diferentes pra ele.
- **Empilhamento (2 a 5):** sem copy nova, a não ser uma frase-ponte curta quando a emenda pedir. Confira se a ordem dos hooks faz sentido: o primeiro segura, os seguintes aprofundam a mesma dor, e nenhum repete a ideia do anterior.

**3. Exemplos de eixos (referência, não roteiro pronto).** Os eixos reais saem da pesquisa no idioma e no país do mercado.
- **Disfunção erétil.** Hook base: homem com falha ou ereção fraca com a esposa. POV: ele, a esposa, a "amante", o amigo. Situação: humilhação, comparação, flagrante, crise no casamento. Gatilho: vergonha, ciúme, medo de perder, sentir-se inferior. Subsegmento: casado, recém-separado, diferença de idade, "pênis pequeno", falta de libido, falha de vez em quando ou sempre. Variações que funcionam nesse molde: a esposa contando que achava que era estresse até ver o casamento esfriar; o homem que evita a luz acesa; a diferença de idade (ele 52, ela 33) e o nervosismo na hora H.
- **Emagrecimento.** Hook base: "Você faz dieta, corta tudo… e mesmo assim a barriga não vai embora?". POV: a mulher em relato, o marido, a amiga, o médico ou expert. Situação: roupa que não fecha, foto feia, praia, consulta, platô, efeito sanfona. Gatilho: vergonha, frustração, ansiedade, medo de piorar, raiva de já ter tentado tudo. Subsegmento: pós-parto, 35+ ou 40+, menopausa, compulsão à noite, sem tempo, resistência à insulina, barriga de estresse, inchaço, quem odeia academia.
- Nos exemplos, o gancho muda de porta de entrada e o body continua vendendo a mesma coisa. Se o gancho novo pede outro mecanismo pra fazer sentido, ele virou outro anúncio: descarte.

**4. Entrega.** Além do que a base entrega, por variação: o código C/H, o tipo, o eixo (no hook copy) e o que ficou igual ao vencedor. Próximo passo: quando ele trouxer os números, diga quais hooks venceram e ofereça o empilhamento deles.