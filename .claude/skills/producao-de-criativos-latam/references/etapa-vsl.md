## 9. Modo VSL (vídeo de vendas longo)

Use quando ele pedir "VSL", "video de ventas", ou mandar um vídeo bruto com mais de ~3 min de narração vendendo. Mesmo visual e mesmas regras do criativo, com ritmo de vídeo longo: a pessoa precisa aguentar assistir até a oferta.

Se a VSL é dele (vídeo pronto) e a fala cita bônus, preço ou ancoragem, a edição acompanha a fala dele (pilha de valor, contador) e você avisa na entrega. Roteiro de VSL que você escreve pelo Arquiteto segue as regras fixas: sem PDF, sem preço, sem bônus, só o produto principal.

### 9.1 Mapa da VSL
Depois da transcrição, marque os capítulos pela fala (nem toda VSL tem todos):
1. **Gancho** (0–30s): promessa ou dor forte + "quédate hasta el final porque..." se a fala disser
2. **Identificação / história**: a dor do público, o "yo también estaba así"
3. **Problema e inimigo**: por que o que a pessoa tentou não funcionou
4. **Mecanismo / solução**: o que é o produto e como funciona
5. **Prova**: resultados, prints, depoimentos (só os reais que estão no vídeo)
6. **Oferta**: o que recebe, bônus, preço com ancoragem (só o que a fala diz)
7. **Garantia** e **escassez** (só se a fala disser)
8. **CTA** (pode aparecer 2–3 vezes: na oferta, depois da garantia e no fim)
9. **Objeções / FAQ** e fechamento

### 9.2 O que muda na edição
- **Legenda karaokê o vídeo inteiro**, igual ao criativo. Gere as legendas em uma composição por capítulo (ou por ~60s) pra não pesar o DOM.
- **Selos com mais espaço**: ~1 a cada 15–25s, só nos pontos de virada (número, benefício, nome do mecanismo, bônus). Nada de selo em toda frase.
- **Card de capítulo** nas viradas grandes (2–6 por VSL): pílula pequena no topo por ~2s ("EL MÉTODO", "LO QUE RECIBES", "BONOS", "GARANTÍA") junto com a transição escolhida (4.6).
- **Contador herói** na ancoragem de preço só se a fala disser os dois valores e o preço estiver no briefing ("vale $1,999... hoy $149"): o valor alto aparece riscado em vermelho e o contador desce até o preço real.
- **Pilha de valor** na oferta: card "LO QUE RECIBES" com cada item entrando no tempo da fala (pode ficar 10–30s no ar), bônus em pílulas douradas com "BONO 1/2/3", e valor de cada item só se a fala disser.
- **CTA**: a primeira entrada é a completa (4.5, com celular se combinar). Nas repetições, entra só o botão + rótulo + linha de apoio, sem o celular, e sai quando o assunto muda. No fim, CTA completo até o último frame.
- **Sem barra de progresso** (igual ao criativo; o player da página cuida disso).
- **Prova**: quando aparecer print ou depoimento no vídeo bruto, moldura branca com sombra e zoom lento (1 → 1,05 em 3s) no `#cam`, sem cobrir nome nem número do print.
- Zoom rápido no `#cam` é opcional: no máximo 1 a cada ~20–30s. Transição só entre capítulos (família escolhida em 4.6).
- Música de fundo de domínio público aprovada, mais baixa que no criativo (passo 5). Se usar riser/impacto, eles vão pro **início da oferta**.

### 9.3 Ritmo e retenção
- Os primeiros 30s seguem o padrão do criativo curto (gancho com card, 2–3 selos, zoom), porque é ali que a maioria sai.
- Se houver trecho de mais de ~40s sem nada na tela além da legenda, coloque um elemento leve (palavra-chave com caixa dourada, pílula pequena, zoom).

### 9.4 Render por partes
Render de VSL demora (~5 min por minuto de vídeo). Confira no `npx hyperframes render --help` se existe opção de faixa de tempo. Se não existir, divida o projeto em partes de ~90–120s cortando nas transições de capítulo (cada parte com seu trecho de `base.mp4` via `data-media-start` e seu pedaço do `words.json`), renderize cada parte em segundo plano e junte com o concat demuxer do ffmpeg antes do mix. Gere os efeitos sonoros pro vídeo inteiro de uma vez. Avise o operador do tempo estimado logo no começo.

## 10. Roteiro em espanhol (quando ele pedir pra criar)

**Primeiro carregue a skill `copy-de-anuncio` e escreva por ela** (seção "Copy: sempre pelo Arquiteto de Copy"). As regras abaixo complementam o Arquiteto com o que é específico de criativo LATAM e de VSL; se alguma parecer conflitar, vale a mais restritiva (nada inventado, nada do que ele mandou não citar).

Escreva **do zero em espanhol**, pensando como alguém do país, nunca traduzindo um roteiro BR palavra por palavra. Se ele mandar um roteiro BR pra adaptar, mantenha a estrutura e a promessa e reescreva a fala.

- **Criativo (duração que você escolher, de 15s até 3 min; em vídeo mais longo, aprofunde a cena da dor e quebre mais objeções antes do CTA)**: gancho de dor ou curiosidade em 1 frase (≤ 3s) → identificação rápida → o que é o produto com número concreto → como recebe (conforme as condições de entrega do briefing) → CTA com ação clara que aponta pro botão do anúncio (4.5).
- **VSL**: siga o mapa 9.1. Frases curtas, uma ideia por frase, perguntas que a pessoa responderia "sí" na cabeça, exemplos do dia a dia do país (moeda local, lugares comuns como mercado, tianguis no México, transporte, a família).
- Regras fixas da oferta em todo roteiro, inclusive VSL: sem PDF, sem preço, sem bônus, só o produto principal.
- Escreva os números do jeito que vão ser falados ("mil quinientos moldes") e anote ao lado como vão aparecer na tela ("+1,500 MOLDES").
- Passe tudo pelo passo 0.6 e pela seção 5 de `referencias/escrita-humanizada.md`. Leia em voz alta: se soa a dublagem ou a texto de chatbot, reescreva.
- Nunca invente depoimento, número de alunos, resultado, preço, garantia, escassez nem condição de entrega ou pagamento. Se precisar de prova e ele não deu, deixe marcado pra ele preencher e avise fora do texto.
- Entregue o roteiro em espanhol com a tradução em português do lado (pra ele aprovar entendendo tudo), e só gere voz/edite depois do ok dele.
