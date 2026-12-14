# WhatsApp X1

Na mineração aceite uma ou várias opções entre WhatsApp X1, TSL e VSL. Aplique `referencias/mineracao.md`. Trate uma página com texto de vendas, vídeo de apoio e compra imediata como TSL. VSL exige vídeo como único argumento inicial, com compra liberada ao assistir até o pitch. No modo comparativo separe listas, IDs, gastos, públicos e resultados. Ao selecionar uma referência, diferencie canal observado e destino da oferta própria. As labels do canal são traduzidas para whatsapp, tsl ou vsl na criação da oferta.

## Biblioteca de Anúncios

Na busca X1, acrescente api uma vez no fim de cada expressão local. Exemplo brasileiro `moldes por apenas api`, mexicano `patrones de pijama por solo api`. Para página use a consulta sem o sufixo. Não altere links nem consultas orgânicas. Confira o botão específico e o destino. Só marque direto com evidência de WhatsApp, como wa.me, api.whatsapp.com ou CTA explícita. Separe página intermediária, Messenger, Instagram e destino incerto. O sufixo é uma pista. Não iniciar contato. Para padronizar consultas, use `python ferramentas/operacao.py busca ambos "moldes por apenas"`.

## Entrega e cobrança

No X1 o modelo é entregar primeiro e cobrar depois: hoje é a única forma que funciona no WhatsApp. A lead recebe o produto na conversa e só então recebe o pedido de pagamento. Todo fluxo X1 traz o roteiro de cobrança depois da entrega, com o momento de cada lembrete, quantos lembretes, o tom e o meio de pagamento, até o pagamento ou a desistência. A métrica principal do X1 é a taxa de pagamento entre quem recebeu a entrega, medida só com pagamentos confirmados na fonte financeira.

No X1 do México o pagamento é só SPEI e OXXO, sem cartão nem link de checkout. O roteiro de cobrança prevê o prazo de vencimento do OXXO e a espera pela confirmação da transferência.

## Campanha e fluxo

Para anúncios de conversa use CTA nativo no idioma local. Em 11-campanha/anuncios.json registre whatsapp_id no topo e, por anúncio, destino "whatsapp", botao "WhatsApp" ou "Enviar mensagem" localizado e mensagem_inicial. Verifique no conector a associação conta/página/WhatsApp, objetivo, evento e rastreio possíveis antes de propor o rascunho. Não imponha Site, pixel ou Compra ao X1. As UTMs de uma página não substituem a referência de origem da conversa.

Para cada entrada, confira anúncio, mensagem inicial e primeira resposta conforme `referencias/copy.md` §5. O `revisor-de-persuasao` verifica o rascunho antes de qualquer envio.

Em 09-whatsapp/fluxo.md, ligue cada anúncio à entrada do funil e a cada bloco, com texto, próximo nó, variável e condição de saída. Inclua os caminhos de dúvida, pagamento pendente, comprovante inconsistente, humano, desistência, reembolso e acesso. Valide com dados sintéticos e regras da plataforma para a janela de atendimento. Confirmação de pagamento exige fonte financeira. Em blocos de IA use a integração OpenAI da própria conta e o modelo padrão gpt-6-luna, após confirmar disponibilidade. Preserve IDs e estrutura do fluxo existente. Sem integração, entregue apenas uma proposta local. Leitura e rascunho local não autorizam editar a conta, ativar automações, cadastrar, cobrar ou enviar mensagens.

Nesta etapa aplique também “Plano de teste” de `referencias/decisoes.md`.

## Revisão local do X1

Use `referencias/laboratorio-x1.md`. O 22 prepara o mapa e executa `python ferramentas/x1.py simular CAMINHO` para cada versão nova ou alterada antes de entregar. Separe falha de rota, hipótese de objeção e integração ainda não verificada.

### Origem da conversa

Na entrada e na retomada aplique a seção X1 de `referencias/conversao.md`. Use origem real, último estado conciliado e duas bases distintas de conversão. O 22 trata entradas novas e o 27 só assume recuperação após verificar elegibilidade. Uma visita não cria cobrança.
