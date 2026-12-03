---
tarefas: mostrar ficha no celular; mostrar pdf no celular; mostrar molde, apostila, página ou app dentro de um celular ou tablet; mockup de produto digital no criativo; demonstrar o produto legível no feed
tema: produto na tela, mockup animado, demonstração
ferramenta: HTML + Playwright + ffmpeg (prova da agência); HyperFrames Device Frame Stage; HyperFrames iOS 26 Liquid Glass
verificacao: tecnica-reproduzida-pela-agencia
fonte: https://hyperframes.heygen.com/catalog/components/device-frame-stage
publicado: 2026-12-03 (prova da agência; documentação do HyperFrames lida na versão de 03/12/2026)
criado: 2026-12-03
atualizado: 2026-12-03
resumo: Ficha dentro de um celular que sobe, rola devagar e aproxima um passo; fica legível em 360 px de largura se o texto tiver pelo menos uns 38 px num quadro de 1080.
---
# Mostrar uma ficha ou PDF dentro do celular, legível no feed

## Efeito observado
Na prova da agência (`conhecimento/provas/ficha-no-celular/prova.mp4`, 4,5 s, 1080x1920):
- 0,0 a 1,1 s: o celular sobe e assenta;
- 1,4 a 3,2 s: a ficha rola devagar dentro da tela;
- 3,2 a 4,2 s: aproxima no passo 3.

Os quadros reduzidos para 360 px de largura, o tamanho de um vídeo no feed, ficam em `quadros-360.png`, e o texto dos passos dá pra ler.

Na referência do HyperFrames, o componente Device Frame Stage põe um celular ou tablet como objeto de cena, com uma área de tela para qualquer interface. O celular entra em 1,08 s (subir e assentar), segura e flutua de leve. A documentação proíbe girar o aparelho ou passar reflexo: o aparelho serve à tela.

## Problema que resolve
Mostrar o produto do Rafael (ficha, molde, página do PDF, app) dentro de um celular sem virar um borrão ilegível. Prova que o produto existe e como ele é, que é o que o comprador low ticket quer ver.

## Ferramenta e método
1. A página real do Rafael (print ou PNG da amostra em `06-produto/amostras/`) vai como imagem ou HTML dentro da `#tela`.
2. A animação é controlada por tempo: `window.render(t)` posiciona tudo no segundo `t`, e o Playwright tira um quadro por passo, a 15 fps nesta prova (30 fps no criativo final).
3. O ffmpeg junta os quadros: `ffmpeg -framerate 15 -i f%03d.png -c:v libx264 -pix_fmt yuv420p prova.mp4`.
4. O mesmo desenho vale como cena de HyperFrames (Device Frame Stage, variáveis `device` phone|tablet, `cutout` none|island|notch) quando a base de criativos estiver usando HyperFrames.

## Insumos necessários
- A capa ou as amostras reais do Rafael. Sem elas, só a prova com material fictício.
- Chromium, Playwright e ffmpeg (já existem na máquina da agência).
- Nada pago.

## Grau de verificação
Técnica reproduzida pela agência, em 03/12/2026, com material fictício (marcado "MATERIAL FICTÍCIO DE TESTE"). O Device Frame Stage do HyperFrames foi lido na documentação, mas não foi renderizado.

## Aplicação na agência
- Criativos: a cena "olha por dentro" depois do gancho, ou o bloco de prova do método Bia Feldman.
- Página de vendas: o vídeo curto da galeria.
- X1: a prévia enviada no WhatsApp.

Sempre com a amostra real do Rafael (regra 12: nunca uma página inventada como amostra).

## Limitações
- Texto do corpo abaixo de uns 38 px (num quadro de 1080 de largura) deixa de ser legível em 360 px. Ficha densa pede zoom num trecho, não a página inteira.
- A ilha ou o notch cobre a primeira linha quando a tela rola. É preciso uma faixa de proteção no topo da tela, que foi corrigida na prova (`#tela::before`).
- Zoom forte tira a moldura do quadro e perde a leitura de "isso é um celular". Na prova, a escala foi limitada a +0,32.
- Fonte com serifa no título ficou boa; no corpo, sem serifa lê melhor pequeno.

## Fonte
- Prova da agência: `conhecimento/provas/ficha-no-celular/` (`cena.html`, `render.js`, `prova.mp4`, `quadros-360.png`)
- HyperFrames, Device Frame Stage: https://hyperframes.heygen.com/catalog/components/device-frame-stage
- HyperFrames, catálogo "Scenes & demos": https://hyperframes.heygen.com/_llms/catalog/catalog/scenes-and-demos.txt
