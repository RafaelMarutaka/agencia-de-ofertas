## Formulário da criação nova

Para criação nova, reaproveite os detalhes do mesmo lote. Mostre no chat principal as opções preenchidas e peça apenas escolhas ainda abertas antes do roteiro. Não repita o formulário em outra etapa. Variações de peças validadas seguem referencias/variacoes.md diretamente.

1. Chamar `mcp__visualize__read_me` com o módulo `elicitation`, em silêncio (não narrar).
2. Escrever uma frase curta avisando que o formulário vem a seguir.
3. Chamar `mcp__visualize__show_widget` com o HTML abaixo exatamente como está (title `formulario_criativos_black`). Não reescrever, não tirar nem acrescentar campos.
4. Parar e esperar. As respostas chegam numa mensagem dele que começa com "Detalhes do criativo". Usar como briefing da base, sem perguntar de novo o que veio. País só vale quando Mercado = LATAM. Mercado "Outro" = produzir pela base LATAM, com pesquisa, roteiro e voz no idioma e no país que ele digitou (transcriação), e avisar isso numa linha. Dor vazia = pesquisar. Estrutura = AIDA por padrão, 4 blocos ou 7 movimentos conforme a escolha. Quantidade = total de anúncios, com um subpúblico e ângulo por peça. Se faltar a seleção dos grupos, proponha a partir do GPS. Modo = "Variar criativo validado" → seção 11, com os tipos marcados e o vencedor indicado (C1H1 etc.); dor, estrutura e duração em branco não se aplicam e não precisam ser perguntados. Modo = "Criativo de IA" → seção 10; a ferramenta marcada em "Onde gero os vídeos de IA?" vai pra base junto com o briefing (o Higgsfield está parado enquanto ele estiver sem créditos, então a base gera no Google Flow). Destino: Página da VSL = VSL, Página de vendas = LP (TSL). Pagamento sempre no checkout da página. Arquivos enviados chegam anexados à conversa. Observações = ordem do operador pro criativo: layout (tela dividida, UGC cortado embaixo, elemento em cima etc.), o que tem que aparecer e qualquer pedido fora das opções. Vale pra todos os criativos do lote e vai pra base como parte do briefing; referência anexada serve pra copiar a estrutura e o layout, não o conteúdo. Se uma observação bater numa regra fixa (sem preço, nada inventado, limites da Meta), siga a regra e avise numa linha.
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
        <button type="button" class="elicit-pill" data-value="WhatsApp X1">WhatsApp X1</button>
        <button type="button" class="elicit-pill" data-value="Página de vendas (Saiba mais)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-shopping-cart" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">Página de vendas</span></button>
        <button type="button" class="elicit-pill" data-value="Página da VSL (Saiba mais)" style="border-radius:12px; padding:10px 14px; display:flex; gap:8px; align-items:center; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-player-play" style="font-size:18px" aria-hidden="true"></i><span style="font-size:13px; font-weight:500">VSL</span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Quantos criativos? Um subpúblico e um ângulo por anúncio</label>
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
        <button type="button" class="elicit-pill" data-value="AIDA com hook de 10s" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-target-arrow" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">AIDA · até 10 s e 2 CTAs (padrão)</span></span></button>
        <button type="button" class="elicit-pill" data-value="7 movimentos" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:200px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-target-arrow" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">7 movimentos · 2 CTAs</span></span></button>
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
      <label class="elicit-question">Quais subpúblicos e ângulos quer testar? Em branco, uso a pesquisa da oferta.</label>
      <textarea class="elicit-textarea" data-name="subpublicos" placeholder="Um por linha. Exemplo: confeiteiras no primeiro lote — acertar o ponto"></textarea>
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
