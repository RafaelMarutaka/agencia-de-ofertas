# Templates "FUNIL KITS" (ENVIA ANTES, PAGA ANTES, PRÉVIA)

Ids na Leona: `privado/config.json > leona.templates.envia_antes`, `.paga_antes`, `.previa`. Os três têm o mesmo esqueleto (~50 blocos): apresentação com 3 variações, order bump de KIT COMPLETO, upsell pós-pagamento, IA validadora e cobrança/remarketing em até 24 h. Diferem no momento em que o material é entregue.

| Template | Quando usar |
|---|---|
| ENVIA ANTES | envia o material antes do Pix, com bump e upsell |
| PAGA ANTES | só libera depois do comprovante validado |
| PRÉVIA | manda uma amostra grátis, vende o completo depois |

Placeholders comuns: [NOME DA ATENDENTE] (`persona_atendente_padrao.nome`), [PRODUTO], [FORMATO], [BENEFÍCIO 1-3], [BÔNUS 1-2], [RESULTADO PRINCIPAL], [VALOR CHEIO], [VALOR BÁSICO], [KIT EXTRA], [VALOR CHEIO KIT], [VALOR COMPLETO], [VALOR ÂNCORA], [O QUE TEM NO COMPLETO], [PRÉVIA DO PRODUTO], [ARQUIVOS DO KIT COMPLETO], [ARQUIVOS DO PRODUTO PRINCIPAL], [PRODUTO UPSELL], [O QUE É / RESULTADO DO UPSELL], [VALOR CHEIO UPSELL], [VALOR UPSELL], [ARQUIVOS DO UPSELL], [CHAVE PIX], [NOME NO PIX], [NOME COMPLETO NO BANCO].

## Entrada (igual nos três)
Início → condicional PARTE 1. Não tem: +PARTE 1 → Distribuidor 3 → 3 apresentações → menu. Tem: condicional PARTE 2 (tem: aguarda comprovante; não tem: menu).
- Apresentação 1: "Oi, tudo bem? Eu sou a [NOME DA ATENDENTE] 💛 Obrigada por me chamar aqui!" / 3 s / "🔥 Você está diante da oportunidade de ter acesso a *[PRODUTO]*!\n\n✅ [BENEFÍCIO 1]\n✅ [BENEFÍCIO 2]\n✅ [BENEFÍCIO 3]\n\n🎁 E ainda leva de bônus: [BÔNUS 1] e [BÔNUS 2]" / 3 s / msg 3 (muda por template, abaixo).
- Apresentação 2: "Oii! Aqui é a [NOME DA ATENDENTE] 💛 Que bom que você me chamou!" / "✨ Com o *[PRODUTO]* você vai [RESULTADO PRINCIPAL]!\n\n✅ ... \n\n🎁 Bônus inclusos: [BÔNUS 1] e [BÔNUS 2]" / msg 3.
- Apresentação 3: "Olá! Tudo bem? Sou a [NOME DA ATENDENTE] 💛 Obrigada pelo contato!" / "💡 Descubra como [RESULTADO PRINCIPAL] com o *[PRODUTO]*.\n\n✅ ... \n\n🎁 E de presente: [BÔNUS 1] e [BÔNUS 2]" / msg 3.

### Msg 3, menu e IA por template
| | ENVIA ANTES | PAGA ANTES | PRÉVIA |
|---|---|---|---|
| Msg 3 (exemplo da saída 1) | "O valor normal é ~R$[VALOR CHEIO]~, mas hoje você leva por apenas *R$[VALOR BÁSICO]* 😍\n\nE pra mostrar nossa confiança, a gente envia o material *primeiro*: você recebe, confere e só depois faz o Pix 🤝" | "...hoje você leva por apenas *R$[VALOR BÁSICO]* 😍\n\nÉ bem simples: você faz o Pix, me manda o comprovante e recebe *na hora*, aqui mesmo no WhatsApp ⚡" | "E o melhor: antes de tudo eu te mostro uma *prévia grátis* pra você ver a qualidade com os seus próprios olhos 👀\n\nSe gostar, hoje ele sai de ~R$[VALOR CHEIO]~ por apenas *R$[VALOR BÁSICO]* 😍" |
| Menu (timeout 1 h) | "Quer que eu te envie o *[PRODUTO]* agora? ⭐" [✅ Sim, pode enviar] [❌ Agora não] | "Quer garantir o seu *[PRODUTO]* agora? ⭐" [✅ Quero garantir] [❌ Agora não] | "Quer que eu te mande a prévia do *[PRODUTO]* agora? 👀" [👀 Quero ver] [❌ Agora não] |
| Timeout do menu | aguarda 20 h "Oi 😊 passei só pra saber se você ainda tem interesse no *[PRODUTO]*…\n\nPosso te enviar? É só me responder *SIM* 💛" | "...A condição de hoje ainda está de pé! Quer garantir? É só me responder *SIM* 💛" | "Oi 😊 separei uma *prévia grátis* do *[PRODUTO]* pra você dar uma olhada…\n\nQuer que eu te mande? É só me responder *SIM* 💛" |
| IA: fecho | "É só tocar em *Sim, pode enviar* aqui embaixo que eu já te mando 👇" | "É só tocar em *Quero garantir* aqui embaixo 👇" | "É só tocar em *Quero ver* aqui embaixo 👇" |
| IA: "É golpe?" | "Pode ficar tranquila, eu mando o material antes pra vc ver, só depois vc faz o Pix 💖" | "Você paga pelo Pix, me manda o comprovante e eu libero na hora 💖" | "Você vê a prévia antes e só paga se gostar 💖" |

"Agora não" → "Sem problema 😊\nSe mudar de ideia, é só me chamar aqui. Fica com Deus! 🙏" → NÃO COMPROU. Falha da IA → mensagem de "não entendi" → volta pro menu.

## Order bump (KIT COMPLETO), timeout 30 min
ENVIA ANTES começa "Perfeito! Antes de te enviar, tenho uma condição especial só pra hoje 👇"; PAGA ANTES "Perfeito! Antes do Pix, tenho uma condição especial só pra hoje 👇"; PRÉVIA manda antes a prévia ("Olha só uma prévia do que você vai receber 👀👇" / "📎 [PRÉVIA DO PRODUTO]" / 8 s / "E isso é só uma pequena parte! ✨\n\nO material completo tem [O QUE TEM NO COMPLETO], e ainda vem com [BÔNUS 1] e [BÔNUS 2] 🎁") e abre com "Gostou? 😍 Pra liberar o material completo, tenho uma condição especial só pra hoje 👇".
Corpo: "🎁 *KIT COMPLETO*\n[PRODUTO] + [KIT EXTRA] + todos os bônus\nDe ~R$[VALOR CHEIO KIT]~ por *R$[VALOR COMPLETO]*\n\n📦 *SÓ O PRINCIPAL*\n[PRODUTO] por *R$[VALOR BÁSICO]*\n\nQual você prefere?" [🎁 Kit completo] [📦 Só o principal]. Principal, texto e timeout → KIT BÁSICO.
(A frase "A maioria das pessoas escolhe o kit completo" do template original só entra com dado real: regra geral 6.)

## Pagamento
"🤍 *DADOS PARA PAGAMENTO PIX*\nChave (telefone): [CHAVE PIX]\nNome: [NOME NO PIX]\n\nValor: *R$[VALOR BÁSICO ou COMPLETO]*" + (ENVIA ANTES: "💗 Se quiser ajudar ainda mais o projeto, pode mandar o valor que sentir no coração.\nAs últimas pessoas mandaram *R$[VALOR ÂNCORA]*… conto com a sua boa fé 💓"; PAGA ANTES/PRÉVIA: "⚡ Assim que eu confirmar o seu comprovante, te envio *tudo na hora* aqui no WhatsApp.") + "👇 Vou te mandar o botão do Pix pra você só copiar e colar" → botão PIX.
ENVIA ANTES entrega os arquivos antes desse bloco ("Combinado! 🤗 Tô te enviando o material agora 👇" / "📎 [ARQUIVOS...]").
Aguarda comprovante 2 h: "Assim que fizer o Pix, me manda o *comprovante* (print ou PDF) aqui que eu libero na hora ⚡\n\nConfere só se foi para *[NOME NO PIX]* (chave [CHAVE PIX]) 🙏" (ENVIA ANTES: "...aqui, tá? ❤️").
Válido → pago → pixel → FINAL → venda aprovada → (PAGA ANTES/PRÉVIA) "Pagamento confirmado ✅ Muito obrigada! 🙏💖\n\nAqui está o seu *[PRODUTO / KIT COMPLETO]* 👇" + arquivos → upsell. Recebedor errado → aviso de fraude (ver `principal-br.md`, sem a frase "material completo" no PAGA ANTES) → Pix de novo.

## Cobrança / remarketing (respostas → IA validadora)
- ENVIA ANTES: 2 h → 3 h "Oi! 🥰 Passando pra lembrar do Pix do material que te enviei.\n\nVocê aceitou o envio e a gente confiou em você 🤝\n\nChave (telefone): [CHAVE PIX]\n[NOME NO PIX]" → 4 h "Conseguiu dar uma olhada no material? 😊\n\nAinda não recebi o seu Pix. Assim que fizer, me manda o comprovante aqui que eu já registro certinho 🙏" → 4 h "Por favor, não deixe nosso trabalho prejudicado 🙏\n\nEnviamos todo o material antes do pagamento porque confiamos em você. O valor combinado é bem pequeno perto de tudo que você recebeu 💛" → 4 h "Você poderia pelo menos nos responder? 😢\n\nSe tiver qualquer dificuldade com o Pix, me fala que eu te ajudo." → 1 dia "Última mensagem sobre isso 🙏\n\nContamos com a sua honestidade para fazer o Pix do valor combinado.\nChave (telefone): [CHAVE PIX]\n[NOME NO PIX]" → NÃO COMPROU.
- PAGA ANTES / PRÉVIA: 2 h → 3 h "Oi! 🥰 Seu acesso ao *[PRODUTO]* ainda está reservado aqui." (PRÉVIA: "O que achou da prévia?") "É só fazer o Pix e me mandar o comprovante que eu libero na hora ⚡" + chave → 4 h "Ficou alguma dúvida sobre o *[PRODUTO]*? 😊 Me fala aqui que eu te ajudo." → 4 h "⏳ Passando pra avisar: essa condição de *R$[VALOR BÁSICO]* é só por hoje.\n\nDepois volta pro valor cheio de R$[VALOR CHEIO]..." → 1 dia "Última mensagem sobre isso 🙏 ..." → NÃO COMPROU.
  (Os textos originais tinham "Muita gente já está usando e tendo [RESULTADO]" e "vou liberar a sua vaga pra outra pessoa": só use se for verdade, regra geral 6.)

## Upsell (igual nos três), menu timeout 2 h
"🎁 Como você já é cliente, liberei uma oferta *só pra quem comprou hoje* 👇\n\n⭐ *[PRODUTO UPSELL]*\n[O QUE É / RESULTADO DO UPSELL]\n\nDe ~R$[VALOR CHEIO UPSELL]~ por *R$[VALOR UPSELL]*\n\n⚠️ Essa condição some quando você sair da conversa. Quer aproveitar?" [🎁 Quero aproveitar] [Não, obrigado].
Não → "Tudo bem! 💛 Aproveite muito o seu material.\nQualquer dúvida, é só me chamar aqui ✨". Quero → PIX [VALOR UPSELL] → aguarda 20 h "Assim que fizer o Pix de *R$[VALOR UPSELL]*, me manda o comprovante aqui que eu já te libero o *[PRODUTO UPSELL]* 🎁" → IA validadora → UPSELL PAGO → venda aprovada (produto próprio do upsell) → "Pagamento confirmado ✅\n\nAqui está o seu *[PRODUTO UPSELL]* 🎁👇" / arquivos / "Prontinho! Agora você tem o pacote completo 🙌\n\nMuito obrigada pela confiança, qualquer dúvida é só me chamar aqui 💛".
