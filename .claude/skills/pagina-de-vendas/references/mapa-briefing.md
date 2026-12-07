# Do briefing pro JSON

| Campo do briefing | Vira o quê na página | Campo no JSON |
|---|---|---|
| TÍTULO | nome do produto, capa do mockup, rodapé, meta title, garantia, FAQ | `produto`, `mockup.titulo`, `meta.titulo`, `rodape.marca` |
| NICHO / SUBNICHO | cores (`cores.principal`/`destaque`), estilo, ícones, vocabulário das dores, badge do hero | `cores`, `visual`, `hero.badge` |
| COMUNICAÇÃO | `hero.sub` (quase literal, humanizada) e a 1ª dor | `hero.sub`, `dores.itens[0]` |
| ENTREGA (formato + número) | H1 com o número, selo do mockup, contador, "o que está incluído", entrega, FAQ "como recebo" | `hero.titulo`, `mockup.numero`, `hero.contador`, `incluido.itens`, `entrega` |
| PÚBLICO | seção "Para quem é" (4 perfis, cada um com 1 frase de dor própria) | `publico.itens` |
| MECANISMO/PROMESSA | 2ª frase do `hero.sub`, subtítulo das prévias, item do incluído | `previas.sub`, `incluido.itens` |
| DIFERENCIAL | item do incluído, conteúdo das fichas de prévia, FAQ "serve pra mim?" | `incluido.itens`, `previas.fichas` |
| PLANOS e PREÇOS | cards Básico x Completo, pop-up, CTA final ("por menos de R$ 11"), "De R$" | `planos`, `upsell`, `final.texto` |
| BÔNUS | cards de bônus, lista do Completo, total, FAQ da diferença entre planos | `bonus.itens` |

## Campos que o briefing não traz (você escreve)

- `dores`: 5 cenas concretas do dia a dia do público, em 2ª pessoa, verbo no presente,
  com detalhe do nicho (nome de peça, situação, prejuízo). Uma delas sobre dinheiro/tempo perdido.
- `previas.fichas`: 6 fichas de exemplo com problema real do nicho, 3 causas e um
  "Confira primeiro: …". Conhecimento técnico correto, nada inventado.
- `conta`: quanto o problema custa (visita técnica, retrabalho, material jogado fora). Sem
  inventar número de preço: comparar com o próprio preço do produto.
- `faq`: 7 perguntas (serve pra mim/meu equipamento? preciso saber X? como recebo? dá pra
  imprimir? substitui o profissional? diferença entre planos? e se eu não gostar?).
- `metodo` (quando couber): 3 a 6 passos de uso, tirados do MECANISMO.
- `ganhos` (só renda extra): `linhas` tipo ["5 consertos por mês", "R$ 1.500"] + `nota` com a
  base do cálculo e "valores variam por região".
- `compativel` (quando o público pergunta "serve pro meu?"): tipos/marcas + `nota` sem vínculo.
- `final`: título "A PRÓXIMA <situação de dor> | *NÃO PRECISA <consequência>*" + preço âncora.

## Pendências pra avisar no fim

- `planos.basico.link`, `planos.completo.link`, `upsell.link` (checkout Wiapy ou outro)
- `rastreio.meta_pixel_id` e `rastreio.utmify_pixel_id`
- imagens reais (mockup, capas de bônus) se ele tiver
- prova social real, se ele quiser ligar depoimentos, nudge com % ou pop-up de vendas
