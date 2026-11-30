# Templates de flow da Leona (X1)

O montador X1 sempre DUPLICA um template e adapta. Nunca monta do zero.
Ao terminar, registrar no `status.md` da oferta: nome do flow, id, template de origem, preço, método de pagamento, pixel.

| Template | Id | Quando usar |
|---|---|---|
| [TEMPLATE] FUNIL PRINCIPAL | 153682 | Padrão BR: envia antes, IA de objeções, anti-fraude |
| [TEMPLATE] FUNIL PRINCIPAL BLACK | 163308 | Igual ao principal, com gatilhos de honestidade e âncora de valor |
| [TEMPLATE] FUNIL MÁXIMO - ENVIA ANTES | 153744 | Envia material antes do Pix, order bump, upsell, cobrança 24h |
| [TEMPLATE] FUNIL MÁXIMO - PAGA ANTES | 153750 | Paga antes de receber, order bump, upsell, anti-fraude, remarketing |
| [TEMPLATE] FUNIL MÁXIMO - PRÉVIA | 153763 | Prévia grátis do material, depois venda |
| [TEMPLATE] TESTE A/B DE FLOWS | 154618 | Roteador que divide leads entre flow A e flow B |
| FUNIL NEUTRO MÉXICO | 167691 | Base México: envia antes, aporte em faixas MXN, XPag SPEI/OXXO |
| FUNIL MÉXICO - OTIMIZADO (ex.: Atlas 120, 205158) | 205158 | Versão MX mais recente e otimizada; preferir como base pra México |

Regras:
- Blocos de IA: integração OpenAI da conta, modelo gpt-6-luna.
- Textos humanizados (ver escrita-humanizada.md) e no idioma do mercado.
- Brasil: Pix. México: SPEI e/ou OXXO via XPag, aporte a partir de MX$100.
- Upsell e downsell seguem a escada definida na ficha.
- Pixel e etiquetas da oferta nova, nunca reaproveitar os da oferta de origem.
