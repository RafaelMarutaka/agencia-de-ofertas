# Cobertura de análise em qualquer etapa

Toda análise de desempenho próprio começa no MCP da Meta Ads autorizado. Descubra contas do escopo, seus fusos, moedas, períodos e IDs. Consulte o catálogo de campos, todos os relatórios, métricas e diagnósticos disponíveis para o recorte, incluindo dimensões compatíveis, alertas, anomalias, tendências, qualidade, leilão e comparações. Consulte campos incompatíveis em lotes separados. Percorra todas as páginas e períodos, inclusive anúncios pausados com atividade, versões antigas e peças sem compras. Nunca substitua a leitura por um top ou uma amostra silenciosa. O script local é para importação e cálculo. Não solicite token. Use exportações autorizadas se uma conexão falhar, com indicação de cobertura parcial. Respeite o período pedido. Sem período, use o histórico disponível da peça e janelas recentes equivalentes, separando o dia em curso.

## Coleta em leitura

- Meta por conta, campanha, conjunto, anúncio, peça e dia. Incluir configuração e mudanças, gasto, lance, orçamento, alcance, frequência, impressões, CPM, CTR e CPC por tipo, saída, LPV, engagement, conversas, leads, custo por etapa, compras, valor e ROAS atribuídos. Para vídeo, coletar reproduções, 3 s, ThruPlay, tempo médio, quartis e conclusão. Separar origem, país, posicionamento, aparelho, idade e gênero agregados quando disponíveis.
- UTMify e site para parâmetros, cliques, sessões, eventos e atribuição. Player para retenção, chegada à oferta e CTA. Leona e CRM para origem de conversa, leads únicos, avanço por bloco, qualificação, tempo de resposta, abandono e pagamento. Checkout e comprovantes conciliados para transações únicas, aprovações, recusas, pendências, planos, adicionais, taxas, reembolsos, chargebacks e líquido.
- Conferir IDs de mídia, anúncio, pedido, sessão, UTMs e versão. Classificar vínculo incerto como sem atribuição. Não somar conversões reportadas pela Meta, UTMify e checkout. Deduplicar pedidos sem perder itens. Venda paga vem do financeiro. Não confundir conversa com pagamento. Campo ausente é nulo. Só declarar zero com cobertura verificada. Não somar alcance entre dias nem totais de diferentes níveis ou cortes. Agrupar moeda, janela de atribuição, canal e fuso antes de calcular. Câmbio requer taxa, fonte e data.
- Calcular CPA pago com compradores únicos atribuíveis, custo por conversa, conversão de leads da mesma coorte, ROAS bruto, taxas, margem, lucro após mídia e limites. Sem denominador ou cobertura, registrar incerteza. Não decidir por CTR isolado. Sem custos, não declarar lucro. A leitura de concorrentes fica restrita aos dados públicos.

## Entrega

Guardar no diretório privado da oferta em 13-resultados/fontes os relatórios completos minimizados, sem dados pessoais, chaves ou conversas brutas. Registrar no manifesto por fonte o intervalo, horário, filtros, IDs, páginas lidas, detalhamentos, campos indisponíveis, divergências e completude. Em 13-resultados/analises guardar cálculos e conclusões. No chat mostrar evidências, hipótese, métrica decisiva e ação sugerida. Sem ativar, pausar, escalar ou mudar orçamento.

Na leitura de uma oferta, compare as hipóteses anteriores com as evidências disponíveis conforme a passagem 4 de referencias/laboratorio.md. Sem previsão anterior, identifique a análise retrospectiva.

Nesta etapa aplique também “Diagnóstico” de `referencias/decisoes.md`.

Em diagnóstico de X1 com perdas, passe ao `analista-de-comportamento-x1` apenas os dados mínimos para `referencias/laboratorio-x1.md`. Indique quais mensagens, eventos e pagamentos não puderam ser relacionados. Não exporte contatos para preencher uma lacuna.
