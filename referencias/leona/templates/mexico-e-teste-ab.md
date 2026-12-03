# Templates do México e roteador de teste A/B

## FUNIL MÉXICO - OTIMIZADO (base preferida pro México)
Id: `privado/config.json > leona.templates.mexico_otimizado` (versão mais recente; a primeira versão neutra é `leona.templates.mexico_base`). Espanhol mexicano, envia antes, aporte aberto, SPEI pela integração de pagamento com OXXO de reserva, downsell, upsell e downsell do upsell. Persona com áudio de abertura.

Sequência:
- Início → condicional PARTE 1 → +PARTE 1 → abertura: "¡Hola! ¿Cómo estás? 💛 / Guarda mi contacto rapidito, te mando un audio 👇" + áudio da persona (~35 s: o que é o produto, o que tem dentro, que abre no celular, que primeiro manda e depois a pessoa apoia) + 4 a 5 s.
- Oferta (espera 10 min, buffer 5 s): "Te mando el acceso al *[PRODUCTO]* ahorita, lo revisas con calma y, si te sirve, me apoyas con *$[VALOR] pesos* por transferencia o en OXXO... ¿Te lo mando? Contéstame *SÍ* 😊".
- Sem resposta: "¿Sigues por ahí? 😊 No tienes que pagar nada ahorita. Dime *SÍ* y te lo mando." → IA SÍ/NO (gpt-6-luna).
- SÍ ou talvez → +PARTE 2 → entrega (mensagem + link) → "lo que necesitas saber" + link → escada de aporte (ex.: 100 / 200 / *300* / 500, "mucha gente me apoya con $X") → cobrança SPEI de valor aberto (base no valor mínimo) pela integração principal; falha cai na integração reserva.
- NO na oferta → 1 min → downsell (~metade do valor: "...me apoyas con solo *$[VALOR DOWNSELL] pesos*... Vale solo hasta mañana") → IA → SÍ: mesma entrega com escada menor; NO: "No hay problema 😊 ¡Que Dios te bendiga!" → no pagó.
- Cobrança criada → dados SPEI (Banco / Beneficiario `{gateway.beneficiary}` / CLABE `{gateway.payment_code}` em mensagem separada) + imagem "¿HACES TU APORTE HOY?" → espera 35 min "En cuanto hagas tu aporte, el pago se confirma solito... si prefieres pagar en efectivo, dime *OXXO*" → IA principal (saída OXXO → +OXXOFRONT → OXXO fixo do valor mínimo) → lembretes até ~22 h citando o produto.
- **Não pedir comprovante**: a integração confirma sozinha ("me llega el aviso y aquí mismo te libero tus bonos extra. No tienes que hacer nada más 🎁"). A IA nunca pede foto ou captura.
- Pago → pixel Compra (MXN, `{gateway.value}`) → etiqueta de pago da oferta → agradecimento → venda aprovada (produto MX da oferta) → upsell.
- Upsell (1 min depois): "🎁 Ah, y antes de que te vayas..." + áudio curto + imagem do upsell → menu "Para quien compró hoy sale en *$[VALOR UPSELL] pesos* 😍 ⚠️ Esta condición solo aparece ahorita..." [💼 Sí, la quiero] [No, gracias], timeout 1 h → Sí: valor fixo do upsell; Não/timeout → downsell do upsell ("¡Te entiendo! 🙏 Como ya eres mi clienta, te dejo ... en *$[VALOR] pesos*...") uma vez, timeout 20 h → pago → entrega do upsell → pixel → venda aprovada (produto do upsell).
- Texto digitado nos menus → IA (SIM / NAO / padrão: responde e volta pro menu). Falhas das IAs voltam pra espera ou menu. Sem bloco de Notificação.

OXXO não aceita valor aberto: lista de valores ($130 / $200 / $300 "El más elegido ❤️" / $500 / "Otro monto") e, em "Otro monto", a IA extrai só o número (formato 250,00), um condicional confere a faixa (do mínimo até $10,000 MXN) e gera a ficha; fora da faixa: "Ese monto no me funciona para OXXO 😅 Tiene que ser desde $[MÍNIMO] hasta $10,000 MXN." Ficha OXXO: Referencia `{gateway.payment_code}` + código de barras `{gateway.payment_qrcode}`. Erro de cobrança: "Uy, tuve un problemita para generar tus datos de pago 😅..." → volta pro menu de pagamento.

## FUNIL MÉXICO (versão neutra de origem)
Id: `leona.templates.mexico_base`. Mesma lógica com aporte 130 / 200 / 300 / 500 MXN e menu de confiança "¿Puedo confiar en que, después de enviarte el material, realizarás el pago de los $130 MXN? ❤️" [Sí, puedes confiar 🤝] [Ahora no] (timeout 1 dia), entrega com PDF + link do Drive, menu "¿Cómo prefieres hacer tu aporte? 👇" [Transferencia SPEI] [Efectivo en OXXO], bônus automáticos depois do pago ("¡Recibido! 🙏🏻 Muchas gracias por tu aporte de *${gateway.value} MXN* ❤️" + "Como te prometí, aquí están tus [X] bonos extra 🎁👇"). Cobranças: 2 h → 8 h → 6 h → NÃO COMPROU.

## TESTE A/B DE FLOWS (roteador)
Id: `leona.templates.teste_ab`. 10 blocos. O anúncio aponta pro roteador; ele manda cada lead pra um de dois flows.
- Início → tem etiqueta "AB - FLOW A"? sim → Conexão de Fluxo A (lead que volta cai sempre no mesmo flow). Não → tem "AB - FLOW B"? sim → Conexão B. Não (lead novo) → Distribuidor 2 saídas (round-robin, prevent_repeat) → +etiqueta da variante + campo `ab_variante` = A/B → Conexão de Fluxo.
- Conexão de Fluxo encerra o roteador e inicia o destino (que precisa estar ativo e na mesma conta). Os destinos ficam vazios no template: preencher com os dois flows do teste.
- Medição: conversão = leads com a etiqueta AB que também ganharam FINAL/Pago no destino; ticket médio = cada destino registra a venda aprovada com um **produto próprio do teste**. Vence o braço com mais **lucro**, mesmo convertendo menos.
- Variante só de preço: duplicar o mesmo flow e mudar só o valor (ex.: R$10 x R$19,90 ou SPEI x OXXO a MX$100).
