# Métricas diárias por anúncio e por peça

Esta é a fonte única do método das métricas diárias. A ferramenta é `ferramentas/metricas.py`. O dono é o `gestor-de-trafego`, pela skill `/trafego`.

As perguntas sobre o que mudou e o que decidimos ficam no histórico de aprendizado (`referencias/aprendizado.md`). Aqui ficam os números de cada dia, que se ligam àquele histórico pelo nome ou ID do anúncio, pelo destino e pela data.

## 1. Onde ficam os dados (o repositório público não guarda número real)

| O quê | Onde |
|---|---|
| Implementação, modelos e exemplos fictícios | este repositório (`ferramentas/metricas.py`, `exemplos/metricas/`) |
| Métricas reais, IDs de conta, campanha e anúncio, vendas e histórico financeiro | repositório **privado** `RafaelMarutaka/agencia-de-ofertas-dados`, clonado ao lado deste (`../agencia-de-ofertas-dados`) |
| Pastas das ofertas reais (histórico de aprendizado, linha do tempo, leituras) | `ofertas/<id>/` local + cópia no repositório privado (`python ferramentas/dados.py salvar`) |
| Token da Meta | `privado/config.json` (`meta_ads.token`) ou variável `META_ACCESS_TOKEN`; nunca em repositório |

- **Onde a ferramenta procura a pasta de dados:** a variável `AGENCIA_DADOS`, depois `dados.pasta` no config, depois `../agencia-de-ofertas-dados`, depois `privado/dados`. A última só vale nesta máquina.
- **O que confere se está tudo salvo:** `python ferramentas/dados.py onde`. Ele diz se a pasta é git com remoto, ou seja, se sobrevive ao fechamento da sessão.
- **Fim do dia:** `python ferramentas/dados.py salvar` faz commit e push no repositório privado.
- **Sessão nova:** clone o repositório privado ao lado deste e rode `python ferramentas/dados.py restaurar`.
- **Comprador:** nunca é gravado como nome, e-mail ou telefone. A importação guarda só um hash curto, que serve para contar comprador único.
- **O que não entra em nenhum dos dois repositórios:** conversa bruta e comprovante.

## 2. Uma linha por dia × anúncio × fonte, com versões

| Tipo | Chave | Fonte |
|---|---|---|
| `meta_dia` | dia, conta, anúncio, asset (quando a Meta detalha) | API da Meta (`sincronizar`) ou CSV do Gerenciador (`importar-meta`) |
| `meta_periodo` | início, fim, nível, ID | alcance e impressões do período, consultados nesse nível |
| `leona_dia` | dia, anúncio | conversas atribuídas ao anúncio |
| `utmify_dia` | dia, anúncio | vendas e receita reportadas pela Utmify |
| `venda` | fonte, pedido, item | checkout: status, método, valor, taxa, reembolso, anúncio (ou desconhecido) |
| `player_dia` | dia, vídeo, anúncio | player da VSL: visitas, carregou, plays, alcance por segundo, compras com e sem play |
| `anuncio` | ID do anúncio | criativo, IDs de vídeo e imagem, se é dinâmico, peças, destino |
| `peca` | `P-` + hash do arquivo | arquivo, versão, IDs de vídeo na Meta e **a leitura do criativo** |

- **Toda linha guarda contagens e valores, nunca taxa ou média:** gasto, impressões, cliques no link, cliques (todos), reproduções, 3 s, ThruPlay, 25/50/75/95/100%, conversas, páginas carregadas, checkouts, compras e receita.
- **Contexto de cada linha:** conta, campanha, conjunto, anúncio, criativo, oferta, mercado, moeda, fuso, janela de atribuição, destino, as versões de flow, página, VSL e checkout no ar naquele dia (tiradas do histórico da oferta), e as peças.
- **Importar de novo não duplica.** Se nada mudou, a linha conta como "igual". Se mudou (compra atrasada, OXXO confirmado, reembolso, ajuste da Meta), entra uma **revisão** com o antes e o depois, e a versão anterior continua guardada.
- **Isso responde duas perguntas:**
  - "qual é o resultado consolidado hoje?" usa a última versão;
  - "o que tínhamos quando decidimos?" usa `ate_coleta` = momento da decisão, e é o que o `abandono` mostra.
- **Dado indisponível não é zero:**
  - coluna ausente ou fonte não importada = `None`;
  - coluna presente e vazia no CSV, ou campo pedido à API e ausente na resposta, = 0 (é assim que a Meta registra "nenhum");
  - anúncio de imagem tem métrica de vídeo **inaplicável**: `None`, mais a lista `inaplicavel`.
- **Fonte, fuso, moeda, janela e horário da coleta ficam em cada versão.** As vendas são convertidas para o dia no fuso da oferta, o mesmo da conta de anúncio.

## 3. Por anúncio e por peça

- **Por anúncio:** cada ID é aberto separado, com público (conjunto), período, destino e conta. O mesmo vídeo em três anúncios gera três linhas.
- **Por peça:**
  - Soma os anúncios em que a peça aparece **sozinha** e as linhas por asset, quando a Meta as fornece (`video_asset`, `image_asset`).
  - Anúncio dinâmico, ou com várias peças, que só tem resultado do anúncio inteiro fica fora da soma da peça e aparece listado à parte. **Nunca se atribui o resultado inteiro a cada vídeo.**
  - Venda não tem asset. No nível de asset, a compra confirmada não é dividida.
- **Filtros:** `--conta`, `--pais`, `--canal`, `--destino`, `--de`, `--ate`. Moedas diferentes nunca se somam: viram linhas separadas.
- **O mesmo arquivo em outra conta** tem outro ID de vídeo. A peça guarda todos os IDs (`--meta-video-id` repetido) e é identificada pelo hash do arquivo.

## 4. Fórmulas (sempre somando contagens do período)

| Métrica | Fórmula |
|---|---|
| CPM | gasto ÷ impressões × 1000 |
| CTR de link | cliques no link ÷ impressões (≠ CTR geral = cliques todos ÷ impressões) |
| CPC de link | gasto ÷ cliques no link |
| Gancho | reproduções de 3 s ÷ impressões |
| ThruPlay | ThruPlays ÷ impressões |
| Retenção 25…100% (vídeo do anúncio) | visualizações até X% ÷ reproduções do vídeo |
| Tempo médio assistido | média ponderada pelas reproduções |
| Página carregada | visualizações da página de destino ÷ cliques no link (clique não é carregamento) |
| Custo por conversa (X1) | gasto ÷ conversas (Leona quando houver; senão Meta; a fonte aparece) |
| Compras usadas | compradores únicos confirmados no checkout com anúncio identificado; sem vendas importadas, Utmify; senão Meta (a fonte aparece) |
| CPA / custo por comprador | gasto ÷ compras usadas; zero compras = **sem valor calculável** (o gasto continua visível) |
| Receita líquida | recebida (aprovadas + reembolsadas) − taxas − reembolsos |
| Margem de contribuição | receita líquida − custo variável por venda × compradores − gasto |
| ROAS | receita líquida ÷ gasto (origem da receita: checkout) |

- Ranking de 7 dias: CTR = Σ cliques ÷ Σ impressões, CPA = Σ gasto ÷ Σ compras. **Nunca** média simples das taxas diárias.
- Alcance não se soma entre dias nem entre anúncios. Frequência e alcance consolidados só saem de `meta_periodo`, consultado no mesmo período e nível.
- Bump e upsell somam receita, mas não somam comprador. Pendente dentro da janela de confirmação, como OXXO, aparece separado e não é perda.
- Venda confirmada sem vínculo confiável com anúncio entra no total da oferta, com origem "desconhecido", e nunca num anúncio.

## 5. Três retenções diferentes
1. **Vídeo do anúncio na Meta:** gancho, ThruPlay e 25…100%. Mostra se o anúncio segura quem rola o feed. Use `gancho`.
2. **VSL no player da página:** separada por versão do vídeo publicado. A base é dita sempre: visitas, quem deu play ou quem chegou ao trecho anterior. Use `funil`.
3. **Compra confirmada no checkout:** é o resultado. Compra sem play conta no checkout e não na VSL.

## 6. Ler a evolução de um anúncio (`diario`, `historia`)
- **Base:** os 3 primeiros dias com entrega. Um **sinal** é o primeiro dia a partir do qual CPM, CTR de link ou conversão ficam 25% ou mais longe da base, na janela de 3 dias que começa nele e na seguinte.
- **Conversão:**
  - Só entra quando a base tem 3 compras ou mais e a diferença em compras passa da variação normal. Isso evita chamar de mudança uma compra a mais.
  - No X1, a conversão é conversa → comprador. No Direct, clique no link → compra.
- **Como cada padrão orienta a investigação:**
  - CPM subiu com CTR estável: leilão ou público. Ver frequência do período e concorrência.
  - CTR caiu com CPM estável: o anúncio perdeu força com quem vê.
  - Cliques no mesmo ritmo e conversão caiu: depois do clique (página, VSL, checkout, flow, pagamento).
- **Marcas nos dias:**
  - erro do histórico da oferta, do início até a correção (por exemplo, "botão do Premium abria o Básico");
  - mudanças e versões perto do sinal, com quantos dias antes ou depois;
  - pouca entrega (gasto do dia abaixo de 30% da mediana do próprio anúncio).
- **Sinal não é causa.** Causa só com evidência: erro confirmado, conferência no celular, dado da fonte.

## 7. Rankings honestos
- Sempre informam critério, período, gasto total, volume de compras e a fonte da compra.
- **Evidência:**
  - 1 ou 2 compras = pouca;
  - 3 ou 4 = razoável;
  - 5 ou mais = boa;
  - "gasto < 2× CPA alvo" é avisado à parte.
- O primeiro lugar com pouca evidência ganha um aviso: "posição numérica, não evidência pra receber mais verba".
- Anúncio com gasto e zero compra aparece com o gasto visível e o CPA "— (sem compra)".
- **"Qual foi o melhor?"** usa o objetivo do acompanhamento (`--objetivo`) e diz qual é:
  - sem objetivo registrado, no X1 o critério é o custo por comprador;
  - sem objetivo registrado, no Direct o critério é o CPA.

## 8. Rotina
1. **Uma vez por oferta:**
   - `metricas.py acompanhar <oferta> --conta act_... --campanha ... --mercado --moeda --fuso --canal --destino [--destino-campanha ID=vsl] --objetivo --cpa-alvo --custo-variavel --janela 7d_click_1d_view --dias-reconsulta 7 --prazo-confirmacao-dias 3 --desde <1º dia>`;
   - a campanha é a que o Rafael criou; a agência não cria nem altera campanha.
2. **Primeira vez:**
   - `metricas.py sincronizar --oferta <id>` importa o histórico acessível desde `--desde` (padrão: 90 dias) e mostra o período coberto;
   - sem token, use a exportação CSV do Gerenciador (nível Anúncio, detalhamento por Dia) em `entrada/meta/` do repositório privado.
3. **Todo dia:**
   - `metricas.py sincronizar` baixa os dias que faltam e **reconsulta** os últimos dias da janela de atribuição mais o prazo de confirmação;
   - também importa os arquivos novos de `entrada/leona`, `entrada/utmify`, `entrada/checkout` e `entrada/player`;
   - depois rode `python ferramentas/dados.py salvar`.
4. **Conferir:**
   - `metricas.py status` mostra a última sincronização boa, o período coberto, os dias pendentes, os dias a reconsultar e a última falha;
   - o índice da oferta e o escritório mostram o mesmo resumo.
5. **Leitura semanal:** `metricas.py para-leitura --oferta <id> --de D --ate D [--destino vsl]` grava `13-resultados/<período>-metricas.json`, e `trafego.py ... --salvar --registrar` leva a leitura ao histórico de aprendizado.

## 9. O que cada agente faz
- **gestor-de-trafego:** acompanha, sincroniza, confere status, monta leituras, responde ranking, comparar, diário, funil e X1. Registra decisões no histórico com `aprendizado.py decidir` e `--anuncio`.
- **criativos:**
  - registra cada arquivo com `peca registrar` (hash do arquivo e IDs de vídeo da Meta) e faz **uma leitura por versão** com `peca ler` (primeiro frame, primeira frase, tipo de gancho, produto aparece em, demonstração, CTA, marcos);
  - liga os anúncios com `anuncio <id> --peca`;
  - a leitura vale para todos os anúncios da mesma peça.
- **GPS:** objeções e feedback real de compradores (`gps_contagem.py --objecoes`) ao lado do funil. Abandono de página é hipótese, não objeção.
- **pesquisador de mercado:** uma referência externa pertinente quando os números levantam dúvida. É hipótese, não regra.
- **CEO:** `aprendizado.py proximos` já inclui "recuperar uma informação" quando as métricas estão atrasadas ou a sincronização falhou. Combina isso com os números de `ranking`, `diario` e `abandono` e recomenda até 3 ações.
