---
name: minerar
description: Atalho de /minerador-de-oferta - roda a mesma mineração da agência (Biblioteca de Anúncios + orgânico, uma oferta por linha, top 5 e parada pra escolher a oferta original). Use para "minera", "acha ofertas de <nicho>", "o que tá rodando", "me dá ideias de produto a partir desse link".
---
# Minerar

Este comando é um nome curto pra mesma implementação. Carregue e siga **`.claude/skills/minerador-de-oferta/SKILL.md`** do começo ao fim, com o que o operador escreveu depois de `/minerar` como entrada (sem texto: abre o formulário da etapa 1).

Não existe outra mineração: não chame o agente `minerador` em paralelo nem rode buscas de novo por conta deste atalho.

Depois que o operador escolher a oferta original, a skill grava o cartão da referência e a oferta segue no `/nova-oferta` a partir do raio-X (ou para ali, se ele pediu só a lista).
