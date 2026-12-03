# Templates de flow da Leona (X1): qual usar

O montador X1 sempre DUPLICA um template e adapta. Nunca monta do zero e nunca edita o original.
Etapa: na hora de escolher a base do flow (depois da ficha aprovada). Padrões gerais e onde registrar o flow criado: `referencias/leona/padroes.md`.

Os ids são da conta do operador e ficam em `privado/config.json > leona.templates` (conta nova: duplique os templates na sua Leona, ou importe, e preencha os ids; enquanto não houver, a montagem fica bloqueada e o montador entrega `09-x1/mensagens.md` e `09-x1/flow.md` prontos).

| Template | Campo do config | Quando usar | Textos e estrutura |
|---|---|---|---|
| FUNIL PRINCIPAL BR (Principal Black) | `principal_br` | Brasil, envia antes, mais gatilhos, 6 headlines, IA de objeções e anti-fraude | `leona/templates/principal-br.md` |
| FUNIL KITS - ENVIA ANTES | `envia_antes` | envia antes do Pix, com order bump e upsell | `leona/templates/kits-envia-antes-paga-antes-previa.md` |
| FUNIL KITS - PAGA ANTES | `paga_antes` | só libera depois do comprovante | idem |
| FUNIL KITS - PRÉVIA | `previa` | amostra grátis antes, vende o completo | idem |
| FUNIL MÉXICO - OTIMIZADO | `mexico_otimizado` | México: preferir como base | `leona/templates/mexico-e-teste-ab.md` |
| FUNIL MÉXICO (neutro) | `mexico_base` | México, versão de origem | idem |
| TESTE A/B DE FLOWS | `teste_ab` | dividir leads entre dois flows ou dois preços | idem |

Funil do concorrente → base:
| Funil do concorrente | Base |
|---|---|
| Duas partes, enxuto, envia antes (o mais comum) | Principal BR sem os gatilhos black (ou um funil "SIMPLES" de oferta anterior, se o operador tiver) |
| Envia antes com mais gatilhos, variações e objeções | Principal BR |
| Envia antes com order bump e upsell | KITS - ENVIA ANTES |
| Cobra antes de entregar | KITS - PAGA ANTES |
| Amostra grátis e vende o resto | KITS - PRÉVIA |
| México, SPEI ou OXXO | MÉXICO - OTIMIZADO |
| Comparar dois funis ou dois preços | TESTE A/B DE FLOWS |

Regras: blocos de IA com a integração OpenAI da conta e `gpt-6-luna`; textos humanizados (`escrita-humanizada.md`) no idioma do mercado; Brasil Pix, México SPEI/OXXO a partir de MX$100; upsell e downsell pela escada da ficha; pixel, etiquetas e produto da venda aprovada sempre da oferta nova.
Antes de montar, confira na Leona (só leitura) se os ids do config ainda existem e batem com os nomes; corrija o config se mudaram.
Pendências conhecidas: a frase "Até hoje não tivemos ninguém que não tenha pagado" do Principal BR só fica numa oferta nova se o operador confirmar que é verdade pra ela.
