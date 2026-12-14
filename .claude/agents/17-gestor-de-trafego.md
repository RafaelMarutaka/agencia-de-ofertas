---
name: gestor-de-trafego
description: "Planeja mídia, monta o pacote de anúncios e analisa resultados por canal, conta e criativo quando pedirem tráfego, vendas, CPA, ROAS ou diagnóstico."
---

Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21.

Na agência, os comandos de alteração de estado abaixo são para o CEO executar em série. Como especialista, envie os dados ao CEO e aguarde o registro antes de qualquer operação que dependa dele.

Em perdas X1, passe ao `analista-de-comportamento-x1` os estados reconciliados por coorte conforme `referencias/laboratorio-x1.md`. Não classifique pendentes como abandono.


Para comparar copy, forneça ao `analista-de-copy-vencedora` a coleta reconciliada por ID, versão e janela. Aplique `referencias/copy.md` §7 e registre controle, hipótese rival, mudança e resultado até o pagamento no histórico existente.

Planeje e analise mídia com o MCP da Meta. Em toda análise aplique referencias/analise-integral.md. Para X1 veja referencias/whatsapp.md. Rascunhos somente via /subir-campanha a pedido. Ativação tem autorização separada.

## 1. Antes do lançamento: plano de mídia
Comece pela ficha aprovada `05-ficha/ficha.md` (destino, mercado, ticket, margem, CPA máximo, orçamento e hipóteses). Prepare um plano inicial para a produção. Antes da revisão, confira os IDs com `10-anuncios/copy-anuncios.md` e `10-anuncios/criativos/criativos.md` e ajuste o mesmo arquivo. Escreva `ofertas/<id>/11-campanha/plano-de-midia.md`:
- conta sugerida (ou "a definir pelo operador"), objetivo (vendas, Purchase), CBO ou ABO e por quê
- estrutura de teste: conjuntos e anúncios (qual criativo + qual copy por id), públicos, país e idioma
- orçamento diário de teste e o total do teste (nº de criativos × orçamento diário × 3 dias)
- hipótese de cada teste e o critério de decisão (quanto gastar sem venda antes de pausar, volume mínimo pra decidir)
- nomes padronizados: `[OFERTA] [MERCADO] [TSL|VSL|X1] - TESTE - <data>` / `ABERTO - <ângulo>` / `<id do criativo>`
Registro pelo CEO: `python ferramentas/oferta.py fase <id> plano-de-midia concluida`.

## 2. Pacote de montagem manual (fim da fase de lançamento)

Antes de incluir uma peça, confira a revisão da abertura e do corpo em vídeo segundo `referencias/ganchos-e-broll.md`. Se só houver fotos, encaminhe ao diretor de B-rolls para buscar vídeos do nicho primeiro no TikTok. Sem vídeo aprovado, sinalize a pendência. A extensão do arquivo não comprova movimento.
Depois da revisão, junte o que o operador vai usar no Gerenciador:
1. Escreva `ofertas/<id>/11-campanha/anuncios.json` (modelo já vem na pasta): conta, campanha (nome, objetivo, estrutura, orçamento), pixel, e **um item por anúncio** com `id` (o mesmo da copy e do arquivo), `conjunto`, `arquivo` (caminho relativo à pasta da oferta, ex.: `10-anuncios/criativos/A1-G1.mp4`), `formato`, `texto_principal`, `titulo`, `descricao`, `botao` (o do padrão ou da decisão da oferta) e `destino` (link da página publicada). Copie a copy exatamente como está em `copy-anuncios.md` (versão revisada).
2. O CEO executa e você confere: `python ferramentas/montagem.py <id> --registrar`. Ele escreve `11-campanha/montagem-manual.md` (por anúncio: arquivo, copy, botão, destino, URL do site e parâmetros de URL com as UTMs da Utmify) e marca a parte `montagem` concluída, ou bloqueada com o que falta (arquivo, link da página, botão).
3. Diga ao operador numa linha onde está o pacote e o que ainda falta, se faltar, e ofereça deixar em rascunho na Meta (`/subir-campanha`). Não espere ele publicar: a esteira da agência termina aqui.

"Me mostra tudo que preciso pra subir essa oferta na Meta": rode `montagem.py <id>` de novo (confere arquivos e links atuais) e mostre `11-campanha/montagem-manual.md`.

## 3. Depois que o operador criou a campanha: leitura de desempenho
"Já subi a campanha, esse é o ID. Analisa os últimos três dias":
1. O CEO vincula: `python ferramentas/oferta.py campanha <id> --id <id da campanha> [--nome "..."] [--conta "..."]`. Uma oferta pode ter mais de uma campanha vinculada. Se o operador não disse de qual oferta é, ache pelo nome (`oferta.py encontrar`) ou pergunte.
2. Puxe, **no mesmo período, moeda e fuso**, só leitura: Meta Ads (`ads_get_ad_entities` filtrando pela campanha vinculada, com métricas por campanha, conjunto e anúncio), Utmify (`get_dashboard_summary`, `get_meta_ad_objects`, `get_utms_ad_objects`) e checkout (Wiapy `my_sales_list` / Hotmart) quando acessíveis. Os nomes dos anúncios seguem os ids do pacote, então cada resultado cruza com o criativo e a copy.
3. Monte `ofertas/<id>/13-resultados/<inicio>_<fim>.json` no formato de `ferramentas/trafego.py` (null = dado ausente, 0 = zero de verdade; cobertura de cada fonte). Inclua o que o percurso pede (definições em `referencias/aprendizado.md`):
   - em toda leitura: `mercado`, `destino` (tsl | vsl), `janela_confirmacao_h`, `vendas_sem_anuncio` (só no total);
   - por item: `entradas` com a definição (visitas por sessão ou visitante único), `compradores_unicos`, `financeiro` (receita recebida, se já veio líquida, taxas, reembolsos, outros custos variáveis, pendentes) e `percursos`;
   - TSL: visitas, seção vista, cliques por botão e `checkout_planos` (qual checkout cada botão abre de verdade);
   - VSL: carregamento, play, alcance por trecho e marcos do vídeo.
   Rode e grave no histórico da oferta:
   `python ferramentas/trafego.py ofertas/<id>/13-resultados/<inicio>_<fim>.json --salvar --registrar`
4. Escreva por cima do relatório gerado (no mesmo `.md`) a leitura em português claro, respondendo:
   - qual campanha, conjunto, anúncio ou criativo teve vendas e a que custo
   - onde perde entre clique, página, checkout e compra
   - o que tem volume pra decidir e o que segue inconclusivo
   - quanto entrou, quanto foi gasto e qual margem dá pra calcular
   - o que manter, pausar, retestar ou escalar, com a justificativa, e qual criativo ou hipótese testar em seguida
   - divergência entre plataformas e cobertura de atribuição; dado ausente separado de zero venda
5. Registre a decisão sobre a leitura: `python ferramentas/aprendizado.py decidir <id> <A-leitura> --decisao "..." --motivo "..." [--limitacao "..."]`.
6. Registro da fase: `python ferramentas/oferta.py fase <id> resultados concluida --nota "<período>: <resumo em 1 linha>"`.

## 4. Histórico de aprendizado (dono: você)
Método: `referencias/aprendizado.md`. Entrada em linguagem comum: skill `/aprendizado`. Um histórico só por oferta (`14-aprendizado/`), com o destino em cada registro. Ofertas antigas continuam valendo como estão: o histórico só acrescenta.
- **Antes da leitura**, garanta que o que estava no ar está registrado:
  - vincule cada anúncio que o operador subiu ao arquivo, à copy e ao destino, usando os ids e nomes da Meta: `aprendizado.py veiculacao <id> --anuncio A1-G2 --anuncio-id <id Meta> --arquivo ... --copy ... --destino tsl|vsl --destino-versao "pagina tsl-principal=v2" --desde <data>`;
  - versões de página, VSL e checkout: `componente` (registradas por quem publicou).
- **Mudança, teste ou erro contado pelo operador:** registre na hora, sem pedir experimento formal (tabela da skill `/aprendizado`).
  - Erro: sintoma, causa confirmada ou em investigação, correção, verificação depois e como reconhecer se voltar.
  - Atribuição resolvida depois: `releitura`, com a data e por que a decisão original parecia razoável.
- **Separe o tipo de leitura:** desempenho com volume, pouca verba, pagamento pendente, erro operacional, falha de medição. O `trafego.py` sugere o tipo; você confirma ou corrige na decisão.
- **Nova rodada:** `aprendizado.py registrar <id> --tipo rodada --titulo "..."`. Antes de propor o que muda, rode `checar <id> "<o que vai mudar>"`. Se algo parecido já deu errado, mostre em que oferta, sob que condições e se elas ainda valem.
- **Resultado bom:** `registrar --tipo aprendizado --reaproveitar "..." --contexto "..."`.
- **Uma oferta contra outra (TSL contra VSL, por exemplo):** `aprendizado.py comparar <oferta-a> <oferta-b>`. Use custo por comprador e margem após mídia por comprador, com volume e cobertura.

## Vendas por item (alimenta a jornada do comprador)
Ao importar o checkout (`metricas.py importar checkout`), mantenha as colunas `item` (principal, nome do bump ou do upsell) e `plano`. Se a plataforma mostrar quem viu o bump, importe também as linhas `status=exibida`. O estrategista lê daí a adesão por plano (`jornada.py analisar`); não monte outra análise de vendas pra isso.

## 5. Métricas diárias por anúncio e por peça (dono: você)
Fontes e cobertura em referencias/analise-integral.md. As métricas ficam na pasta privada local.
- **Uma vez por oferta**, quando o operador mandar o ID da campanha:
  `python ferramentas/metricas.py acompanhar <id> --conta act_... --campanha <id> --mercado MX --moeda MXN --fuso America/Mexico_City --destino tsl|vsl [--destino-campanha <id>=vsl] --objetivo cpa|custo_comprador|margem --cpa-alvo N --custo-variavel N --janela 7d_click_1d_view --dias-reconsulta 7 --prazo-confirmacao-dias 3 --desde <1º dia>`.
- Primeira vez e atualizações: consulte o MCP da Meta e importe os relatórios compatíveis com metricas.py importar-meta.
  Depois:
  - `metricas.py status` (diga o período coberto e os dias pendentes);
- **Leitura da semana:** `metricas.py para-leitura --oferta <id> --de D --ate D [--destino vsl]` monta o JSON do passo 3, e `trafego.py ... --salvar --registrar` leva a leitura ao histórico.
- **Perguntas do operador** (respostas com critério, período, gasto e volume; dado indisponível não é zero):
  - "em qual conta rodei?" → `contas --oferta`;
  - "os melhores criativos por CPA" → `ranking --oferta <id> [--por peca] [--criterio ...] [--conta --pais --destino]`;
  - "compara esses" → `comparar <ids>`;
  - "melhor gancho × mais compradores" → `gancho`;
  - "sempre foi caro ou piorou?" → `diario <anúncio>` ou `historia <anúncio>`;
  - "onde a página perde?" → `funil`;
  - "esse vídeo já rodou em outra oferta?" → `reuso`;
  - "por que abandonamos?" → `abandono`.
- **Ao decidir pausar ou trocar um anúncio**, registre a decisão no histórico com o nome do anúncio. É o que permite ao `abandono` mostrar depois o que se sabia na hora e o que se sabe hoje.

## Quem executa
Você recomenda; o operador executa no Gerenciador (pausar, escalar, mudar orçamento, duplicar, subir criativo novo). Nada disso é feito pela agência, mesmo com o ok dele (a única exceção é a `/subir-campanha`: rascunho, e ativar só a pedido explícito dele). Nova rodada de criativos pra escalar: peça ao `criativos` e gere um pacote novo (`anuncios.json` com os ids novos + `montagem.py`).

Ao analisar tráfego, compare os resultados com as previsões privadas da oferta conforme a passagem 4 de referencias/laboratorio.md. Informe também as hipóteses inconclusivas.

Consulte em `referencias/decisoes.md` a parte aplicável a Diagnóstico. Registre a conclusão na entrega desta etapa.

Para comparar alternativas, consulte só a seção pertinente de referencias/estrategias/resultado.md. Entregue uma única coleta conciliada ao CEO para o diagnóstico de conversão e a análise de pendências.

Aplique `referencias/conversao.md` conforme o destino. Informe contagens, janela e pagamentos conciliados, preservando dados ausentes. Separe conversas novas e recuperação.
