# Critérios de tráfego (fonte única)

Usado por: `gestor-de-trafego` (plano de mídia, pacote de montagem manual e leitura), `modelador-de-oferta-x1` (etapa 9), `ferramentas/montagem.py`, `ferramentas/trafego.py`.
Quem cria a campanha é o Rafael, à mão, no Gerenciador de Anúncios. A agência não cria, duplica nem edita campanha, conjunto, anúncio ou rascunho na Meta.
Os números aqui são o **padrão da agência**; a ficha de uma oferta pode trocar (ex.: CPA máximo, orçamento) e aí vale a ficha.

## Antes de subir
- A agência entrega o plano de mídia e o **pacote de montagem manual** (`11-campanha/montagem-manual.md`, gerado por `python ferramentas/montagem.py <id>`): por anúncio, o arquivo, o texto principal, o título, a descrição, o botão, o destino e as UTMs. O Rafael cria a campanha. Publicar, pausar, mudar orçamento ou aumentar gasto também é com ele.
- Nome de cada anúncio = id do criativo e da copy (ex.: `A1-G2`). É isso que liga a leitura de resultados ao criativo certo.
- UTMs no Direct (campo "Parâmetros de URL"), padrão Utmify: `utm_source=FB&utm_campaign={{campaign.name}}|{{campaign.id}}&utm_medium={{adset.name}}|{{adset.id}}&utm_content={{ad.name}}|{{ad.id}}&utm_term={{placement}}`.
- Conta, página e número de WhatsApp: perguntar quais são da oferta (listar contas pelo conector; todas rodam qualquer país).
- Mostrar o custo do teste antes: nº de criativos × orçamento diário × 3 dias.
- Depois de criar, o Rafael manda o ID da campanha; o gestor vincula (`python ferramentas/oferta.py campanha <id> --id <ID>`) e lê.

## Teste de criativo (1-1-1)
- Uma campanha por criativo: 1 campanha, 1 conjunto, 1 anúncio. Orçamento na campanha (CBO).
- Objetivo Vendas. Página e pixel novos começam otimizando pra **mensagem** (X1) ou pro evento disponível; a otimização pra **compra** costuma liberar depois que o pixel junta eventos (o método fala em cerca de 100).
- Público aberto: só o país (e idioma). Gênero ou idade só quando o produto pede de forma óbvia.
- **Orçamento diário por campanha = ticket do produto** (R$10 de ticket → R$10/dia; conta em dólar, o equivalente). Alternativa quando a ficha pedir uma campanha só com vários conjuntos: ~2× o CPA máximo por dia.
- Subir de 5 a 10 criativos de uma vez. Pouco criativo = pixel aprende pouco.
- Rodar **3 dias no mínimo sem mexer**. Regra de corte antes disso só se o Rafael definir.

## Leitura (a partir do 3º dia)
- Fontes no mesmo período, moeda e fuso: Meta Ads, Utmify, Leona (X1) e checkout (Direct). Divergência entre elas é mostrada, nunca escondida. Dado ausente ≠ zero venda.
- **ROAS** = receita das vendas ÷ gasto. **A partir de 1,6: validado**, vai pra escala. Abaixo: desliga.
- **CPA:** padrão até R$7 no Brasil (ticket R$10). CPA ≤ 0,7 × máximo com volume = candidato a escalar; ≤ máximo = manter; até 1,3 × máximo = retestar (gancho/criativo novo no mesmo ângulo); acima = pausar.
- Volume mínimo pra decidir: 3 vendas. Menos que isso é inconclusivo.
- Gastou 1,5 × o CPA máximo sem nenhuma venda: recomendar pausar o anúncio (o Rafael pausa).
- Nenhuma venda em nenhuma campanha: criativos novos e mais 3 dias antes de mexer no funil.
- X1: medir conversas → pagamentos confirmados e onde o flow perde gente (etiquetas por etapa). Direct: clique → página → checkout → compra.
- Recalcular os cortes com o ticket médio real (com upsell) quando houver dado.
- **Unidade de entrada e indicadores:** use conversa no X1 e visita no Direct, sempre dizendo a definição. Os indicadores são custo de entrada, conversão em comprador, custo por comprador, receita e margem por 100 entradas. A margem desconta taxas, reembolsos, mídia e custos variáveis. Fórmulas em `referencias/aprendizado.md` > 3.
- X1 contra Direct só por custo por comprador e margem após mídia por comprador, com volume e cobertura.
- **Tipo de leitura:** desempenho com volume, pouca verba, pagamento pendente, erro operacional ou falha de medição. Cada tipo pede uma decisão diferente. Leitura e decisão vão pro histórico da oferta (`trafego.py --registrar`, `aprendizado.py decidir`).

## Escala (1-1-X)
O gestor recomenda a escala e entrega um pacote de montagem novo com os anúncios validados; o Rafael monta no Gerenciador.
- Campanha nova, 1 conjunto, todos os anúncios validados dentro, usando a publicação existente (ID do post) pra levar curtidas e comentários.
- Orçamento inicial = nº de criativos validados × ticket.
- ROAS segurou: subir 20% a 30% por dia. Caiu: não sobe. Escala agressiva derrubou o retorno: descer um degrau.
- Criativo novo validado entra num **conjunto novo** da mesma campanha (vira 1-X-X). Desligar os de ROAS baixo.
- Com otimização pra compra liberada: rodar compra e mensagem lado a lado e ficar com o melhor ROAS.
- Referências do método pra API oficial do WhatsApp, a confirmar na operação: ~400 leads/dia por número e ~US$200/dia por campanha; acima disso, outro número (adicionado na página e na Leona) com campanha duplicada. Ter número reserva aquecendo.
- Escala intraday (subir e baixar ao longo do dia) é ajuste avançado: só se já estiver escalando e o Rafael pedir.

## Criativo é o combustível
Oferta dura; criativo satura. Enquanto a oferta roda, subir criativo novo toda semana na 1-1-1 e levar os validados pra escala.

## Se não der resultado
Antes de tudo, a medição e os erros: pagamento sem vínculo com o anúncio, OXXO na janela, botão que abre o plano errado (`aprendizado.py proximos`). Depois o criativo, depois o preço (teste A/B de flows ou de checkout), depois o funil. Continuou no vermelho: recomendar trocar de produto em vez de insistir. Oferta escalada na Biblioteca não garante lucro pra quem modela.
