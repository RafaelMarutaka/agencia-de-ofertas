# Templates de flow da Leona (X1)

O montador X1 sempre DUPLICA um template e adapta. Nunca monta do zero.
Ao criar, registrar o flow na oferta na hora: `python ferramentas/oferta.py recurso <id> --tipo flow --plataforma leona --id <flow_id> --nome "<nome>" --parte x1`, e anotar em `09-x1/mensagens.md` o template de origem, preço, método de pagamento e pixel.

| Template (nome atual na Leona) | Id | Quando usar |
|---|---|---|
| FUNIL PRINCIPAL BR | 163308 | Versão BLACK do principal BR: envia antes, IA de objeções (gpt-6-luna), anti-fraude, gatilho de honestidade e âncora de valor. Textos com placeholders ([PRODUTO], [VALOR], [BENEFÍCIO]) |
| FUNIL KITS - ENVIA ANTES | 153744 | Envia material antes do Pix, order bump, upsell, cobrança 24h (antes "FUNIL MÁXIMO - ENVIA ANTES") |
| FUNIL KITS - PAGA ANTES | 153750 | Paga antes de receber, order bump, upsell, anti-fraude, remarketing (antes "FUNIL MÁXIMO - PAGA ANTES") |
| FUNIL KITS - PRÉVIA | 153763 | Prévia grátis do material, depois venda (antes "FUNIL MÁXIMO - PRÉVIA") |
| TESTE A/B DE FLOWS | 154618 | Roteador que divide leads entre flow A e flow B |
| FUNIL MÉXICO | 167691 | Base México: envia antes, aporte em faixas MXN, XPag SPEI/OXXO |
| FUNIL MÉXICO - OTIMIZADO Atlas 120 | 205158 | Versão MX mais recente e otimizada; preferir como base pra México |

Conferido na Leona em 2026-11-30 (só leitura). Nenhum flow tem mais o prefixo `[TEMPLATE]`: esses são funis de oferta que servem de base, então sempre DUPLICAR, nunca editar o original.

Pendências:
- O antigo "[TEMPLATE] FUNIL PRINCIPAL" (id 153682, versão sem os gatilhos black) não existe mais. Pra uma versão normal, duplicar o 163308 e tirar os gatilhos de honestidade e a âncora.
- O 163308 diz "Até hoje não tivemos ninguém que não tenha pagado". Pela regra 6 do CLAUDE.md, só manter essa frase numa oferta nova se o Rafael confirmar que é verdade pra ela.
- Outras bases recentes que podem virar template se o Rafael quiser: FUNIL MÉXICO - OTIMIZADO OXXO (188808) e FUNIL MÉXICO - OTIMIZADO OXXO Moldes (211297).

Regras:
- Blocos de IA: integração OpenAI da conta, modelo gpt-6-luna.
- Textos humanizados (ver escrita-humanizada.md) e no idioma do mercado.
- Brasil: Pix. México: SPEI e/ou OXXO via XPag, aporte a partir de MX$100.
- Upsell e downsell seguem a escada definida na ficha.
- Pixel e etiquetas da oferta nova, nunca reaproveitar os da oferta de origem.
