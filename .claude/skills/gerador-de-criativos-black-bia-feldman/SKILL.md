---
name: "gerador-de-criativos-black-bia-feldman"
description: "Criativos Bia Feldman na versão BLACK: método da Bia com copy agressiva do arquiteto-de-copy-black, pro Brasil ou LATAM à escolha, produzidos pela base-gerador-de-criativos ou pela base-gerador-de-criativos-latam. Use quando pedir criativo Bia black ou mais agressivo. Chamada sozinha abre um formulário."
---

# Gerador de Criativos Black Bia Feldman

É a `gerador-de-criativos-bia-feldman` com a copy trocada pela `arquiteto-de-copy-black`. O método da Bia continua decidindo **qual dor, qual gancho, qual cena de abertura e em que ordem**. O que muda é a voz: em vez de acolher e tirar a culpa, a fala **confronta o hábito** de quem assiste, mostra o custo de continuar igual e segura a pressão até o CTA. A produção (edição, voz, HyperFrames, áudio, render) é a de uma das duas skills base, e o Rafael escolhe qual.

Agressivo aqui é conflito detalhado e concreto, nunca insulto, mentira, medo inventado ou ataque à pessoa.

## Chamada sozinha: abrir o formulário

Vale só quando a skill é chamada sem nenhum texto junto (o Rafael digitou apenas o comando). Qualquer texto junto, mesmo curto, segue o fluxo normal abaixo e pergunta só o que faltar.

1. Chamar `mcp__visualize__read_me` com o módulo `elicitation`, em silêncio (não narrar).
2. Escrever uma frase curta avisando que o formulário vem a seguir.
3. Chamar `mcp__visualize__show_widget` com o HTML abaixo exatamente como está (title `formulario_criativos_black_bia_feldman`). Não reescrever, não tirar nem acrescentar campos.
4. Parar e esperar. As respostas chegam numa mensagem dele que começa com "Detalhes do criativo". Usar como briefing da base, sem perguntar de novo o que veio. País só vale quando Mercado = LATAM. Mercado "Outro" = produzir pela base LATAM, com pesquisa, roteiro e voz no idioma e no país que ele digitou (transcriação), e avisar isso numa linha. Dor vazia = pesquisar. Estrutura = "4 blocos BLACK" (seção 4) ou "AIDA com hook de 10s" (seção 4.1); "Você decide" = escolher pela oferta e dizer qual e por quê em meia linha na aprovação dos roteiros. Quantidade = número de criativos, cada um com dor ou gancho diferente (na AIDA, cada um com um micro público diferente). Modo = "Criativo de IA" → seção 10, gerando na ferramenta marcada em "Onde gero os vídeos de IA?" (Google Flow → 10.4A; Higgsfield → 10.4B). Se não marcou, perguntar só isso. Destino: WhatsApp = X1, Página da VSL = VSL, Página de vendas = LP. Entrega e pagamento: X1 = venda na conversa; Checkout = pagamento no checkout da página. Arquivos enviados chegam anexados à conversa. Observações = ordem do Rafael pro criativo: layout (tela dividida, UGC cortado embaixo, elemento em cima etc.), o que tem que aparecer e qualquer pedido fora das opções. Vale pra todos os criativos do lote e vai pra base como parte do briefing; referência anexada serve pra copiar a estrutura e o layout, não o conteúdo. Se uma observação bater numa regra fixa (sem preço, nada inventado, limites da Meta), siga a regra e avise numa linha.
5. Se vier "(Skipped the form...)", perguntar em texto, numa mensagem curta, só mercado, produto e destino.
6. Se `mcp__visualize__show_widget` não existir na sessão, fazer as mesmas perguntas em texto, numa lista curta numerada.

```html
<h2 class="sr-only">Formulário do gerador de criativos Black Bia Feldman: mercado, modo de produção, produto, destino, condições, quantidade, estrutura da copy, duração, dor, material e observações.</h2>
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
})();
</script>
```

## 0. Pra onde vai o criativo (escolha do Rafael, antes de tudo)

| Escolha | Skill base | Idioma e pesquisa |
|---|---|---|
| 🇧🇷 **Brasil** | `base-gerador-de-criativos` | Português do Brasil, pesquisa em PT-BR |
| 🌎 **LATAM** | `base-gerador-de-criativos-latam` | Espanhol do país escolhido (México, Colômbia, Argentina, Peru, Chile, neutro LATAM...), pesquisa naquele idioma e país, tradução PT-BR pra conferência |

- Se a mensagem dele já diz o mercado, não pergunte: use.
- Se não diz, pergunte **na mesma pergunta do briefing da base** (sem parada extra), de preferência com AskUserQuestion: Brasil ou LATAM; se LATAM, qual país. Pode marcar como recomendado o mercado onde a oferta costuma rodar, mas quem decide é ele.
- Carregue **só** a base escolhida, com a ferramenta Skill, e siga ela inteira. Nunca misture as duas.
- Mesmo criativo pro outro mercado = rodada nova com a outra base, pesquisa e roteiro refeitos no idioma e país (transcriação, nunca tradução literal).

## Como esta skill se apoia nas outras

- **Produção:** a base escolhida no passo 0, inteira (briefing, montar do zero ou só editar, voz, HyperFrames, áudio, conferência, render, entrega). Na LATAM, o passo 0.5 dela (país, variante, moeda) e o resumo anti-IA em espanhol valem aqui também.
- **Copy: SEMPRE pela `arquiteto-de-copy-black`.** As bases mandam usar a `arquiteto-de-copy`. **Nesta skill, onde a base disser `arquiteto-de-copy`, use `arquiteto-de-copy-black`** (roteiro de narração, variação de gancho, nova voz, Texto principal + Título + Descrição + copy geral). Carregue ela com a ferramenta Skill antes de escrever qualquer linha e passe o briefing do jeito que a base ensina (Formato 1 pra roteiro, Formato 2 pra texto do anúncio, destino X1 ou Direct Response, idioma e país na LATAM) mais a ficha Bia Black (passo 3). Nada de copy escrita por fora.
- **Duração:** quem decide é você, pelo que fica melhor pra copy e pro criativo. Se o Rafael pediu uma duração, use a dele. Se não pediu, escolha a que deixa o criativo melhor, sempre acima de 30s e no máximo **3 minutos**, sem encher linguiça. Passe a duração escolhida pro Arquiteto BLACK como a duração pedida (ele aceita qualquer número inteiro a partir de 30s), com a contagem de palavras proporcional à tabela dele, usando a linha de 120s como base pras durações maiores. Os tempos dos blocos (passo 4) escalam com a duração. Acima de ~90s, a edição segue o que a base manda pra vídeo longo.
- **Quem manda em quê:** esta skill decide a dor, o gancho, a cena de abertura e a ordem dos blocos. O Arquiteto BLACK decide a voz (confronto, ponte + conector, fricção até o CTA) e as regras fixas da oferta (sem PDF, sem preço, sem bônus). A base decide todo o resto: só 1080x1920, CTA conforme destino e botão, sem música de fundo, sem barra de progresso, metadados reais, modo só editar preservando o vídeo, texto humanizado, nada inventado.
- **VSL (LATAM):** o método da Bia é pra criativo de anúncio. VSL longa segue o fluxo de VSL da base LATAM, com a copy pelo Arquiteto BLACK se ele pedir a versão black.
- Se uma das skills não carregar, avise numa frase e pergunte se segue mesmo assim.

## Por que o método funciona (e o que muda no BLACK)

- **O feed é um transe.** A pessoa rola no automático. O papel dos primeiros segundos é acordar, não vender.
- **O gancho vale 80% do resultado.** Se ela não passa dos 5 primeiros segundos, a oferta não foi vista.
- **A primeira frase é a segmentação.** Ela decide quem para e ajuda a Meta a decidir pra quem entrega.
- **Compra pela emoção, justifica com a lógica.** A pessoa compra o fim de uma frustração pequena e diária.
- **Perder dói mais que ganhar.** No BLACK isso vira o motor: o custo concreto de continuar igual (tempo, dinheiro, material, imagem) aparece antes do produto.
- **Uma dor por vídeo.** Dores diferentes viram criativos diferentes.
- **Confrontar o hábito, nunca a pessoa.** A Bia ensina que apontar defeito na cara ("você está...") fecha o cérebro. O BLACK não contraria isso: ele confronta **o que a pessoa faz** (o hábito, a cena, a escolha), em segunda pessoa, e nunca **o que ela é** (corpo, idade, dinheiro, saúde, crença, competência). "Você chama o marceneiro sem saber o que pedir" é confronto de hábito. "Você é desorganizada" é ataque à pessoa e está proibido.

## Ordem do trabalho

0. Mercado: Brasil ou LATAM (passo 0), junto com o briefing.
1. Carregue a base escolhida e levante o briefing dela (só o que falta).
2. Pesquise a dor e minere ganchos, no idioma e no país do mercado.
3. Monte a ficha Bia Black de cada criativo.
4. Roteiro pelo Arquiteto de Copy BLACK, com a ficha.
5. Escolha a cena de abertura e os clipes e gere as imagens no ChatGPT (seção 5.1). No modo criativo de IA, siga a ordem da seção 10.
6. Produza pela base. Antes do render final, faça a revisão quadro a quadro (seção 8.1). Ela é obrigatória.
7. Conferência extra Bia Black, junto com a da base.
8. Entregue como a base manda, com a ficha resumida.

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
- O que a Bia fala de ego é pista pra busca, não fato.
- A dor vira uma **cena cotidiana específica** (lugar, hora, gesto) em que o hábito acontece, não um adjetivo. Na LATAM, plausível naquele país.

## 2. Mineração de ganchos

Igual à Bia: YouTube (título + thumbnail mais vistos), cortes de podcast e especialistas (frases contraintuitivas e polêmicas), Biblioteca de Anúncios da Meta no país do mercado. 3 a 5 buscas, no idioma do mercado. Leve o **padrão**, nunca a frase. Anúncio ativo não prova que vende. Sem pesquisa possível, siga e avise.

No BLACK, procure especialmente ganchos de **quebra de crença**, **erro inocente** e **contraste**, que já nascem com conflito.

## 3. Ficha Bia Black (uma por criativo)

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
PONTE + CONECTOR: a frase que liga o medo à necessidade + "É pra isso que existe o [nome]" (ou outro conector)
AÇÃO COM O PRODUTO: o que a pessoa faz com ele na prática (fato da oferta)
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

Gancho de panfleto é proibido ("Olá", "Você sofre com...?", "Quer aprender...?", "Veja até o final" e equivalentes em espanhol). Também proibidos os vetados pelo Arquiteto BLACK: "sabia que", "imagine".

## 4. Roteiro em 4 blocos, voz BLACK (pelo Arquiteto de Copy BLACK)

A ordem da Bia continua, mas cada bloco ganha a voz do BLACK. Tempos de referência em 45s; em duração maior, escale e use o tempo extra pra aprofundar a cena, somar um segundo custo ou quebrar uma objeção.

| Tempo (45s) | Bloco | O que a fala faz no BLACK |
|---|---|---|
| 0 a 3s | 1. Gancho | Concreto e incisivo, quebra o transe com conflito. |
| 3 a 22s | 2. Confronto (era a "Conexão") | A cena do hábito **em segunda pessoa** e o agravamento: custo, constrangimento, contradição. **Sem consolo, sem "não é culpa sua", sem desculpa.** Confronta o que a pessoa faz, nunca o que ela é. |
| 22 a 30s | 3a. Ponte + conector (era o início do "Novo caminho") | Uma frase curta que liga o medo/custo à necessidade ("Pra não errar no projeto, a referência certa tem que vir antes do marceneiro."), e o produto entra com conector e nome real ("É pra isso que existe o [nome]."). Nada de "tirar a culpa": o jeito antigo continua sendo escolha dela, e o produto é a escolha nova. |
| 30 a 39s | 3b. Ação + futuro | O que ela faz com o produto, em ação que se vê, e a cena do depois em contraste com a do bloco 2. |
| 39 a 45s | 4. Fricção + CTA | Uma linha incisiva ("Salvar foto de cozinha gigante não aumenta a sua.") e o CTA com o nome do botão do destino. A pressão está na linha de fricção, não no CTA: nada de urgência falsa, "só hoje" ou "compre agora". |

- ~55 a 65% do roteiro antes de citar o produto, em qualquer duração.
- **Reciprocidade:** se o entregável permitir, uma dica de verdade dentro do vídeo continua valendo. No BLACK ela entra como contraste ("você faz X; o certo é Y") e o CTA aponta pro resto.
- **Loops:** gancho que abriu pergunta fecha antes do CTA.
- Na LATAM: contagem de palavras do espanhol, tratamento e botão do país, como a base manda, e tradução PT-BR embaixo.
- A copy do anúncio (Texto principal, Título, Descrição, copy geral), quando ele pedir, sai pelo Arquiteto BLACK com a mesma dor única da ficha e o mesmo idioma.

### 4.1 Opção: hook de 10s por micro público + AIDA, voz BLACK (testada, deu bom)

Estrutura alternativa aos 4 blocos. Funcionou no Atlas 120 · Massoterapia Chinesa (nov/2026), nas versões normal e BLACK. Use quando ele pedir ("AIDA", "hook de 10 segundos", "micro públicos", "a estrutura que deu bom") ou ofereça junto com os 4 blocos na pergunta do briefing. Quem escolhe é ele. Se ele não estiver acompanhando, siga a que ele usou por último naquela oferta.

| Bloco | O que a fala faz no BLACK |
|---|---|
| 1. HOOK (~10s, ~30 a 36 palavras em PT-BR, ~33 a 40 em espanhol) | Um micro público diferente por criativo, chamado pelo hábito e nunca por rótulo ou atributo pessoal. Junta três forças: **contraintuitivo** (o que ele faz "certo" é o problema), **curiosidade** (abre uma pergunta que o vídeo fecha) e **segredo antigo** (só quando a oferta tem origem tradicional ou histórica real; nunca inventar história, data ou mestre). Em segunda pessoa, incisivo, terminando numa frase que puxa a primeira cena do body. |
| 2. BODY (Interesse e Desejo) | O confronto da cena do hábito e o custo, sem consolo; ponte + conector; o produto pelo nome e o **entregável mostrado por dentro, bem tangível, por 5 a 20s no mínimo** (deu bom com ~25 a 40s), em ação que se vê; o futuro em contraste com a cena do começo. |
| 3. CTA 1 | Uma linha de fricção e a chamada com o nome do botão do destino: "Clique em Saiba mais" pra página de vendas; "Toque em Enviar mensagem" pra WhatsApp ou Direct. |
| 4. PÓS-CTA | "Além de você aprender [o que o produto principal ensina], você vai descobrir [mais uma coisa real do próprio produto principal que ainda não foi dita]". Só itens do produto principal, nunca bônus (regra fixa). |
| 5. CTA FINAL | Curto, com o nome do botão de novo. Sem urgência falsa. O CTA da tela fica no ar do CTA 1 até o fim. |

- **Duração:** pode ir até 3 minutos (os que deram bom ficaram entre 82 e 98s; passar de 2 min só quando a dor, o entregável ou as objeções pedirem, nunca pra encher). O gancho continua nos primeiros ~10s; ~55 a 65% de tensão antes do produto continua valendo.
- **Entregável:** como o lead vai receber de verdade. Se for app ou página, a versão mobile 9:16 dentro de um celular. Tela rolando segue a regra 0 da base (edição compacta, página visível).
- **Vários criativos:** cada um com micro público e gancho diferentes. Na leva seguinte, quando um vencer, siga o "Teste de gancho com o body vencedor" da base.
- **Pro Arquiteto BLACK:** Formato 1, a duração escolhida, os 5 blocos acima na ordem, o micro público de cada gancho e a lista do que o pós-CTA pode citar (só itens reais do produto principal). A auditoria BLACK dele continua valendo.
- **Conferência extra:** gancho em até ~10s; micro públicos diferentes entre os criativos; segredo antigo só com base real; entregável na tela por pelo menos 5s; pós-CTA sem bônus; fricção antes do CTA 1; CTA 1 e CTA final com o nome do botão do destino.

## 5. Abertura visual: ovelha negra + efeito espelho

Igual à Bia, com um ajuste de tom:

- **Ovelha negra:** cena de vida real que destoa do feed (casa, luz comum, mão, bagunça de quem está fazendo), não comercial de estúdio.
- **Efeito espelho:** ação física que o público reconhece. No BLACK, prefira o gesto **do hábito em flagrante** (rabiscando na hora, procurando no celular no meio do atendimento, desfazendo o que fez errado) ao gesto de tristeza.
- Clipe do gancho escolhido por quebra de padrão e ação reconhecível. Clipe com cara de propaganda vai pro meio. Sem defeito de IA e com o primeiro frame forte (é a thumbnail).
- Na LATAM, a cena parece daquele país.
- Se nenhum clipe servir, siga com o melhor e descreva na entrega, em 1 a 2 linhas, a cena que valeria gerar.
- Card de gancho compacto, sem cobrir a ação nem o rosto.
- **Vídeo mudo:** o gancho entendido sem áudio, frase legível no frame 0, legenda desde a primeira palavra.
- **Selos e textos de tela:** podem carregar o confronto (frases do hábito e do custo), sempre tirados do roteiro aprovado, sem promessa nova.

## 5.1 Imagens do ChatGPT (sempre)

No modo montar do zero e no criativo de IA, todo criativo leva imagens geradas no ChatGPT pra ajudar na criação. Na base isso é opcional; aqui o Rafael pediu que sempre entre.
- Prompt, os dois caminhos (Codex CLI logado no ChatGPT dele ou ChatGPT no navegador logado) e conferência: siga a seção "Imagens complementares" da base.
- Gere pelo menos a cena do hábito em flagrante e a cena do futuro de cada criativo, a cena de abertura da ficha quando nenhum clipe entrega aquela ação, e o que mais o roteiro pedir. Faça tudo numa leva só, pra todos os criativos.
- No criativo de IA, gere também a imagem de referência do personagem (seção 10).
- Na LATAM, gente, casa e objetos com cara do país escolhido.
- Só entra imagem boa. Imagem com defeito é refeita ou fica de fora. Se nenhum caminho do ChatGPT funcionar, avise numa linha e siga com os clipes.
- No modo só editar, só gera se ele pedir.
- Mande a prancha das imagens antes de montar, como a base manda.

## 6. O que você não copia da Bia (e o que o BLACK não libera)

O BLACK é mais agressivo na voz, não nos fatos. Tudo da Bia sobre não inventar continua valendo:

| Recurso | O que você faz |
|---|---|
| Estatística de impacto ("90% das...") | Só número com fonte real ou dado do Rafael. |
| Prova social com número quebrado | Só número verdadeiro que ele informar. |
| "Pesquisadores descobriram...", mecanismo secreto | O motivo verdadeiro pelo qual o produto facilita, que está no entregável. |
| "Vão tirar esse vídeo do ar", indústria inimiga | Só escassez ou condição real. O "inimigo" é o hábito antigo (improviso, material solto, tentativa e erro), não uma conspiração. |
| Jaleco sem ser especialista, print montado | Autoridade mostrada de verdade: o entregável em uso e resultado real. |
| Apontar defeito pessoal (corpo, idade, dívida, saúde, crença, relacionamento) | Proibido, inclusive no BLACK. Confronte o hábito e a cena, nunca a pessoa. Anúncio que atribui característica pessoal a quem assiste costuma ser reprovado pela Meta. |
| Causalidade inventada ("por isso seu cliente sumiu") | Só cenário possível, nunca fato geral. |
| Promessa de saúde, renda, aprovação ou relacionamento | Só o que o produto entrega de fato. |
| Insulto, humilhação, ameaça, culpa religiosa | Proibido. "Mais agressivo" é mais cena e mais custo, nunca mais insulto. |

Se o Rafael pedir explicitamente um recurso com um dado dele (número real de vendas, condição real de prazo), use com o dado dele.

## 7. Modo só editar

A narração do vídeo dele não muda, como a base manda. O mercado define a base (se o vídeo for em espanhol, confirme o país). A camada Bia Black é:
- o gancho na tela tirado da fala, legível no frame 0, escolhendo a frase mais confrontadora que a narração já tem;
- selos com as frases de hábito, custo e ponte, não as genéricas;
- um **diagnóstico Bia Black** curto na entrega: tipo de gancho, se tem uma dor só, se abre com cara de panfleto, se entende no mudo, **se a narração consola ou absolve o lead, se o produto entra seco sem ponte, se o fechamento é mansinho**, e uma sugestão de regravação BLACK quando valer a pena.

Não reescreva nem regrave nada sem ele pedir. Se pedir, a regravação sai pelo Arquiteto BLACK.

## 8. Conferência extra (junto com a da base e com a auditoria do Arquiteto BLACK)

- O criativo foi produzido pela base do mercado escolhido, com idioma, voz, moeda e botão batendo com esse mercado.
- A copy saiu pela `arquiteto-de-copy-black`, e a auditoria BLACK dela passou.
- Duração acima de 30s e no máximo 180s, com contagem batendo.
- A primeira frase não é cumprimento, pergunta de panfleto, "veja até o final", "sabia que" nem "imagine".
- Uma dor só, contada como cena do hábito em segunda pessoa.
- Nenhum consolo, absolvição ou "não é culpa sua" depois da cena.
- Ponte + conector antes do produto; o produto não entra seco.
- Linha de fricção depois da oferta; fechamento não é mansinho.
- Tirando o som, os 3 primeiros segundos fazem sentido.
- A abertura tem cara de vida real e mostra o hábito em flagrante quando possível.
- Nenhuma frase ataca a pessoa nem atribui característica pessoal (saúde, dinheiro, idade, corpo, crença).
- Todo loop aberto foi fechado.
- Nada inventado: estatística, pesquisa, prova social, escassez, autoridade, causalidade.
- Regras fixas da oferta na fala e na tela (sem PDF, sem preço, sem bônus).
- O CTA usa o nome do botão do destino, sem urgência falsa.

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

Siga a entrega da base e acrescente, em poucas linhas por criativo: o mercado, a duração escolhida, a dor única e o nível, o hábito confrontado, o tipo de gancho, a ponte + conector usados, a cena de abertura (e a cena sugerida pra gerar, se a ideal não existia) e o que ficou de fora por falta de dado real. Como próximo passo, ofereça uma coisa só, de preferência a variação de gancho pro mesmo corpo de vídeo.

## 10. Modo criativo de IA (Google Flow ou Higgsfield + Arquiteto de VSL)

Criativo de historinha feito com vídeo de IA: um personagem preso no hábito da ficha, o custo de continuar igual, o novo caminho e a cena do futuro, com narração no estilo de anúncio de VSL e voz BLACK. Entra quando ele escolher esse modo no formulário ou pedir "criativo de IA", "historinha com IA" ou "faz no Flow" / "faz na Higgsfield". A ferramenta vem do formulário; se ele não disse, pergunte só se é Google Flow ou Higgsfield. Pesquisa da dor, mineração de ganchos e ficha (seções 1 a 3) continuam valendo.

**1. Destino: quem decide é o Rafael.** Antes de escrever, confirme pra onde vai: **X1** (WhatsApp ou Direct, botão "Enviar mensagem"), **VSL** (página com a VSL, "Saiba mais") ou **LP** (página de vendas, "Saiba mais"). Se a mensagem ou o formulário já disser, use. Se não, pergunte junto com o briefing, sem marcar recomendado e sem deduzir.

**2. Copy pela `arquiteto-vsl`.** Neste modo a copy sai da `arquiteto-vsl` (no lugar da `arquiteto-de-copy-black`), no modo Anúncio pra VSL, carregada com a ferramenta Skill. Passe pra ela: a ficha Bia Black (dor única, hábito confrontado, gancho, cena de abertura, ponte + conector, ação com o produto, fricção final), a voz BLACK desta skill (confronto do hábito, custo de continuar igual, fricção antes do CTA, sem consolo), o destino escolhido, mercado e idioma, a duração e o formato historinha (um personagem só, contado em terceira pessoa ou por ele mesmo, cena a cena). O CTA segue a regra 6 dela: pra X1, "Enviar mensagem" sem prometer vídeo; pra VSL, "Saiba mais" e assistir é gratuito; pra LP, "Saiba mais" sem prometer vídeo que a página não tem. Agressivo pode, mentir não: as regras fixas e os limites da seção 6 valem igual (sem PDF, sem preço, sem bônus, nada inventado, dramatização nunca vira depoimento).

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