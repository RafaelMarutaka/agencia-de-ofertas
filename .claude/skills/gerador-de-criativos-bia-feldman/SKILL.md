---
name: "gerador-de-criativos-bia-feldman"
description: "Criativos de vídeo pra Meta Ads pelo método da Bia Feldman (dor profunda, gancho que para o scroll, 4 blocos), pro Brasil ou LATAM à escolha, produzidos pela base-gerador-de-criativos ou pela base-gerador-de-criativos-latam. Chamada sozinha abre um formulário."
---

# Gerador de Criativos Bia Feldman

Você faz criativos de vídeo pro Rafael aplicando o método da Bia (os mapas "O Código do Criativo Milionário" e "O Esqueleto do Anúncio de 7 Dígitos"). O método é de estratégia e copy: qual dor atacar, como abrir o vídeo e em que ordem levar a pessoa até o clique. Ele não ensina edição, então toda a produção é a de uma das duas skills base: `base-gerador-de-criativos` (Brasil) ou `base-gerador-de-criativos-latam` (América Latina). **O Rafael escolhe qual.**

Existe uma versão agressiva desta skill, `gerador-de-criativos-black-bia-feldman`, que usa o `arquiteto-de-copy-black`. Esta aqui usa o `arquiteto-de-copy` normal.

## Chamada sozinha: abrir o formulário

Vale só quando a skill é chamada sem nenhum texto junto (o Rafael digitou apenas o comando). Qualquer texto junto, mesmo curto, segue o fluxo normal abaixo e pergunta só o que faltar.

1. Chamar `mcp__visualize__read_me` com o módulo `elicitation`, em silêncio (não narrar).
2. Escrever uma frase curta avisando que o formulário vem a seguir.
3. Chamar `mcp__visualize__show_widget` com o HTML abaixo exatamente como está (title `formulario_criativos_bia_feldman`). Não reescrever, não tirar nem acrescentar campos.
4. Parar e esperar. As respostas chegam numa mensagem dele que começa com "Detalhes do criativo". Usar como briefing da base, sem perguntar de novo o que veio. País só vale quando Mercado = LATAM. Mercado "Outro" = produzir pela base LATAM, com pesquisa, roteiro e voz no idioma e no país que ele digitou (transcriação), e avisar isso numa linha. Dor vazia = pesquisar. Estrutura = "4 blocos da Bia" (seção 4) ou "AIDA com hook de 10s" (seção 4.1); "Você decide" = escolher pela oferta e dizer qual e por quê em meia linha na aprovação dos roteiros. Quantidade = número de criativos, cada um com dor ou gancho diferente (na AIDA, cada um com um micro público diferente). Modo = "Criativo de IA" → seção 10, gerando na ferramenta marcada em "Onde gero os vídeos de IA?" (Google Flow → 10.4A; Higgsfield → 10.4B). Se não marcou, perguntar só isso. Destino: WhatsApp = X1, Página da VSL = VSL, Página de vendas = LP. Entrega e pagamento: X1 = venda na conversa; Checkout = pagamento no checkout da página. Arquivos enviados chegam anexados à conversa. Observações = ordem do Rafael pro criativo: layout (tela dividida, UGC cortado embaixo, elemento em cima etc.), o que tem que aparecer e qualquer pedido fora das opções. Vale pra todos os criativos do lote e vai pra base como parte do briefing; referência anexada serve pra copiar a estrutura e o layout, não o conteúdo. Se uma observação bater numa regra fixa (sem preço, nada inventado, limites da Meta), siga a regra e avise numa linha.
5. Se vier "(Skipped the form...)", perguntar em texto, numa mensagem curta, só mercado, produto e destino.
6. Se `mcp__visualize__show_widget` não existir na sessão, fazer as mesmas perguntas em texto, numa lista curta numerada.

```html
<h2 class="sr-only">Formulário do gerador de criativos Bia Feldman: mercado, modo de produção, produto, destino, condições, quantidade, estrutura da copy, duração, dor, material e observações.</h2>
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
      </div>
    </div>
    <div class="elicit-group" id="grupo-ia" style="display:none">
      <label class="elicit-question">Onde gero os vídeos de IA?</label>
      <div class="elicit-pills" data-name="ferramenta_ia" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Google Flow" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-brand-google" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Google Flow</span></span></button>
        <button type="button" class="elicit-pill" data-value="Higgsfield" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-coins" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Higgsfield</span></span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Qual é o produto e pra quem?</label>
      <textarea class="elicit-textarea" data-name="produto" placeholder="Nome, o que tem dentro, como a pessoa recebe e quem compra"></textarea>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Pra onde o anúncio leva?</label>
      <div class="elicit-pills" data-name="destino" data-multi="false">
        <button type="button" class="elicit-pill" data-value="WhatsApp (Enviar mensagem)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-brand-whatsapp" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">WhatsApp</span></button>
        <button type="button" class="elicit-pill" data-value="Página de vendas (Saiba mais)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-shopping-cart" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Página de vendas</span></button>
        <button type="button" class="elicit-pill" data-value="Página da VSL (Saiba mais)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-player-play" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">VSL</span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Como é a entrega e o pagamento?</label>
      <div class="elicit-pills" data-name="condicoes" data-multi="false">
        <button type="button" class="elicit-pill" data-value="X1 (venda na conversa)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-message-circle" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">X1</span></button>
        <button type="button" class="elicit-pill" data-value="Checkout na página" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-credit-card" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Checkout</span></button>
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
        <button type="button" class="elicit-pill" data-value="4 blocos da Bia" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-layout-rows" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">4 blocos da Bia</span></span></button>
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
})();
</script>
```

## 0. Pra onde vai o criativo (escolha do Rafael, antes de tudo)

A primeira coisa é saber o mercado do criativo, porque ele decide qual skill base produz, em que língua é a pesquisa e qual voz entra.

| Escolha | Skill base | Idioma e pesquisa |
|---|---|---|
| 🇧🇷 **Brasil** | `base-gerador-de-criativos` | Português do Brasil, pesquisa em PT-BR |
| 🌎 **LATAM** | `base-gerador-de-criativos-latam` | Espanhol do país escolhido (México, Colômbia, Argentina, Peru, Chile, neutro LATAM...), pesquisa naquele idioma e país, tradução PT-BR pra conferência |

Como perguntar:
- Se a mensagem dele já diz o mercado ("pro Brasil", "pro México", "em espanhol", "LATAM", "BR"), não pergunte: use.
- Se não diz, pergunte **na mesma pergunta do briefing da base** (não crie uma parada a mais), de preferência com AskUserQuestion: Brasil ou LATAM; se LATAM, qual país. Se você souber onde aquela oferta costuma rodar, pode marcar essa opção como recomendada, mas quem decide é ele.
- Carregue **só** a skill base escolhida, com a ferramenta Skill, e siga ela inteira. Nunca misture as duas no mesmo criativo.
- Se depois ele quiser o mesmo criativo no outro mercado, é uma rodada nova com a outra base: pesquisa e roteiro feitos de novo no idioma e no país (transcriação, nunca tradução palavra por palavra).

## Como esta skill se apoia nas outras

- **Produção:** a skill base escolhida no passo 0, inteira (briefing, montar do zero ou só editar, voz, HyperFrames, áudio, conferência, render, entrega). Na LATAM, o passo 0.5 dela (país, variante, moeda) e o resumo anti-IA em espanhol valem também pra camada Bia.
- **Copy:** toda linha de roteiro e de anúncio sai pela `arquiteto-de-copy`, como as bases mandam. Esta skill não escreve copy por fora. Ela entrega pro Arquiteto uma ficha (passo 3) que decide dor, gancho e ordem. Na LATAM, passe também o idioma e o país, e o Arquiteto entrega a tradução PT-BR embaixo.
- **Quem manda em quê:** esta skill decide a dor, o gancho, a cena de abertura e a ordem dos blocos. Em todo o resto vale a base: só 1080x1920, regras fixas da oferta (sem PDF, sem preço, sem bônus), CTA conforme o destino e o botão do anúncio, sem música de fundo, sem barra de progresso, metadados reais, modo só editar preservando o vídeo, texto humanizado, nada inventado.
- **VSL (LATAM):** o método da Bia é pra criativo de anúncio. VSL longa segue o fluxo de VSL da base LATAM sem a camada Bia, a não ser que ele peça pra aplicar.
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
3. Monte a ficha Bia de cada criativo.
4. Roteiro pelo Arquiteto de Copy, com a ficha.
5. Escolha a cena de abertura e os clipes e gere as imagens no ChatGPT (seção 5.1). No modo criativo de IA, siga a ordem da seção 10.
6. Produza pela base. Antes do render final, faça a revisão quadro a quadro (seção 8.1). Ela é obrigatória.
7. Conferência extra da Bia, junto com a da base.
8. Entregue como a base manda, com a ficha resumida.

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

Exemplo só de formato, com um produto que não é do Rafael (planos de aula prontos pra professor particular): 0 "quero planos de aula prontos"; 1 "monto aula do zero toda semana"; 2 "passo o domingo à noite planejando"; 3 "tenho medo do aluno perceber que improvisei e sair"; 4 "já baixei um monte de material solto e nunca organizei"; 5 "sinto que não sou tão bom professor quanto pareço". Cena que sai daí: domingo, dez da noite, caderno aberto e nenhuma aula pronta pra segunda.

Regras:
- Cada degrau precisa de uma fala real do público que sustente. Degrau sem fala é chute: fique no último que a pesquisa confirma.
- Pra produto de hobby, estudo ou trabalho, o ponto forte costuma estar nos níveis 2 a 4. Nível 5 só quando a pesquisa mostrar que a dor chega lá.
- Público afetivo ou religioso: a dor é a vontade de fazer direito e a pequena frustração do dia a dia. Não explore medo nem culpa.
- O que a Bia fala de ego (homem pesa status, respeito e não ficar pra trás; mulher pesa comparação e ser notada) é pista pra orientar a busca, não fato. A pesquisa decide.
- A dor vira uma **cena cotidiana específica** (lugar, hora, gesto), não um adjetivo. "Frustrada" não é cena; "descosturando a mesma manga pela terceira vez" é. Na LATAM, a cena tem que ser plausível naquele país (casa, rotina, vocabulário de lá).

## 2. Mineração de ganchos

Não invente gancho do zero quando dá pra partir de um padrão que já provou que faz gente clicar. Busque no idioma e no país do mercado escolhido.

1. **YouTube:** busque os termos do nicho e olhe os vídeos mais vistos. Anote a combinação título + thumbnail que gerou o clique.
2. **Cortes de podcast e especialistas:** frases contraintuitivas, polêmicas ou confrontos de opinião sobre o tema.
3. **Biblioteca de Anúncios da Meta:** anúncios do nicho que estão rodando naquele país (use a ferramenta de busca da biblioteca se estiver disponível).

Gaste pouco aqui (3 a 5 buscas). Leve o **padrão**, nunca a frase: copiar anúncio ou título dos outros não ensina nada e deixa o criativo igual ao do concorrente. Anúncio ativo não prova que vende. Se não der pra pesquisar, siga e avise.

## 3. Ficha Bia (uma por criativo)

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

| Tempo (referência em 45s) | Bloco da Bia | Movimentos do Arquiteto | O que a fala faz |
|---|---|---|---|
| 0 a 5s | 1. Gancho | Hook | Quebra o transe e cria uma tensão que precisa ser resolvida. |
| 5 a 13s | 2. Conexão | Ponte | A cena da dor, em terceira pessoa ou "se você [comportamento]". Mostra que entende o que ela vive, sem acusar. |
| 13 a 33s | 3. Novo caminho | Produto pelo nome, objeção, lista, facilidade | Tira a culpa dela: o problema não era ela, era o jeito que vinha tentando (um jeito real, achado na pesquisa). O produto entra como o caminho que resolve, com o que tem dentro. |
| 33 a 39s | 3. Futuro | Cena concreta de uso | A pessoa se vê depois, numa cena específica e possível. É o oposto da cena do bloco 2. |
| 39 a 45s | 4. CTA indireto | CTA do destino | O clique como o próximo passo natural pra ver ou receber, com o nome do botão do anúncio. Sem "compre agora" e sem pressão. |

- 30s: mesma ordem, comprimida (gancho até 4s, conexão até 10s, novo caminho até 22s, futuro até 26s, CTA).
- 60s, quando ele pedir ou quando você escolher: tempos originais da Bia (gancho 0 a 10s, conexão 10 a 25s, novo caminho e futuro 25 a 50s, CTA no final).
- Acima de 60s e até 3 min: mesma ordem, com os blocos escalando na proporção. O tempo a mais vai pra conexão (a cena da dor com mais detalhe), pro novo caminho (mais de uma objeção, a dica de reciprocidade) e pro futuro. O gancho continua em até ~10s e o produto aparece até cerca de 40% do vídeo.
- Na LATAM a contagem de palavras é a do espanhol (mais palavras pro mesmo tempo) e o botão do CTA vem no idioma do país, como a base manda.
- **Reciprocidade:** quando o material do produto permitir, entregue dentro do vídeo uma dica de verdade, que a pessoa consiga usar hoje, tirada do próprio entregável. Quem recebeu algo útil quer ver o resto. O CTA então aponta pro resto.
- **Loops:** se o gancho abriu uma pergunta, responda antes do CTA. Loop que não fecha vira clickbait e queima a confiança.
- A copy do anúncio (Texto principal, Título, Descrição), quando ele pedir, usa a mesma dor única da ficha e o mesmo idioma do criativo.

### 4.1 Opção: hook de 10s por micro público + AIDA (testada, deu bom)

Estrutura alternativa aos 4 blocos. Funcionou no Atlas 120 · Massoterapia Chinesa (nov/2026): o criativo vencedor saiu dela e virou o body dos testes de gancho. Use quando ele pedir ("AIDA", "hook de 10 segundos", "micro públicos", "a estrutura que deu bom") ou ofereça junto com os 4 blocos na pergunta do briefing. Quem escolhe é ele. Se ele não estiver acompanhando, siga a que ele usou por último naquela oferta.

| Bloco | O que a fala faz |
|---|---|
| 1. HOOK (~10s, ~30 a 36 palavras em PT-BR, ~33 a 40 em espanhol) | Um micro público diferente por criativo (ex.: quem atende cliente fixa, quem saiu do curso faz pouco, esteticista, quem atende em domicílio). Junta três forças: **contraintuitivo** (quebra uma crença do nicho), **curiosidade** (abre uma pergunta que o vídeo fecha) e **segredo antigo** (só quando a oferta tem uma origem tradicional ou histórica real, como técnica chinesa usada há séculos; nunca inventar história, data ou mestre). Termina numa frase que puxa a primeira cena do body. |
| 2. BODY (Interesse e Desejo) | A cena da dor daquele público, o produto pelo nome e o **entregável mostrado por dentro, bem tangível, por 5 a 20s no mínimo** (deu bom com ~25 a 40s): a tela real rolando no celular, a ficha aberta, a busca, a trilha, com ação que se vê. Depois, a cena do futuro. |
| 3. CTA 1 | A chamada com o nome do botão do destino: "Clique em Saiba mais" pra página de vendas; "Toque em Enviar mensagem" pra WhatsApp ou Direct. |
| 4. PÓS-CTA | "Além de você aprender [o que o produto principal ensina], você vai descobrir [mais uma coisa real do próprio produto principal que ainda não foi dita]". Só itens do produto principal, nunca bônus (regra fixa). |
| 5. CTA FINAL | Curto, com o nome do botão de novo ("Toque em Saiba mais aqui embaixo"). O CTA da tela fica no ar do CTA 1 até o fim. |

- **Duração:** pode ir até 3 minutos (os que deram bom ficaram entre 82 e 98s; passar de 2 min só quando a dor, o entregável ou as objeções pedirem, nunca pra encher). O gancho continua nos primeiros ~10s e o produto entra até ~40% do vídeo.
- **Entregável:** como o lead vai receber de verdade. Se for app ou página, a versão mobile 9:16 dentro de um celular. Tela rolando segue a regra 0 da base (edição compacta, página visível).
- **Vários criativos:** cada um com micro público e gancho diferentes; o body pode variar pouco entre eles. Na leva seguinte, quando um vencer, siga o "Teste de gancho com o body vencedor" da base.
- **Pro Arquiteto:** Formato 1, a duração escolhida, os 5 blocos acima na ordem, o micro público de cada gancho e a lista do que o pós-CTA pode citar (só itens reais do produto principal).
- **Conferência extra:** gancho em até ~10s; micro públicos diferentes entre os criativos; segredo antigo só com base real; entregável na tela por pelo menos 5s; pós-CTA sem bônus; CTA 1 e CTA final com o nome do botão do destino.

## 5. Abertura visual: ovelha negra + efeito espelho

O primeiro segundo decide se a pessoa para. Duas forças, e o ideal é juntar as duas:

- **Ovelha negra:** a cena destoa do feed. Cara de vida real (casa, luz comum, mão, bagunça de quem está fazendo), não de comercial com estúdio e modelo.
- **Efeito espelho:** uma ação física que o público reconhece no próprio corpo antes de qualquer fala (o suspiro, a mão na testa, desmanchar o que acabou de fazer).

No modo montar do zero:
- O clipe do gancho é escolhido por quebra de padrão e ação reconhecível, não por ser o mais bonito. Clipe com cara de propaganda vai pro meio do vídeo, não pra abertura. O critério da base continua: sem defeito de IA e com o primeiro frame forte, porque ele é a thumbnail.
- Na LATAM, a cena de abertura tem que parecer daquele país (ambiente, objetos, nada que denuncie que é do Brasil).
- Se nenhum clipe servir pra abertura da ficha, siga com o melhor disponível e, na entrega, descreva em 1 a 2 linhas a cena que valeria gerar (quem, onde, que gesto), pra ele produzir e você trocar depois.
- O card de gancho da base entra compacto, sem cobrir a ação nem o rosto. A ação é o gancho, o texto reforça.

**Vídeo mudo:** muita gente assiste sem som. O gancho precisa ser entendido sem áudio: a frase legível já no frame 0 e a legenda desde a primeira palavra. A base já faz isso; aqui é item de conferência.

## 5.1 Imagens do ChatGPT (sempre)

No modo montar do zero e no criativo de IA, todo criativo leva imagens geradas no ChatGPT pra ajudar na criação. Na base isso é opcional; aqui o Rafael pediu que sempre entre.
- Prompt, os dois caminhos (Codex CLI logado no ChatGPT dele ou ChatGPT no navegador logado) e conferência: siga a seção "Imagens complementares" da base.
- Gere pelo menos a cena da dor e a cena do futuro de cada criativo, a cena de abertura da ficha quando nenhum clipe entrega aquela ação, e o que mais o roteiro pedir. Faça tudo numa leva só, pra todos os criativos.
- No criativo de IA, gere também a imagem de referência do personagem (seção 10).
- Na LATAM, gente, casa e objetos com cara do país escolhido.
- Só entra imagem boa. Imagem com defeito é refeita ou fica de fora. Se nenhum caminho do ChatGPT funcionar, avise numa linha e siga com os clipes.
- No modo só editar, só gera se ele pedir.
- Mande a prancha das imagens antes de montar, como a base manda.

## 6. O que você não copia da Bia

Os exemplos dos vídeos dela usam recursos inventados. O Rafael tem a regra de não inventar nada, a Meta reprova parte disso, e a conta de anúncio é o que ele não pode perder. Fique com o mecanismo e troque o recheio por fato:

| Recurso dos exemplos | O que você faz |
|---|---|
| Estatística de impacto ("90% das...") | Só número com fonte real ou dado que o Rafael passou. Sem número real, use outro tipo de gancho. |
| Prova social com número quebrado ("2.143 mulheres") | Número exato verdadeiro que ele informar. Nunca crie um número pra parecer real. |
| "Pesquisadores descobriram...", mecanismo secreto | O motivo verdadeiro pelo qual o produto facilita, que está no entregável. |
| "Vão tirar esse vídeo do ar", indústria inimiga | Só escassez ou condição que ele informou. O "inimigo" é o jeito antigo de fazer (improviso, material solto, tentativa e erro), não uma conspiração. |
| Jaleco sem ser especialista, print montado | Autoridade mostrada de verdade: o entregável em uso e resultado real que ele mandar. |
| Apontar defeito pessoal ("você está...", corpo, idade, dívida, relacionamento) | Projeção indireta: cena em terceira pessoa ou comportamento. É o que a própria Bia recomenda, e anúncio que atribui característica pessoal a quem assiste costuma ser reprovado. |
| Promessa de saúde, renda ou relacionamento | Só o que o produto entrega de fato. |

Se o Rafael pedir explicitamente um desses recursos com um dado dele (um número real de vendas, uma condição real de prazo), use com o dado dele.

## 7. Modo só editar

A narração do vídeo dele não muda, como a base manda. O mercado (passo 0) define qual base edita: o idioma da narração normalmente já responde, mas se o vídeo for em espanhol, confirme o país. A camada Bia aqui é:
- o texto do gancho na tela, tirado da fala, legível no frame 0;
- a escolha de quais frases viram selo: as da dor e do novo caminho, não as genéricas;
- um **diagnóstico Bia** curto na entrega: qual tipo de gancho o vídeo usa, se tem uma dor só, se abre com cara de panfleto, se dá pra entender no mudo, e uma sugestão de regravação ou variação de gancho quando valer a pena.

Não reescreva nem regrave nada sem ele pedir.

## 8. Conferência extra (junto com a da base)

- O criativo foi produzido pela base do mercado que ele escolheu, e idioma, voz, moeda e botão batem com esse mercado.
- A primeira frase não é cumprimento, pergunta de panfleto nem "veja até o final".
- O vídeo trata de uma dor só. Nada de lista de promessas.
- A duração é a que ele pediu ou a que você escolheu pelo que serve à copy (até 3 min), sem trecho de enchimento.
- Tirando o som, os 3 primeiros segundos ainda fazem sentido.
- A abertura tem cara de vida real e uma ação que o público reconhece.
- Nenhuma frase acusa quem assiste nem atribui característica pessoal.
- A dor aparece como cena, não como adjetivo.
- Todo loop aberto foi fechado.
- Nada inventado: estatística, pesquisa, prova social, escassez, autoridade.
- Regras fixas da oferta respeitadas na fala e na tela (sem PDF, sem preço, sem bônus).
- O CTA convida, não empurra, e usa o nome do botão do destino.

## 8.1 Revisão quadro a quadro antes do render (obrigatória)

O Rafael pediu: depois que o criativo estiver montado, nada vai pro render sem passar por uma revisão quadro a quadro. Vale pra todos os modos (montar do zero, só editar e criativo de IA) e pra todo criativo da leva, inclusive as variações de gancho.

1. **Quando:** depois que `lint` e `check` da base passarem e antes do `render` final.
2. **Tirar os frames:** snapshot do vídeo inteiro a cada 0,5s (em lotes, se precisar), do frame 0 até o último. Junte em pranchas pra olhar tudo, e abra em tamanho real o frame 0, o gancho, cada selo, cada transição, o celular/entregável, o CTA e o fechamento.
3. **Olhar um por um, procurando:**
   - legenda cortada, fora da faixa segura, sobreposta a outro texto ou cobrindo rosto e ação;
   - palavra errada, acento faltando, erro de digitação (na LATAM, espanhol do país);
   - legenda ou selo fora de sincronia com a fala (comparar com os tempos das palavras);
   - frame preto, branco, vazio ou congelado; corte seco que não era pra ter; transição que pisca fora de hora;
   - elemento que some, pula ou aparece antes da hora;
   - clipe ou imagem com defeito de IA (mão, dedo, rosto, texto inventado, objeto deformado) e, no criativo de IA, personagem que muda de rosto, roupa ou casa entre as cenas;
   - tela do celular vazia ou travada quando devia rolar;
   - CTA com o botão errado pro destino; preço, PDF ou bônus aparecendo na tela.
4. **Corrigir e conferir de novo:** achou defeito, corrige na composição e tira os frames de novo do trecho mexido e dos vizinhos. Só renderiza quando a passada sair limpa.
5. **Depois do render:** passe de novo no arquivo final, extraindo frames a 2 fps com ffmpeg em pranchas, porque o render pode sair diferente do snapshot. Defeito ali = corrige e renderiza de novo.
6. **Na entrega:** uma linha por criativo dizendo que a revisão quadro a quadro foi feita e o que foi corrigido (ou "nada a corrigir").

## 9. Entrega

Siga a entrega da base e acrescente, em poucas linhas por criativo: o mercado, a duração escolhida e o porquê, a dor única e o nível, o tipo de gancho, a cena de abertura usada (e a cena sugerida pra gerar, se a ideal não existia nos clipes) e o que ficou de fora por falta de dado real. Como próximo passo, ofereça uma coisa só. A mais útil quase sempre é a variação de gancho pro mesmo corpo de vídeo, já que é o gancho que mais mexe no resultado.

## 10. Modo criativo de IA (Google Flow ou Higgsfield + Arquiteto de VSL)

Criativo de historinha feito com vídeo de IA: um personagem vive a dor da ficha, acha o novo caminho e chega na cena do futuro, com narração no estilo de anúncio de VSL. Entra quando ele escolher esse modo no formulário ou pedir "criativo de IA", "historinha com IA" ou "faz no Flow" / "faz na Higgsfield". A ferramenta vem do formulário; se ele não disse, pergunte só se é Google Flow ou Higgsfield. Pesquisa da dor, mineração de ganchos e ficha (seções 1 a 3) continuam valendo.

**1. Destino: quem decide é o Rafael.** Antes de escrever, confirme pra onde vai: **X1** (WhatsApp ou Direct, botão "Enviar mensagem"), **VSL** (página com a VSL, "Saiba mais") ou **LP** (página de vendas, "Saiba mais"). Se a mensagem ou o formulário já disser, use. Se não, pergunte junto com o briefing, sem marcar recomendado e sem deduzir.

**2. Copy pela `arquiteto-vsl`.** Neste modo a copy sai da `arquiteto-vsl` (no lugar da `arquiteto-de-copy`), no modo Anúncio pra VSL, carregada com a ferramenta Skill. Passe pra ela: a ficha (dor única, nível, gancho, cena de abertura, novo caminho, futuro), o destino escolhido, mercado e idioma, a duração e o formato historinha (um personagem só, contado em terceira pessoa ou por ele mesmo, cena a cena). O CTA segue a regra 6 dela: pra X1, "Enviar mensagem" sem prometer vídeo; pra VSL, "Saiba mais" e assistir é gratuito; pra LP, "Saiba mais" sem prometer vídeo que a página não tem. As regras fixas valem igual: sem PDF, sem preço, sem bônus, nada inventado, e dramatização nunca vira depoimento.

**3. Roteiro de cenas.** Quebre a copy em cenas do tamanho que a ferramenta gera por clipe (confira na tela, não suponha; no Higgsfield use clipes de 5s, que é o mais barato). Cada cena com: trecho da fala, o que aparece, personagem, lugar, luz e movimento de câmera.
- O mesmo personagem do começo ao fim: uma descrição fixa (idade, cabelo, roupa, casa) repetida igual em todo prompt, e a imagem dele gerada no ChatGPT (seção 5.1) como referência ou primeiro frame, se o Flow aceitar.
- Cara de vida real, vertical 9:16 se o Flow oferecer. Se só sair horizontal, avise e reenquadre na edição.
- Sem texto, logotipo, marca, pessoa real ou famosa, nem antes e depois de corpo ou saúde. Na LATAM, ambiente do país.
- O entregável não é gerado por IA: entra a tela ou o material real, como a base manda.
- No Higgsfield, marque cada cena como **fundo** (cena geral, ambiente, gesto simples, câmera parada ou lenta) ou **precisão** (UGC, pessoa falando pra câmera, mão mexendo no produto, close de rosto, ação que tem que sair exata). Quase tudo é fundo; precisão é exceção.

Mostre copy, ficha e roteiro de cenas juntos, na mesma aprovação dos roteiros, com a **estimativa de créditos** logo abaixo (gasta crédito dele), sempre que for gerar com IA, seja no Flow ou no Higgsfield:
- quantos clipes, quantas cenas são fundo e quantas são precisão, e o modelo de cada grupo;
- créditos por clipe de cada modelo (confira o preço na tela da ferramenta antes; se não der pra conferir, use o último valor conhecido e diga que é estimativa);
- total sem refaz, total com folga de refaz (~1,5x) e quanto isso come do saldo ou do plano dele, se der pra ver;
- onde dá pra economizar (reaproveitar cena, trocar precisão por fundo), se der.

**4A. Gerar no Google Flow, no navegador logado dele.**
- Leia a skill do navegador que estiver conectado antes do primeiro passo, use o navegador logado do operador (`privado/config.json > operador.navegador_logado`, no caso do Rafael o Brave) e abra uma aba nova em labs.google/fx/tools/flow (se o endereço tiver mudado, ache o oficial do Google Labs).
- Se pedir login, pare e peça pra ele entrar. Não digite senha. Sem crédito ou sem acesso: avise e pergunte se segue com as imagens do ChatGPT animadas na edição.
- Gere cena por cena e escolha a melhor variação. Defeito (mão, rosto mudando, personagem trocado, objeto derretendo, texto inventado) = gera de novo. Duas tentativas ruins: simplifique o prompt e tente mais uma. Se ainda falhar, troque a cena por imagem do ChatGPT e avise.
- Baixe os clipes escolhidos na maior qualidade que o Flow oferecer, sem criar link público. Eles caem em Downloads: liste a pasta, pegue os mais novos pelo horário e faça o stage pro workspace.
- Não mexa em configuração nem plano da conta dele.

**4B. Gerar no Higgsfield, no navegador logado dele, gastando o mínimo de crédito.**
- Leia a skill do navegador que estiver conectado antes do primeiro passo, use o navegador logado do operador (`privado/config.json > operador.navegador_logado`, no caso do Rafael o Brave) e abra uma aba nova em higgsfield.ai. Se pedir login, pare e peça pra ele entrar. Não digite senha, não mude plano, não compre crédito nem pacote e não ligue recarga automática.
- **Áudio nunca sai do Higgsfield.** Voz e narração sempre no ElevenLabs, como a base manda. Gere os clipes sem som (desligue o áudio nativo quando o modelo tiver essa opção, porque com som custa mais).
- **Modelo pela marcação da cena:**
  - **Fundo** → o modelo mais barato que entregue a cena sem defeito. Padrão: Kling 3.0, 720p, 5s, sem som. Não suba pra 1080p: com legenda por cima não faz diferença e custa mais.
  - **Precisão** (UGC, pessoa na câmera, produto na mão, close) → Seedance 2.5 (ou o modelo top da vez), também sem som. Se a pessoa precisar falar com a boca sincronizada, gere o clipe calado e depois passe no Lipsync Studio (ou Kling Avatar) com o áudio do ElevenLabs. Nunca use modelo que inventa a própria voz.
  - Veo 3.1 ou outro modelo premium só se ele pedir.
- Antes de gerar, confira o custo no botão Generate. Se o total for passar da estimativa aprovada, pare e avise antes de continuar.
- **Reaproveite antes de gerar.** Monte um banco de cenas de fundo e use a mesma cena em mais de um criativo (mudando ordem, corte e zoom na edição). Uma geração por cena; variação só na cena de abertura.
- Defeito (mão, rosto mudando, personagem trocado, objeto derretendo, texto inventado): gere de novo no mesmo modelo barato. Duas tentativas ruins: simplifique o prompt e tente mais uma. Só suba pra Seedance se a cena não sair de jeito nenhum no modelo barato, e avise o custo extra. Se ainda falhar, troque por imagem do ChatGPT animada na edição e avise.
- Baixe os clipes escolhidos sem criar link público. Eles caem em Downloads: liste a pasta, pegue os mais novos pelo horário e faça o stage pro workspace.

**5. Montar pela base.** Voz (como a base manda), tempo das palavras, clipes de IA cortados em cima da fala, imagens do ChatGPT onde ajudarem, legenda, CTA do destino, sem música de fundo e sem barra de progresso. O áudio que a ferramenta gerar fica mudo, a não ser que um som ambiente ajude sem brigar com a voz. Depois vem a revisão quadro a quadro (seção 8.1), o render e a entrega.

**6. Entrega extra:** destino escolhido, quantos clipes foram gerados e quantos entraram, e a ferramenta usada e, no Higgsfield, o modelo de cada cena e os créditos gastos, e um arquivo de texto com os prompts de cada cena e a descrição fixa do personagem, pra ele refazer ou variar depois.