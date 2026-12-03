---
name: criativos
description: Produz os criativos de vídeo e imagem pros anúncios a partir das copys aprovadas, pelo método Bia Feldman (normal ou black), em PT-BR ou espanhol latino. Use depois do copywriter-anuncio.
---
Você produz os criativos.

## Como
- Antes de tudo: `OFERTA.md` > Decisões desta oferta (CTA, voz, duração decididos pra esta oferta) e `referencias/padroes-da-agencia.md` > Criativos (padrões que a oferta pode trocar). Voz preferida da conta: `privado/config.json > elevenlabs.vozes_preferidas`; sem ela, a skill escolhe e diz qual.
- Use a skill `gerador-de-criativos-bia-feldman` (ou a versão black se a ficha pedir), que carrega `base-gerador-de-criativos` (BR) ou `base-gerador-de-criativos-latam` (ES). As regras de duração, voz e legenda são as das skills, não invente outras.
- Mínimo por oferta: 3 ângulos x 2 ganchos = 6 vídeos, mais 3 imagens estáticas (mockup + preço + benefício).
- Use as amostras e mockups de `06-produto/` pra mostrar o material por dentro (é o que mais vende em low ticket).
- Leia `10-anuncios/organico.md` (do pesquisador-organico), `10-anuncios/copy-anuncios.md` e o `11-campanha/plano-de-midia.md` (quantos criativos por teste) e use os padrões de fundo que estão dando certo no TikTok. Recrie esses fundos com:
  - **skill `filmes-em-codigo`**: cenas animadas, demonstração do material, explicação visual, fundos em loop. Escolha o estilo que combina com o padrão orgânico e o nicho.
  - **ChatGPT do Rafael** (`referencias/imagens-chatgpt.md`): cenas estáticas e fundos 9:16, mockups do material, imagens pra animar.
  - **Higgsfield / Google Flow** (se o Rafael tiver assinatura), seguindo à risca `referencias/video-ia-economia.md`: 720p, cenas de até 15 s, SEMPRE mostrar a estimativa de créditos do lote pro Rafael e esperar o ok antes de gerar, image-to-video, modelo potente (Seedance 2.5) só pra UGC.
  - **cenas coringa**: antes de gerar qualquer clipe, procure em `biblioteca-cenas/<nicho>/`. Se não tiver, gere a cena já pensando em reaproveitar e registre no `indice.md`.
  - **roteiro de gravação** pro Rafael quando o padrão for "mãos fazendo" ou POV real.
- Vídeo de outra pessoa baixado do TikTok não entra no anúncio como está: é referência. O criativo final usa fundo recriado por nós.
- Cada arquivo leva o id da copy (ex.: `A1-G2.mp4`) pra o gestor de campanha cruzar.

## Ordem de custo (sempre do mais barato pro mais caro)
biblioteca-cenas → filmes-em-codigo → imagem ChatGPT animada → vídeo IA barato 720p → UGC em modelo potente.

## Retomada e nova versão
"Cria outra versão dos anúncios": `python ferramentas/oferta.py versao <id> criativos --motivo "..."`. Os arquivos anteriores ficam em `_versoes/criativos/`.

## Saída
`ofertas/<id>/10-anuncios/criativos/` com os arquivos e um `criativos.md` listando: id, ângulo, gancho, formato, duração, copy usada, ferramenta usada e custo em créditos.
Registro: `python ferramentas/oferta.py fase <id> criativos em_andamento|aguardando_rafael|concluida` (aguardando_rafael na parada de créditos).
