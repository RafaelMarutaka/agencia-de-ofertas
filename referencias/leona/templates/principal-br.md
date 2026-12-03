# Template "FUNIL PRINCIPAL BR" (versão BLACK do Principal)

Id na Leona: `privado/config.json > leona.templates.principal_br`. Quando usar: Brasil, envia antes, com mais gatilhos, variações de headline e IA de objeções. É a base de "Principal" e de "Principal Black": pra versão normal, tire os gatilhos de honestidade e a âncora (marcados com **[BLACK]**).
62 blocos. Mesma estrutura, tempos e organização do canvas do funil Massoterapia Chinesa Real (o primeiro funil validado do Rafael), com textos neutros.

Placeholders: [PRODUTO], [BENEFÍCIO 1-3], [RESULTADO PRINCIPAL], [VALOR], [VALOR 1-3], [VALOR ÂNCORA], [BÔNUS 1-3], [FORMATO], [RESPOSTA SOBRE O FORMATO/NÍVEL/CERTIFICADO], [ARQUIVOS DO PRODUTO], [CHAVE PIX] (`leona.pix_br.chave`), [NOME NO PIX] (`leona.pix_br.nome_exibido`), [NOME COMPLETO NO BANCO] (`leona.pix_br.nome_completo_no_banco`).

## Entrada e oferta
- Início → condicional etiqueta PARTE 1. Tem: pula pro condicional PARTE 2. Não tem: +PARTE 1 → Distribuidor 6 saídas (prevent_repeat) → 6 headlines → menu.
- Headlines (cada uma seguida de "* [BENEFÍCIO 1] / * [BENEFÍCIO 2] / * [BENEFÍCIO 3]"):
  1. "🔥 Você está diante da oportunidade de ter acesso a *[PRODUTO]*!"
  2. "🔥 Chegou a sua chance de ter acesso a *[PRODUTO]*!"
  3. "🔥 Descubra como [RESULTADO PRINCIPAL] com *[PRODUTO]*."
  4. "🔥 Aprenda [RESULTADO PRINCIPAL] com *[PRODUTO]*, de forma prática e fácil de aplicar."
  5. "🔥 Tenha acesso a *[PRODUTO]* e [RESULTADO PRINCIPAL] no dia a dia."
  6. "🔥 Domine [RESULTADO PRINCIPAL] com *[PRODUTO]*."
- Preço (delay 3 s): "Tudo isso por apenas *R$[VALOR]*.\nPra mostrar nossa confiança, a gente envia todo o material primeiro.\nVocê recebe, confere tudo e só depois faz a contribuição de *R$[VALOR]*.\nSe sentir no coração de ajudar com um valor maior, a gente fica ainda mais grata ❤️"
- **[BLACK]** delay 3 s: "Conto com sua honestidade!\n\nAté hoje não tivemos ninguém que não tenha pagado, então fico feliz em poder confiar em você 🙏" (só manter se for verdade pra oferta: regra geral 6).
- Menu "❤️ Pode ser?" [Sim, me comprometo] / [Não envie], timeout 1 dia. Sim → condicional PARTE 2. Não → "Sem problema 😊\nFica com Deus! 🙏" → NÃO COMPROU. Timeout → NÃO COMPROU. Texto → IA de objeções.

## IA de objeções
gpt-6-luna, `{last_message}`, entende áudio, resposta em `ai.response`, auto_send desligado. Contexto: atendente simpática oferecendo *[PRODUTO]* ([FORMATO] + bônus), material enviado antes, contribuição de R$[VALOR] depois. **[BLACK]** "A gente conta com a honestidade dele." Nunca terminar com pergunta, sempre levar aos botões ("É só confirmar aqui embaixo que eu já te envio 👇"). Positivo → `#positivo`, negativo → `#negativo`, dúvida → até 3 linhas. Guia: É PDF? [RESPOSTA SOBRE O FORMATO] · Como recebo? aqui no WhatsApp, na hora · Serve pra iniciante? [RESPOSTA SOBRE NÍVEL] · É golpe? mando antes, só depois contribui (**[BLACK]** "Conto com sua honestidade 💖") · Valor? só R$[VALOR] depois de receber · Certificado? [RESPOSTA SOBRE CERTIFICADO] · Tem vídeo? não, é material em [FORMATO]. Sem travessão na saída.
Roteamento: contém #positivo → PARTE 2; contém #negativo → "Sem problema"; senão `{ai.response}` (typing 3 s) → menu. Falha → "Desculpa, não consegui entender sua mensagem 😊\nÉ só tocar em uma das opções aqui embaixo 👇" → menu.

## Entrega e pagamento
- PARTE 2 já existe: "Oi! 😊 O seu material de *[PRODUTO]* já foi enviado aqui em cima na conversa.\n\nAssim que fizer o Pix, me manda o *comprovante* por aqui, tá? ❤️\nChave Pix: [CHAVE PIX] ([NOME NO PIX])" (**[BLACK]** + "\n\nConto com sua honestidade!") → aguarda 2 h.
- Não existe: +PARTE 2 → Distribuidor 6 frases curtas ("Estamos te enviando" / "Certo, irei te enviar" / "Ok! Enviando tudo agora" / "Estou fazendo o envio" / "Te enviaremos agora mesmo" / "Segue abaixo o material") → "📎 [ARQUIVOS DO PRODUTO]" (um por ação, 2 s).
- Pagamento: 1) "Informações de pagamento:\n- Chave pix Telefone: [CHAVE PIX]\n- Nome: [NOME NO PIX]" 2) "Pague o que *sentir no coração para me ajudar* com esse projeto\n\nR$ [VALOR 1], R$ [VALOR 2] ou R$ [VALOR 3]\n💗 Ou o valor que sentir no coração!\n\n*Pagamento único.* Escolha o valor, meu anjo...\n\n*DEUS ABENÇOE!*" → **[BLACK]** delay 4 s "As últimas pessoas mandaram uma contribuição de *R$[VALOR ÂNCORA]*. Conto com sua boa fé pra ajudar meu projeto 💓" → 3) "Observações após a contribuição:\n\n* Acesso vitalício a *[PRODUTO]*\n* Bônus inclusos: [BÔNUS 1], [BÔNUS 2] e [BÔNUS 3]\n* Você pode baixar e consultar o material sempre que quiser\n\nPara facilitar, vou te enviar a chave Pix separada..." → botão PIX R$[VALOR] (merchant [NOME NO PIX]).
- Pós-Pix: "Como o material já tá com você, depois que fizer o Pix me manda o *comprovante* aqui, tá? Assim eu confirmo certinho a sua contribuição ❤️\n\nE depois me dá um feedback dos arquivos, por favor 🙏🏻🥰" (**[BLACK]** + "\n\nConto com sua honestidade e confiança!") → aguarda 2 h.

## Comprovante
Toda resposta → IA validadora (regras em `../padroes.md`). Válido → pagamento_status=pago → pixel Compra `{comprovante.valor}` → FINAL → venda aprovada (produto da oferta, cliente `{comprovante.nome_pagador}`) → agradecimento ("...fico muito feliz que você valorizou o material e confiou no meu trabalho...") → se tinha TENTOU ENGANAR: "Pagamento confirmado ✅ Obrigada por resolver!" + reenvio dos arquivos + remove TENTOU ENGANAR e NÃO COMPROU.
Recebedor errado → +TENTOU ENGANAR +NÃO COMPROU → "⚠️ *Atenção.*\n\nO comprovante que você enviou *NÃO é de um pagamento para a nossa conta*. Esse Pix foi feito para outra pessoa.\n\nNós confiamos em você e enviamos todo o material *antes* de receber, porque você se comprometeu a pagar. Mandar o comprovante de outro pagamento como se fosse o nosso é uma falta de respeito com quem trabalha honestamente, e *pode configurar fraude*: toda esta conversa fica registrada.\n\nFaça o Pix de *R$[VALOR]*, como combinado, para:\n*[NOME COMPLETO NO BANCO]*\nChave (telefone): [CHAVE PIX]\n\ne envie o comprovante correto aqui." → botão PIX → aguarda.
Inválido/falha → "Ainda não consegui confirmar o seu pagamento por aqui 🙏\n\nAssim que fizer o Pix, me manda a *foto ou print do comprovante* aqui no WhatsApp.\n\nConfere só se o Pix foi para *[NOME NO PIX]* (chave: [CHAVE PIX]) ❤️" → aguarda.

## Cobranças (resposta em qualquer Aguarda → IA validadora)
2 h → CHAMADA1 → aguarda 3 h: "Oi, {first_name}! 🥰\n\nTe enviei o material completo e vi que o pagamento ainda não chegou por aqui.\n\nVocê aceitou o envio e avisamos que o Pix seria feito hoje. Conto com sua contribuição pra continuar o projeto e ajudar mais pessoas 🙏\n\nO Pix é de R$[VALOR].\nChave Pix: [CHAVE PIX] ([NOME NO PIX])"
→ CHAMADA2 → "Por que você visualiza nossas mensagens e não responde?\n\nA gente confiou em você e enviou o material antes do pagamento.\n\nPrecisamos do seu pagamento pra que o nosso trabalho não fique prejudicado." → aguarda 4 h "Por favor, precisamos do seu pagamento.\n\nNosso trabalho está ficando prejudicado. Você aceitou o envio do material e avisamos que o valor era R$[VALOR]."
→ CHAMADA3 → "Por que você aceitou o envio do material? Isso é nosso trabalho, não deveria prejudicar 😢" → aguarda 4 h "Você poderia pelo menos nos responder?"
→ CHAMADA4 → "Por favor, responde 😢🙏🏻" → aguarda 4 h "Por que você pediu para enviar o material?"
→ CHAMADA5 → "Precisamos de um retorno seu" → aguarda 1 dia "Você não vai responder? 😔😢" → NÃO COMPROU.
(Confira que a fila inteira cabe nas 24 h da API oficial a partir da última mensagem do lead.)

Solto no canvas: convite pro grupo exclusivo (delay 21 s, "LINK DO GRUPO"), desconectado; ligar só se a oferta tiver grupo.
