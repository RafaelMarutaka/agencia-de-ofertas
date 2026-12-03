# Material do produto (quem produz é você)

A agência define **o que** a oferta vende (ficha aprovada em `05-ficha/ficha.md`: produto, formato, quantidade, planos e bônus).
**Você produz o material.** Esta pasta é onde ele entra. Nada aqui trava a agência: página, X1, copy e criativos andam sem ele e
o que depender do material fica marcado como pendente até você mandar.

| Pasta | O que colocar | A agência usa pra |
|---|---|---|
| `capa/` | capa do produto (PNG/JPG) | mockups da página, dos criativos, do X1 e do checkout |
| `amostras/` | páginas reais do material (prints ou PDFs de 3 páginas, por exemplo) | galeria "por dentro", demonstrações nos criativos, prévia no X1 |
| `final/` | o arquivo final (ou deixe vazio e mande só o link) | entregável do checkout e link de entrega do X1 |
| `bonus/` | arquivos ou capas dos bônus | capas dos bônus e mockup do kit |
| `outros/` | vídeos ou prints do material em uso | criativos |
| `mockups/` | **gerado pela agência** a partir do que você mandou | página, criativos, checkout |

Depois de colocar os arquivos (ou se preferir mandar só links), avise na conversa, por exemplo:
- "Já fiz o PDF, usa essa capa e essas três páginas na página de vendas."
- "O produto está pronto, usa esse link."

A agência registra com `python ferramentas/oferta.py material <id> --tipo capa|amostra|produto|bonus|outro --arquivo <caminho> | --link <url>`
e marca pra revisar só as peças que usam aquele material. A lista do que já chegou e do que falta fica em `OFERTA.md` > "Material".

Regra: a agência nunca apresenta uma página inventada como amostra real do seu produto. Sem amostra sua, a galeria e as
demonstrações ficam pendentes (ou usam desenho claramente ilustrativo, sem fingir ser o material).
