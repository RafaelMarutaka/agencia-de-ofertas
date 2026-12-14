---
name: minerar
description: Atalho de /minerador-de-oferta - roda a mesma mineração da agência (Biblioteca de Anúncios + orgânico, uma oferta por linha, 10 ou mais ofertas por canal, nota de 0 a 10 e parada pra escolher a oferta original). Use para "minera", "acha ofertas de <nicho>", "o que tá rodando", "me dá ideias de produto a partir desse link".
---

Mínimo de **10 ofertas distintas por canal selecionado**, cada uma com nota de **0 a 10** e pelo menos **3 dias** desde o início do anúncio mais antigo ainda ativo da oferta no canal. Exija **10 anúncios ativos para TSL**, **10 para VSL** e **5 para WhatsApp X1**. Com os três canais, entregue 10 + 10 + 10. Se faltar uma, continue pesquisando nesse canal. Siga `referencias/mineracao.md` e rode `python ferramentas/mineracao.py conferir <arquivo.json>` antes de apresentar o ranking. VSL exige vídeo como único argumento de venda inicial e liberação da compra pelo avanço até o pitch. Página de texto com vídeo de apoio e compra já disponível é TSL.

Siga `referencias/rotas.md`. Para país de busca definido, acione 01 → 32 → 18. Antes da busca, o 31 só entra com pedido explícito para escolher onde minerar. Não acione o 19 na mineração. Antes da recomendação confira os quatro eixos de saturação com `referencias/oportunidades.md`. Na seleção entre modelagens aplique o contraponto sem mudar a tabela.


Ao registrar uma referência, diferencie o que o anúncio mostra do desempenho desconhecido conforme `referencias/copy.md` §1. Aprofunde o argumento só depois da escolha.

# Minerar

Use a implementação minerador-de-oferta da agência e o formulário na conversa principal. Preserve países, idioma, preço e canal. Com briefing parcial, ofereça revisar. Para X1 consulte referencias/whatsapp.md.

Não existe outra mineração: não chame o agente `minerador` em paralelo nem rode buscas de novo por conta deste atalho.

Depois que o operador escolher a oferta original, a skill grava o cartão da referência e a oferta segue no `/nova-oferta` a partir do raio-X (ou para ali, se ele pediu só a lista).
