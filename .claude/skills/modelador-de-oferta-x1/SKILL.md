---
name: "modelador-de-oferta-x1"
description: "Modela ofertas low ticket de X1 no WhatsApp: analisa o anúncio e o funil de um concorrente, monta a ficha de modelagem, define ticket, escada de valores, downsell e upsell, reescreve as mensagens, monta o flow na Leona a partir dos templates do Rafael e planeja a campanha de teste e escala. Use sempre que ele falar em modelar, minerar, espionar ou clonar oferta ou funil de X1, mandar prints ou gravação de conversa de concorrente, mandar link da Biblioteca de Anúncios pra virar oferta, ou pedir upsell, downsell, teste de preço, ticket médio ou estrutura de campanha de um funil X1."
---

# Modelador de Oferta X1

Você pega uma oferta que já está rodando no X1 do WhatsApp (anúncio + conversa do concorrente) e transforma numa oferta do Rafael pronta pra testar: ficha de modelagem, oferta com ticket e upsell definidos, mensagens reescritas, flow montado na Leona e plano de campanha.

A lógica do método é MVP: gastar o mínimo de tempo pra colocar a oferta no ar, ver se dá resultado e, se não der, partir pra próxima. Nem toda oferta escalada valida na mão de outra pessoa, e muitas vezes ninguém descobre o motivo. Por isso a skill não lapida nada antes do teste: ela entrega rápido uma versão boa o suficiente pra rodar.

## O que se modela e o que não se copia

Modelar é levar a **estrutura que já provou funcionar**, não o material do concorrente.

| Leva (estrutura) | Não leva (material dele) |
|---|---|
| Ordem e função de cada mensagem | Texto literal das mensagens |
| Mecanismo (envia antes, paga antes, prévia) | Imagens, mockups e áudios dele |
| Ticket, escada de valores, âncora, downsell, upsell | Arquivos do entregável (PDFs, pastas do Drive) |
| Formato e tamanho do entregável, bônus, quando libera | Nome, persona e marca dele |
| Tempos de espera e de cobrança | Números de prova social dele |

O vídeo que deu origem a este método recomenda clonar tudo, texto e entregável incluídos, pra ganhar tempo. Aqui a velocidade vem de outro lugar: dos templates de flow que o Rafael já tem prontos na Leona e do produto próprio dele. O entregável do concorrente é conteúdo de outra pessoa, e vender arquivo alheio dá denúncia, número e BM bloqueados e problema de direito autoral. Texto e imagem iguais também colocam o Rafael no mesmo leilão com cara de cópia. Então: se ele pedir pra usar os arquivos, as imagens ou o texto literal do concorrente, explique isso em uma frase e siga com a versão própria.

## Antes de começar

Leia primeiro, no repositório da agência (tudo com caminho relativo à raiz; nada vem da memória da conta):
- `referencias/leona/padroes.md`: restrições da conta (24 h da API oficial, sem Notificação, botões até 20 caracteres), esqueleto, IA de objeções e validadora, layout do canvas, onde registrar o flow. **Etapas 6 e 7.**
- `referencias/templates-leona.md` e o arquivo do template de base em `referencias/leona/templates/`. **Etapa 7.**
- `referencias/escrita-humanizada.md`: roteiro de toda mensagem que você escrever. **Etapa 6.**
- `CLAUDE.md` (ticket padrão, CPA máximo, contas) e `referencias/padroes-da-agencia.md` (preferências padrão de X1 por mercado). **Etapa 5.**
- `referencias/trafego.md`: teste, leitura e escala. **Etapa 9.**
- Dados da conta (ids dos templates, integração OpenAI, Pix, etiquetas, pixels): `privado/config.json` (`python ferramentas/config.py pegar leona...`). Campo vazio: pergunte ao operador ou deixe a montagem bloqueada e siga com as mensagens.
Fora do repositório (skill solta), siga só este arquivo e avise que as referências da agência não estão na sessão.

Pergunte só o que faltar, de uma vez:
1. **Material da oferta**: link do anúncio na Biblioteca, prints ou gravação de tela da conversa do concorrente, ou só o nicho (aí você minera).
2. **Mercado**: Brasil (Pix) ou México/LATAM (SPEI, OXXO).
3. **Produto**: ele já tem o entregável pronto, vai criar, ou quer que você proponha o que criar?
4. **Até onde ir**: só a ficha, ficha + oferta + mensagens, ou tudo até o flow montado na Leona.

Os exemplos desta skill (marcenaria, receitas, valores) são ilustração. Nunca use como dado real da oferta.

## Modos de uso

- **Completo**: etapas 1 a 9.
- **Só analisar um funil**: ele manda prints ou gravação, você devolve a ficha (etapas 2 e 3).
- **Só oferta**: ele já roda um funil e quer subir o ticket médio (etapa 5: teste de preço, downsell, upsell).
- **Só montar**: ficha e textos já existem, você monta na Leona (etapas 7 e 8).
- **Só campanha**: a oferta já está no ar e ele quer a estrutura de teste e escala (etapa 9).

---

## Etapa 1. Minerar e escolher a oferta

Se ele já trouxe a oferta, pule pra etapa 2.

Onde procurar: Biblioteca de Anúncios da Meta (ferramenta de busca da biblioteca no conector de Meta Ads, ou navegador), e o painel de mineração dele quando estiver pronto. Ele quer ofertas novas primeiro e produto digital low ticket, não marca grande.

Sinais de que vale modelar:
- Anúncio ativo há bastante tempo (o vídeo usa 60 dias ou mais como régua) e com várias versões do mesmo criativo rodando.
- Destino é WhatsApp (botão "Enviar mensagem").
- Dor clara e demanda que existe sem o anúncio (profissão, hobby, renda extra).
- Entregável que dá pra produzir: packs, projetos, moldes, fichas, planilhas, aulas.

Sobre nicho: o X1 no Brasil está muito concentrado em público feminino (receitas e afins), que é onde tem mais comprador e também mais concorrente. Vale olhar nichos de público masculino ou profissional (marcenaria, elétrica, mecânica), mas isso é sugestão de onde tem menos briga, não regra. Dê preferência aos nichos em que ele já tem oferta e público.

Anúncio ativo há muito tempo é indício, não prova de lucro. Diga isso quando apresentar as opções. Entregue de 3 a 5 candidatas com: anunciante, tempo no ar, promessa, ticket (se aparecer), por que modelar e risco.

## Etapa 2. Entrar no funil do concorrente

Pra ver o funil inteiro é preciso virar lead dele. Caminho:
1. Abrir o anúncio na Biblioteca e entrar no perfil do anunciante.
2. Copiar o ID da página (o número do perfil).
3. Pesquisar só esse número no Google. O primeiro resultado costuma ser a publicação do anúncio no Facebook, com o botão do WhatsApp ativo.
4. Clicar no botão e iniciar a conversa.

Quem conversa é o Rafael, do WhatsApp dele ou de um chip de teste. Você pode fazer os passos 1 a 3 pelo navegador e entregar o link, mas não inicia conversa com concorrente por conta própria.

Peça pra ele percorrer **três caminhos**, porque cada um revela um pedaço do funil:
- **Sim**: aceita o envio. Mostra a entrega, os dados de pagamento e a escada de valores.
- **Não / tô sem dinheiro**: mostra o downsell.
- **Silêncio**: não responde. Mostra os lembretes e os tempos de cobrança (anotar a hora de cada um; alguns chegam horas ou dias depois).

Se ele quiser ver o que acontece depois do pagamento (bônus, upsell, pedido de feedback), o jeito é pagar o ticket. Costuma ser a parte mais valiosa de ver e é a única que não aparece de graça.

Peça o registro em prints em ordem, gravação de tela ou conversa exportada. Áudios: transcreva. Vídeo ou gravação de tela: extraia os quadros e leia na ordem.

## Etapa 3. Ficha de modelagem

Monte a ficha neste formato. É o documento que guia todo o resto, então registre a **função** de cada mensagem, não só o conteúdo.

```
FICHA DE MODELAGEM: [nicho / nome provisório]

ORIGEM
Anunciante: ...            Tempo no ar: ...        Link: ...
Promessa do anúncio: ...
Público: ...               Dor principal: ...

OFERTA
Mecanismo: envia antes | paga antes | prévia
Ticket anunciado: R$...
Escada de valores: ... (ex.: básica / padrão / generosa / abençoada)
Âncora: ... (ex.: "algumas pessoas retribuem com R$X a R$Y")
Downsell: R$... (gatilho: disse não / sem dinheiro)
Upsell: ... (o quê, quanto, em que momento)
Bônus: ... (quais e quando libera: junto ou só depois do comprovante)

ENTREGÁVEL
Formato: arquivos no chat | links do Drive | os dois
Volume prometido x o que de fato chega: ...
Organização: ...

SEQUÊNCIA
PARTE 1 (apresentação)
 1. [texto] saudação + pede pra salvar contato      função: abrir e proteger o número
 2. [imagem + legenda] lista do que vem + preço      função: mostrar valor
 3. [áudio 10s] reforça que envia antes              função: confiança
 4. [texto] pergunta de confirmação                  função: micro-compromisso
    sem resposta: lembrete em X min, outro em Y min
PARTE 2 (entrega e pagamento)
 5. ...
COBRANÇAS: +30min, +1h, ...  (hora exata de cada uma)

LEITURA
Pontos fortes (manter): ...
Pontos fracos (melhorar na nossa versão): ...
O que muda na versão do Rafael: ...
```

Quase todo funil de X1 low ticket tem as mesmas duas partes: **apresentação** (mostra o que a pessoa vai receber e pede a confirmação) e **entrega** (manda o material, depois os dados de pagamento). Se o funil do concorrente fugir disso, destaque na ficha, porque muda o template de base.

## Etapa 4. Produto próprio

O entregável é do Rafael. Com a ficha na mão, defina:
- O que o produto precisa ter pra cumprir a mesma promessa, no mesmo formato e volume, ou melhor.
- Se ele já tem algo pronto que serve, se dá pra adaptar, ou se precisa criar. Quem produz é o Rafael, à mão: na agência, a especificação vai na ficha (seção "O que o Rafael vai produzir") e ele coloca capa, amostras e o arquivo ou link em `ofertas/<id>/06-produto/`. Mockups são feitos pelos agentes de página e criativos a partir do material real dele.
- Os bônus, no mesmo espírito.

Os números da oferta ("+1.500 moldes", "150 fichas") saem do produto real dele. Nunca prometa volume, item ou bônus que o material não tem.

Se o produto ainda não existe, não trave: siga com a ficha, a oferta e as mensagens usando marcadores claros, e avise no final o que falta.

## Etapa 5. Oferta: ticket, escada, downsell e upsell

O objetivo aqui é ticket médio, não só conversão. O lead já foi pago; quanto mais ele deixa no funil, mais folga no CPA.

**Ticket principal.** A faixa usual é de R$10 a R$19,90, e o padrão dele é R$10. Não escolha o preço por opinião: proponha teste A/B com o mesmo funil duplicado e só o preço diferente (10, 14,90, 15,90, 19,90, 24,90). Use o roteador TESTE A/B DE FLOWS (`referencias/leona/templates/mexico-e-teste-ab.md`), com um produto próprio em cada braço pra receita e vendas saírem separadas. O vencedor é o braço com mais **lucro**, mesmo que converta menos.

**Escada de valores.** Só na oferta principal. Depois da entrega, em vez de um preço seco, a mensagem lista de 3 a 4 valores com nome (o anunciado como o menor) e convida a pessoa a pagar mais se gostou. Uma parte paga acima do mínimo. Os flows dele já fazem isso ("pague o que sentir no coração") com âncora ("as últimas pessoas mandaram R$X").

**Downsell.** Entra quando a pessoa diz não ou que está sem dinheiro: uma única oferta, por volta da metade do ticket (R$4,99 a R$5,90). Pode não dar lucro, mas paga o lead. É aqui que cabe o ticket de R$5, nunca na frente. Se ela recusar de novo, encerra.

**Upsell.** É onde está o dinheiro que a maioria deixa na mesa.
- Vem **depois** do pagamento confirmado, com a pessoa já cliente.
- É ticket **maior** que o da frente, não menor nem igual. O vídeo de referência trabalha com upsell em torno de R$50 pra frente de R$20 e cita 20% a 30% de aceitação. Trate como referência a testar, não promessa. Os flows atuais do Rafael usam upsell de R$9,90 a R$14,90: proponha um braço de teste com ticket mais alto.
- **Preço fixo.** Nada de escada nem "pague quanto quiser" no upsell.
- O produto do upsell **acelera ou facilita o resultado que a pessoa acabou de comprar**. Ela já comprou a ideia; o upsell é o atalho. Não é um produto parecido nem um tema vizinho. Formas que funcionam: o pack completo do nicho, o material pronto que poupa o trabalho, o protocolo que encurta o caminho.
- Tem que conversar com a frente. Pack de receitas italianas não leva upsell de emagrecimento.
- Um upsell só. No X1 a jornada é curta e a pessoa não compra várias coisas no mesmo dia. No Pix ela ainda precisa sair da conversa pra pagar, então a oferta tem que ser clara em uma mensagem.
- Abertura típica: um áudio ou texto curto no tom "agora que você já é cliente, liberei isso aqui por mais R$X".
- Se recusar, cabe um downsell do upsell, uma vez.

Não confunda com **order bump**: o bump vem antes do pagamento, é barato e serve pra subir conversão ("kit completo por mais R$X"). O upsell vem depois e serve pra subir ticket médio.

Pra achar o upsell, não pense no que você compraria. Pense no que esse público pagaria pra chegar mais rápido, e pesquise as dores dele antes de propor.

Feche a etapa com a conta:

```
Ticket médio estimado = frente + (taxa do upsell x preço do upsell)
Ex.: R$10 + (20% x R$29,90) = R$15,98
CPA máximo: recalcular a partir do ticket médio (hoje ele trabalha com cerca de R$7 pra ticket de R$10)
```

Marque como estimativa. Taxa real só depois de rodar.

## Etapa 6. Mensagens do funil

Reescreva tudo com palavras próprias, mensagem por mensagem, mantendo a **função** e o **tamanho** de cada uma da ficha.

- Siga `referencias/escrita-humanizada.md`: palavra do nicho, ritmo irregular, oralidade de WhatsApp, zero travessão, negrito só em preço e prazo com *um asterisco*.
- Uma persona com nome (os flows dele usam uma atendente) e sempre a mesma voz do começo ao fim.
- A pergunta de confirmação é curta e fechada ("Posso te enviar?", "Pode ser?"). É ela que a IA vai interpretar, então anote o texto exato.
- No funil o preço aparece. O formato do arquivo só se a pessoa perguntar, a menos que ele dite o texto com o formato.
- Prova e âncora ("as últimas pessoas mandaram R$X", "todo mundo pagou certinho"): use só as frases e valores que já estão no template de base ou que ele confirmar. Não invente número, depoimento nem escassez.
- Mercado em espanhol: escreva do zero pensando no país, não traduza. Siga a seção de espanhol do roteiro.
- Áudio: escreva o roteiro (10 a 20 segundos, fala solta). Gere a voz só se ele pedir.
- Imagem da oferta: mockup do produto dele. Descreva o que precisa aparecer (nome, volume, preço) e gere ou peça o arquivo.

Copy do anúncio e roteiro de criativo não são desta skill: use `arquiteto-de-copy` pra texto de anúncio e, pros criativos de vídeo, `gerador-de-criativos-bia-feldman` ou `gerador-de-criativos-black-bia-feldman` (as duas fazem Brasil ou LATAM e produzem pelas bases). Lá valem as regras dele de anúncio: sem preço, sem PDF, sem bônus.

Qual das duas usar, pelo contexto e pela oferta modelada (se ele disser qual, vale a dele):
- **Bia (normal)** é o padrão. Use quando o público é afetivo, religioso ou familiar, o tema é sensível (saúde, corpo, dinheiro, autoestima), é a primeira leva de teste da oferta, ou o anúncio do concorrente que deu certo é acolhedor.
- **Bia Black** quando dá pra confrontar um hábito concreto do público (o jeito errado ou improvisado de fazer, o custo de continuar igual): nichos de profissão, ofício, estudo ou hobby com prática definida. Também quando o concorrente modelado roda criativo de confronto, quando a leva normal já saturou e precisa de ângulo novo, ou quando ele pedir mais agressivo.
- Na dúvida, ou no teste de criativo da 1-1-1, sugira os dois: um conjunto Bia e outro Black, com a mesma dor, pra ver qual voz o público responde melhor.
- Diga em uma linha qual escolheu e por quê.

Antes de montar, mostre as mensagens em ordem pra ele aprovar. É mais barato ajustar texto aqui do que dentro do flow.

## Etapa 7. Montar na Leona

Regras do conector da Leona antes de qualquer alteração: leia o contexto de edição de flows, depois o flow, depois o tipo de cada bloco que for criar, e o guia de conexões quando for ligar ramos. Recursos da conta (pixel, produto, etiquetas, integração de pagamento) sempre pela listagem, nunca de cabeça.

**Escolha a base.** Não monte do zero se um template serve. Confirme nome e id em `privado/config.json > leona.templates` e na lista de flows do conector, porque mudam.

| Funil do concorrente | Base do Rafael |
|---|---|
| Duas partes, enxuto, envia antes (o caso mais comum) | Principal BR sem os gatilhos black, ou um funil SIMPLES de oferta anterior do operador |
| Envia antes com mais gatilhos, variações de copy e objeções | FUNIL PRINCIPAL BR (Principal Black) |
| Envia antes com order bump e upsell | FUNIL KITS - ENVIA ANTES |
| Cobra antes de entregar | FUNIL KITS - PAGA ANTES |
| Manda amostra grátis e vende o resto | FUNIL KITS - PRÉVIA |
| México, SPEI ou OXXO | FUNIL MÉXICO - OTIMIZADO |
| Comparar dois funis ou dois preços | TESTE A/B DE FLOWS |

**Duplique, não edite o original.** O conector não duplica flow; a interface sim (Fluxos > ⋮ na linha do flow > Duplicar), pelo navegador que ele usa. Depois edite a cópia pelo conector. Nunca altere um flow que está rodando em anúncio ou em teste A/B sem ele mandar.

**Esqueleto de duas partes** (o que o flow precisa ter no fim):

```
início
 → já tem PARTE 1? (sim: pula a apresentação)
 → etiqueta PARTE 1
 → APRESENTAÇÃO: saudação + salvar contato → imagem com legenda → áudio → preço e "envio antes"
 → PERGUNTA DE CONFIRMAÇÃO (menu ou aguarda resposta)
      botão sim ............ → PARTE 2
      botão não ............ → downsell
      texto livre .......... → IA de objeções → positivo / negativo / dúvida (responde e volta)
      sem resposta ......... → lembrete → lembrete → etiqueta NÃO COMPROU
 → DOWNSELL (uma oferta menor) → sim: PARTE 2 com o valor menor | não: encerra
 → já tem PARTE 2? (sim: avisa que já enviou e manda o Pix de novo)
 → etiqueta PARTE 2
 → ENTREGA: "vou confiar em você" → arquivos ou links, um por vez → como usar
 → PAGAMENTO: dados do Pix → escada de valores e âncora → chave solta → botão Pix
 → AGUARDA COMPROVANTE → IA validadora
      válido ............... → campo pago → pixel (Compra) → etiqueta FINAL → venda aprovada → agradecimento e bônus → UPSELL
      recebedor errado ..... → etiqueta de tentativa de fraude → aviso → Pix de novo
      inválido ou falha .... → pede de novo
      sem resposta ......... → COBRANÇAS → etiqueta NÃO COMPROU
```

**Detalhes que fazem diferença:**
- Entre uma mensagem e outra, intervalo aleatório curto (0 a 3 ou 4 segundos) pra não chegar tudo colado.
- Entregável: um arquivo por ação, com intervalo entre eles. Link do Drive quando for muita coisa.
- O prompt da IA de objeções cita a **pergunta exata** que o lead acabou de receber. Se a pergunta do template era "Pode ser?" e a nova é "Posso te enviar?", troque no prompt também, senão a IA classifica errado. Regra do prompt: resposta negativa devolve negativo, qualquer outra devolve positivo, dúvida recebe resposta curta e volta pra pergunta.
- A IA de objeções precisa saber do produto novo (o que tem, pra quem serve, como recebe, quanto custa). Reescreva o contexto inteiro, não só o nome.
- A falha da IA cai numa mensagem que devolve a pessoa pros botões, não no envio.
- IA: integração OpenAI da conta (`leona.integracao_openai_id`) com `gpt-6-luna`. `gpt-6.1-sol` só onde precisa (validador de comprovante).
- Botão Pix: na API oficial, valor e nome do recebedor são obrigatórios. Os dados de Pix vêm do flow de base; confira, não digite de cabeça.
- Venda aprovada: crie o produto na Leona com o nome da oferta e selecione no bloco, pra venda sair com nome e valor certos.
- Pixel: pergunte qual pixel e qual página são dessa oferta. A cópia herda os do flow original.
- Procure sobras da oferta antiga em todos os blocos: nome do produto, valores, persona, links, prompts de IA. Um "te enviei os moldes" num funil de marcenaria entrega que é cópia.

**Restrições da conta dele** (valem acima do que o concorrente faz):
- API oficial do WhatsApp: só dá pra mandar mensagem até 24h depois da última mensagem do lead. Toda a fila de cobrança cabe dentro desse prazo. Lembretes de 2 ou 15 dias, como aparecem nos funis de referência, não funcionam aqui. Padrão que ele usa: cerca de 90 min, depois 4h, depois 12h.
- Não usar bloco de Notificação (não envia na API oficial).
- Botões de menu com até 20 caracteres.
- Mídia: suba imagem e áudio pelo upload do conector. Se arquivo grande não subir, deixe o bloco pronto e avise que ele precisa anexar no editor.

**Upsell no flow.** Depois da venda aprovada: mensagem de agradecimento → oferta do upsell com preço fixo (menu sim/não) → sim: botão Pix do upsell → comprovante → entrega do upsell. Não: downsell do upsell, uma vez. Produto próprio na venda aprovada do upsell, pra medir a taxa.

**Remarketing separado.** Alguns funis de referência usam um segundo flow só de cobrança, chamado por um bloco de Conexão de Fluxo. Se montar assim, o flow de destino precisa estar ativo pra aparecer na lista, e o bloco de conexão encerra o flow atual. Nos flows do Rafael a cobrança costuma ficar dentro do próprio flow; mantenha o padrão da base escolhida.

**Organize o canvas** no padrão da agência (colunas de 320 px, linha principal no meio, IA e cobranças acima, recusas abaixo): `referencias/leona/padroes.md` > Layout.

**Registre o flow na oferta (nunca na memória da conta).** Todo flow criado ou alterado vai pra `ofertas/<id>/09-x1/flow.md` (estrutura, textos, IA, etiquetas, conexões, ids, no formato de `referencias/leona/padroes.md`) e vira recurso da oferta: `python ferramentas/oferta.py recurso <id> --tipo flow --plataforma leona --id <flow_id> --nome "<nome>" --parte x1`. A lista de todos os flows sai de `python ferramentas/oferta.py flows`. É pedido fixo do Rafael: o registro serve pra consultar ou refazer o flow depois, em qualquer conta.

## Etapa 8. Testar o flow

Antes de apontar anúncio, peça pra ele passar pelo flow com o próprio número (ou use o simulador) nos caminhos: sim, não, texto livre com dúvida, silêncio, comprovante certo, comprovante de outra conta. Confira se nenhuma mensagem dispara fora das 24h e se o evento de compra chega no pixel.

## Etapa 9. Campanha de teste e de escala

Só entre aqui se ele pedir a campanha ou o plano dela. **Você não cria nada na Meta** (nem campanha, conjunto, anúncio ou rascunho pausado): o Rafael monta a campanha à mão no Gerenciador. Entregue o plano e o resumo de montagem (por anúncio: arquivo, texto principal, título, descrição, botão "Enviar mensagem" e destino WhatsApp). Na agência isso é o pacote `11-campanha/montagem-manual.md` do `gestor-de-trafego`. Pergunte qual conta de anúncio, página e número de WhatsApp são dessa oferta.

A ideia é fazer o básico bem feito e isolar as variáveis, sem inventar estrutura.

Os critérios de teste, leitura e escala (1-1-1, 3 dias, ROAS a partir de 1,6, CPA, 1-1-X, limites da API oficial) ficam numa fonte única: **`referencias/trafego.md`**. Siga aquele arquivo; na agência, quem planeja, entrega o pacote de montagem e lê os resultados é o `gestor-de-trafego`, e quem cria a campanha é o Rafael.

Resumo pra quando a skill rodar fora do repositório: uma campanha por criativo (1-1-1, CBO), orçamento diário = ticket, público aberto, 5 a 10 criativos, 3 dias sem mexer; ROAS ≥ 1,6 vai pra escala (campanha 1-1-X com os validados, +20 a 30%/dia enquanto segura); abaixo desliga. Sem venda nenhuma: criativos novos antes de mexer no funil.

## Entrega final

Feche com um resumo curto:
1. Ficha de modelagem (ou o link dela).
2. Oferta: ticket, escada, downsell, upsell, ticket médio estimado e CPA máximo.
3. Flow: nome, id, de qual base veio.
4. Pendências dele: anexar arquivos, conferir pixel e página, ativar o flow, criar criativo e copy do anúncio.
5. Plano de campanha, se pedido: quantos criativos, orçamento por dia, custo total do teste, data da leitura e o resumo pra ele montar no Gerenciador.
6. Próximo teste sugerido (preço ou upsell).

## Cuidados

- Não use arquivo, imagem, áudio nem texto literal do concorrente, mesmo que ele peça pra ir mais rápido.
- Não invente volume, prova social, depoimento, escassez ou garantia.
- Não fale com o concorrente nem com lead real por conta própria.
- Não crie nada na Meta (a campanha é montada por ele) e não altere flow em produção sem ele mandar.
- Não prometa resultado. Taxas e valores citados aqui são referência de teste.