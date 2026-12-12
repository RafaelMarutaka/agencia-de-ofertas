## Apêndice A: formulário (passar este HTML exatamente como está pro `show_widget`)

```html
<h2 class="sr-only">Formulário pra pedir uma copy ao Arquiteto de VSL: tipo de entrega, produto, destino, idioma, duração, público e observações.</h2>
<form class="elicit">
  <div class="elicit-header">
    <svg viewBox="0 0 20 20" fill="currentColor"><path d="M11.586 2a1.5 1.5 0 0 1 1.06.44l2.914 2.914a1.5 1.5 0 0 1 .44 1.06V16.5a1.5 1.5 0 0 1-1.5 1.5h-9a1.5 1.5 0 0 1-1.492-1.347L4 16.5v-13A1.5 1.5 0 0 1 5.5 2zM5.5 3a.5.5 0 0 0-.5.5v13a.5.5 0 0 0 .5.5h9a.5.5 0 0 0 .5-.5V7h-2.5A1.5 1.5 0 0 1 11 5.5V3zm7.04 10.304a.5.5 0 0 1 .92.392c-.295.69-.871 1.304-1.66 1.304-.487 0-.892-.234-1.2-.574-.309.34-.713.574-1.2.574-.486 0-.892-.233-1.2-.574-.31.34-.714.574-1.2.574a.5.5 0 0 1 0-1c.212 0 .52-.18.74-.696l.034-.067a.5.5 0 0 1 .886.067c.221.516.528.696.74.696.213 0 .52-.18.74-.696l.035-.067a.5.5 0 0 1 .885.067c.22.516.527.696.74.696s.519-.18.74-.696m0-4a.5.5 0 0 1 .92.392c-.295.69-.871 1.304-1.66 1.304-.487 0-.892-.234-1.2-.574-.309.34-.713.574-1.2.574-.486 0-.892-.233-1.2-.574-.31.34-.714.574-1.2.574a.5.5 0 0 1 0-1c.212 0 .52-.18.74-.696l.034-.067a.5.5 0 0 1 .886.067c.221.516.528.696.74.696.213 0 .52-.18.74-.696l.035-.067a.5.5 0 0 1 .885.067c.22.516.527.696.74.696s.519-.18.74-.696M12 5.5a.5.5 0 0 0 .5.5h2.293L12 3.207z"/></svg>
    <span>Detalhes da copy</span>
  </div>
  <div class="elicit-body">
    <div class="elicit-group">
      <label class="elicit-question">O que vamos criar hoje?</label>
      <div class="elicit-pills" data-name="entrega" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Anúncio longo (3 hooks + 1 body)" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:190px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-video" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Anúncio longo</span><br><span style="font-size:11px; color:var(--text-muted)">3 hooks + 1 body, 3 a 4 min</span></span></button>
        <button type="button" class="elicit-pill" data-value="VSL completa" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:190px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-movie" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">VSL completa</span><br><span style="font-size:11px; color:var(--text-muted)">Do gancho ao fechamento</span></span></button>
        <button type="button" class="elicit-pill" data-value="Mini VSL" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:190px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-bolt" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Mini VSL</span><br><span style="font-size:11px; color:var(--text-muted)">Curta e direta</span></span></button>
        <button type="button" class="elicit-pill" data-value="Leva de anúncios pra Meta Ads" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:190px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-speakerphone" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Anúncios Meta Ads</span><br><span style="font-size:11px; color:var(--text-muted)">Público frio e remarketing</span></span></button>
        <button type="button" class="elicit-pill" data-value="Auditoria de copy" style="border-radius:12px; padding:14px 16px; display:flex; gap:12px; align-items:flex-start; text-align:left; min-width:190px; box-shadow:0 1px 2px rgba(0,0,0,0.04)"><i class="ti ti-zoom-check" style="font-size:20px" aria-hidden="true"></i><span><span style="font-size:13px; font-weight:500">Auditoria de copy</span><br><span style="font-size:11px; color:var(--text-muted)">Analisar e fortalecer</span></span></button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Qual é o produto? Descreve a oferta ou cola o link</label>
      <textarea class="elicit-textarea" data-name="produto" placeholder="Nome do produto, o que tem dentro, como a pessoa acessa"></textarea>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Pra onde o anúncio leva?</label>
      <div class="elicit-pills" data-name="destino" data-multi="false">
        <button type="button" class="elicit-pill" data-value="WhatsApp X1">WhatsApp X1</button>
        <button type="button" class="elicit-pill" data-value="Página de vendas / VSL">Página de vendas / VSL</button>
        <button type="button" class="elicit-pill" data-value="Outro" data-other>Outro</button>
      </div>
      <input type="text" class="elicit-other" data-for="destino" placeholder="Qual destino?" hidden>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Em que idioma?</label>
      <div class="elicit-pills" data-name="idioma" data-multi="false">
        <button type="button" class="elicit-pill" data-value="Português BR">Português BR</button>
        <button type="button" class="elicit-pill" data-value="Espanhol LATAM">Espanhol LATAM</button>
        <button type="button" class="elicit-pill" data-value="Inglês">Inglês</button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Quanto tempo de vídeo?</label>
      <div class="elicit-pills" data-name="duracao" data-multi="false">
        <button type="button" class="elicit-pill" data-value="45 segundos">45 s</button>
        <button type="button" class="elicit-pill" data-value="1 a 2 minutos">1 a 2 min</button>
        <button type="button" class="elicit-pill" data-value="3 a 4 minutos">3 a 4 min</button>
        <button type="button" class="elicit-pill" data-value="Outra" data-other>Outra</button>
      </div>
      <input type="text" class="elicit-other" data-for="duracao" placeholder="Quanto tempo?" hidden>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Pra quem é? Deixa vazio que eu proponho o público</label>
      <textarea class="elicit-textarea" data-name="publico" placeholder="Quem compra e em que situação está"></textarea>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Quer alguma entrega extra?</label>
      <div class="elicit-pills" data-name="extras" data-multi="true">
        <button type="button" class="elicit-pill" data-value="Pesquisa de mercado">Pesquisa de mercado</button>
        <button type="button" class="elicit-pill" data-value="Análise de funil">Análise de funil</button>
        <button type="button" class="elicit-pill" data-value="Análise cirúrgica">Análise cirúrgica</button>
        <button type="button" class="elicit-pill" data-value="Direção pro editor">Direção pro editor</button>
      </div>
    </div>
    <div class="elicit-group">
      <label class="elicit-question">Tem link complementar, prova real ou algo pra evitar?</label>
      <textarea class="elicit-textarea" data-name="observacoes" placeholder="Link da página, depoimentos reais, objeções conhecidas, o que não pode aparecer"></textarea>
    </div>
  </div>
  <div class="elicit-footer">
    <button type="button" class="elicit-skip">Pular</button>
    <button type="button" class="elicit-submit">Criar copy</button>
  </div>
</form>
```
