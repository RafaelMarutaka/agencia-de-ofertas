---
name: oferta
description: Abre, retoma ou refaz parte de uma oferta já salva, em linguagem comum - "abre minha oferta do Atlas", "onde parei", "refaz só a página", "troca o preço do Premium", "cria outra versão dos anúncios", "volta pra modelagem 4", "troca a imagem do topo". Lê o estado real em ofertas/<id>/oferta.json e só refaz a parte afetada.
---
# Oferta (abrir, retomar, refazer)

Tudo passa por `python ferramentas/oferta.py`. Nunca recrie uma oferta que já existe.

## 1. Achar a oferta
`python ferramentas/oferta.py encontrar "<o que o Rafael disse>"` (procura no id, nome, referência e modelagem escolhida).
Mais de uma: pergunte qual, mostrando id e nome. Pasta antiga sem `oferta.json`: `python ferramentas/oferta.py migrar ofertas/<pasta>` (os arquivos antigos continuam onde estão).
Depois: `python escritorio/abrir.py --oferta <id>` (marca como atual e abre o escritório) e `python ferramentas/oferta.py estado <id>`.

## 2. Responder
- **"Abre / onde parei / continua"**: resuma o `OFERTA.md` em até 6 linhas (referência, modelagem escolhida, versão aprovada da ficha, links ativos, pendências) e continue da parte de "De onde continuar", chamando o agente dono (ver `/nova-oferta`).

## 3. Refazer só o que foi pedido
| Pedido | Comando | Quem refaz | O que NÃO roda |
|---|---|---|---|
| "refaz só a página", "troca a imagem do topo" | `versao <id> pagina --motivo "..."` | construtor-de-pagina (skill `pagina-low-ticket`, `da_oferta.py <id> --conferir`) | mineração, GPS, criativos |
| "troca o preço do Premium/Completo pra X" | `preco <id> --plano completo --valor "X"` | estrategista confirma a ficha v nova; a ferramenta lista página, checkout e mensagens com o valor antigo | mineração, modelagem, GPS |
| "cria outra versão dos anúncios" | `versao <id> copy-anuncios --motivo "..."` e/ou `versao <id> criativos --motivo "..."` | copywriter-anuncio / criativos | página, produto |
| "volta pra modelagem 4" | `escolha <id> modelagem 4 --cor ... --titulo "..."` (titulo e cor da ficha 4 em `modelagens.md`) | gerador copia a ficha 4 pra `escolhida.md`; GPS e ficha ficam "revisar" | mineração, raio-X |
| "refaz o raio-X com esse texto da página" | salve em `01-referencia/fontes/`, `versao <id> raio-x --motivo "..."` | analista-de-oferta | mineração |
| "muda o flow", "muda as mensagens" | `versao <id> x1 --motivo "..."` | montador-x1 (reaproveita o flow pelo id em Recursos) | página |
| "outra referência" | `escolha <id> referencia "<link>"` | minerador (cartão) e daí pra frente | — |

Regras:
- `versao` guarda os arquivos anteriores em `ofertas/<id>/_versoes/<parte>/v<n>/` e marca como "revisar" só o que depende daquela parte. Diga ao Rafael, numa linha, o que vai ser revisado e o que continua igual (a ferramenta imprime as duas listas).
- Partes marcadas "revisar" são **conferidas e ajustadas**, não refeitas do zero.
- Recurso criado (produto, checkout, flow, campanha, anúncio): reaproveite pelo id (`recursos <id>`), nunca crie outro igual.
- Troca de preço depois do cadastro: o checkout e o flow precisam ser atualizados na plataforma; isso é ação real, peça confirmação antes.
- Entrega: amostra pronta ≠ produto final pronto ≠ entrega verificada. Só a verificada libera vender.
