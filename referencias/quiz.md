# Funil de quiz

Fonte única de como a agência monta o destino **Quiz** (canal `quiz` no `oferta.py nova`). Diagnóstico de perda por etapa continua em `referencias/conversao.md` > Quiz e os testes em `referencias/estrategias/conversao.md` > Quiz.

Base: dois vídeos de Murilo Bono, "Como criar um app com IA e vender por assinatura" (YouTube `vYClqu2VAj4`, 30/11/2026) e "Transformando um PDF de $9 em um App de $29 por mês" (YouTube `W5dYyiEOkFc`, 09/09/2026), somados ao que a agência já registrou. O que é relato dele está marcado **[relato]**.

## 1. Por que o quiz vende

A página argumenta; o quiz faz a pessoa concluir sozinha. O produto não é vendido numa página de vendas, é vendido dentro do quiz. **[relato]** Quando chega ao resultado, ela já concorda com a tese e o produto aparece como o lugar onde o plano dela vai rodar, não como mais um produto.

## 2. Caminho

Anúncio → tela de entrada → 8 a 12 perguntas → tela de processamento → resultado personalizado → mini VSL quando a ficha pedir → checkout → acesso no e-mail. **[relato]** Ele usa esse caminho para webapp por assinatura mensal em cartão, vendendo fora do Brasil. No Brasil ele relata que a mensalidade vira objeção; o modelo de cobrança continua sendo decisão da ficha.

Quiz é uma escolha de destino na ficha, como TSL, VSL ou X1. Para comparar com a página direta, use IDs distintos (regra do `CLAUDE.md`).

## 3. Anúncio e tela de entrada

- O anúncio não fala do produto. Fala do problema e chama para um diagnóstico: "descubra em 60 segundos por que você não consegue emagrecer". A pessoa sente que vai descobrir algo sobre ela, não que entrou num funil. **[relato]** CTA "Saiba mais"/"Más información".
- A tela de entrada retoma essa promessa na primeira frase, diz quanto tempo leva e tem um botão só. Sem preço e sem formato do produto.

## 4. As perguntas fazem três trabalhos ao mesmo tempo

Entre 8 e 12 perguntas: menos que isso não segmenta nem ensina, mais que isso derruba a conclusão. **[relato]** Uma pergunta por tela, barra de progresso, 3 a 5 opções curtas e clicáveis, sempre com uma saída plausível ("outro", "ainda não sei"). No `07-pagina/quiz.md`, o 08 marca em cada pergunta qual trabalho ela faz (pode fazer mais de um) e o que ela muda no resultado. Pergunta sem trabalho sai.

1. **Microcompromisso.** Cada clique tem que entreter e aumentar a chance de ela terminar. Comece pelo fácil e pessoal (como ela se vê, o que mais incomoda), alterne tipos de tela (opção, imagem, escala, sim/não), e devolva algo a cada poucos cliques: uma frase de reconhecimento ("você não está sozinha: isso é o mais comum em quem…") ou um dado curto com fonte. Na pergunta 9 ela já investiu tempo demais para sair. **[relato]**
2. **Segmentação.** Idade, nível, rotina e objetivo, mais o que a ficha precisar (tempo por dia, o que já tentou). São essas respostas que viram o plano personalizado lá na frente. Só pergunte o que o resultado ou o produto realmente usa.
3. **Ensinar o mecanismo.** As perguntas plantam a tese do `diretor-de-copy` antes de qualquer produto. "Você já tentou dieta e voltou a engordar?" não coleta dado: faz ela admitir que a solução antiga falhou e abre espaço para o mecanismo novo. **[relato]** Distribua ao longo do quiz pelo menos 3 perguntas desse tipo, na sequência: a solução antiga que falhou, a causa real que ela ainda não nomeou, a consequência de continuar. Depois de uma resposta assim, uma tela curta de explicação pode nomear o mecanismo. Ela tem que concordar com a tese antes de ver o produto.

Use as dores, situações e palavras do GPS (`04-gps/gps.md` e `linguagem.jsonl`), nunca opções genéricas. A resposta mais marcada na primeira pergunta é candidata ao próximo gancho de anúncio (`vturb-segredos-da-escala.md`, ep. 139). A última pergunta pode pedir o primeiro nome, só para personalizar. Nome e respostas ficam no navegador da pessoa; e-mail ou telefone só se a ficha disser para onde vai e houver consentimento.

## 5. Tela de processamento

Barra carregando por 5 a 8 segundos com frases que mudam ("analisando suas respostas", "montando seu plano"). É o que faz o resultado parecer calculado para ela e não pré-escrito. **[relato]** Por isso o resultado tem que mudar de verdade conforme as respostas (seção 6); processamento encenado na frente de um resultado igual para todos é enganação.

## 6. Resultado personalizado

Diagnóstico curto com os dados dela dentro (nome, idade, nível, rotina, objetivo), a causa nomeada pelo mecanismo que as perguntas ensinaram, o plano recomendado para o caso dela e o botão para seguir.

**O plano é sempre personalizado pelas respostas.** Toda resposta de segmentação muda alguma coisa visível no plano: duração da ação diária pelo tempo que ela tem, ponto de partida pelo nível, horário pela rotina, meta e prazo pelo objetivo, e o que fica de fora pelo que ela já tentou. No `07-pagina/quiz.md`, o 08 escreve a tabela resposta → mudança no plano. Duas pessoas com respostas diferentes nunca veem o mesmo plano. Plano igual para todos com o nome trocado não conta como personalizado.

**Ela tem que querer o plano antes de ver o produto e o preço.** Ordem obrigatória do resultado em diante:
1. Diagnóstico com a causa (o mecanismo que ela já aceitou nas perguntas).
2. O plano dela, montado com as respostas: como ficam os primeiros dias, a ação de amanhã, onde ela estará no fim do prazo, nas palavras do objetivo que ela escolheu.
3. Uma amostra do plano que ela já possa usar ou ver funcionando.
4. Só depois o produto, apresentado como o lugar onde esse plano roda, e então o preço e o botão.

Nada de nome do produto, preço, plano Básico ou Completo antes do passo 4. Se houver mini VSL, ela abre pelo passo 2 e segue a mesma ordem. Quando o produto aparece, ela já quer a solução; a oferta só dá acesso ao que ela já decidiu querer.

- Só prometa no resultado o que o produto entrega de fato (ficha e `06-produto/`). Se o paywall não converte, o problema quase nunca é o preço, é a promessa do resultado. **[relato]**
- Mostre uma amostra útil antes de pedir o clique (`conversao.md` > Quiz).
- O 30 percorre pelo menos duas rotas com respostas diferentes e registra o que realmente mudou no resultado.

## 7. Mini VSL

Quando a ficha pedir, vídeo curto que fecha a venda depois do resultado, abrindo com o resultado que ela acabou de ver. **[relato]** Cerca de 10 minutos, preço e botão só no fim. Roteiro pela skill `roteiro-de-vsl` (`07-pagina/vsl.md`). Antes de esconder o botão até o fim, confira o carregamento do player no celular (`estrategias/conversao.md` item 48). **[relato VTurb]** Quiz antes da VSL levou o play rate de 55% para mais de 95% (`vturb-segredos-da-escala.md`, ep. 185).

## 8. Checkout

**[relato]** Ele usa só três coisas: banner com imagem e desconto, cronômetro e depoimentos no rodapé. Na agência:
- Banner e preço iguais à ficha (`estrategias/conversao.md` 51 e 52).
- Cronômetro só com prazo real, nunca reiniciando por visita (`laboratorio.md` > Escassez). Sem prazo real, sem cronômetro.
- Depoimento só real e verificado (regra 5 do `CLAUDE.md`). Sem ele, o rodapé mostra o que vem dentro.
- Criar produto e checkout continua com o 10, com confirmação antes de qualquer cobrança.

## 9. Ligação com o produto

O resultado promete um plano; o webapp tem que entregá-lo. Com destino Quiz, o `prompt-codex.md` inclui as mesmas perguntas de segmentação no primeiro acesso (ou recebe as respostas) e monta o plano com elas (`referencias/entregavel-codex.md`). **[relato]** O que segura a assinatura é rotina, não conteúdo: ação do dia, progresso visível, sequência e notificação com contexto, já exigidos no `entregavel-codex.md`. Ele constrói o app por último, depois de validar oferta e quiz; na agência o operador continua produzindo em paralelo após a ficha.

## 10. Quem faz

| Parte | Responsável | Arquivo |
|---|---|---|
| Destino Quiz na ficha | 05 `estrategista-de-oferta` | `05-ficha/ficha.md` |
| Tese que as perguntas ensinam | 28 `diretor-de-copy` | tese da oferta |
| Perguntas com o trabalho de cada uma, telas de explicação, regras do resultado por rota | 08 `copywriter-pagina` | `07-pagina/quiz.md` |
| Mini VSL | 08 pela skill `roteiro-de-vsl` | `07-pagina/vsl.md` |
| Quiz montado (HTML próprio, sem dependência externa, evento por etapa) e página da VSL | 09 `construtor-de-pagina` | `07-pagina/site/` |
| Revisão das rotas e dos três trabalhos | 30 `revisor-de-persuasao` | parecer |
| Perda por etapa | 25 `especialista-cro` | `conversao.md` > Quiz |

**[relato]** Ele monta quiz e app no Lovable a partir de um prompt. Se o operador preferir montar lá, o 09 entrega o `07-pagina/quiz.md` como prompt e confere o resultado no navegador do mesmo jeito.

## 11. Métricas, nesta ordem

1. **Conclusão do quiz** (início → resultado). Baixa: pergunta ruim ou pergunta demais. Veja em qual etapa cai.
2. **Conversão do resultado em pagamento** (o paywall). Baixa: promessa do resultado antes de mexer no preço.
3. **Uso na primeira semana** (quantos abriram o produto nos 7 dias). Prevê cancelamento e reembolso: quem não usa na semana 1 cancela no mês 2. **[relato]**
4. **LTV ÷ CPA.** **[relato]** Abaixo de 2 ele não escala; a decisão de escala da agência segue `referencias/trafego.md` e a ficha.

A ordem importa: tráfego em cima de etapa quebrada só acelera o prejuízo. **[relato]** Conte por etapa sobre o total que viu a tela de entrada, incluindo desistentes (`estrategias/conversao.md` item 43), compare compras por mil entradas com a página direta e rode `python ferramentas/diagnostico.py` com `tipo=quiz`.

## 12. Relato do autor sobre validação e verba (não adotado como regra)

Ele considera validado só o criativo com duas vendas, descarta o criativo com zero venda em 3 a 4 dias e exige que a primeira cobrança pague o anúncio (ROI acima de 1 no front; a recorrência é margem, não salvação). A leitura de teste e o CPA máximo da agência continuam em `referencias/trafego.md` e na ficha.
