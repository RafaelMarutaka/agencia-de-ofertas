---
name: minerar
description: Roda só a mineração (e opcionalmente o raio-x e as 10 ideias) sem montar a oferta. Use para "minera", "acha ofertas de <nicho>", "o que tá rodando", "me dá ideias de produto a partir desse link".
---
# Minerar

1. Chame o agente **minerador** com o nicho e mercado informados (ou combinações da lista, se não vier nicho). Pode rodar várias buscas em paralelo, uma thread por nicho.
2. Mostre ao Rafael o top 5 geral: anunciante, produto, canal, preço, sinal (anúncios ativos e dias no ar), link.
3. Se ele pedir "analisa" ou "gera ideias" de algum: rode **analista-de-oferta** e depois **gerador-de-ideias** pra aquele achado.
4. Se ele disser "monta", passe pra skill `nova-oferta` a partir da Parada 1.
