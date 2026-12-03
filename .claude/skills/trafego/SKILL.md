---
name: trafego
description: Chama o gestor de tráfego pra uma oferta - plano de mídia antes do lançamento ou leitura de desempenho depois (Meta Ads, Utmify, Leona, checkout no mesmo período, moeda e fuso), com o que manter, pausar, retestar ou escalar. Use para "como tá a campanha", "analisa os últimos 3 dias", "o que eu pauso", "quanto gastei e quanto entrou", "monta o plano de mídia".
---
# Tráfego

1. Ache a oferta: `python ferramentas/oferta.py encontrar "<termo>"` (ou o id que ele passou) e leia `OFERTA.md`.
2. Siga o agente `gestor-de-trafego` (`.claude/agents/17-gestor-de-trafego.md`):
   - sem campanha ainda → plano de mídia (`11-campanha/plano-de-midia.md`), depois passa pro `gestor-de-campanha` montar pausado;
   - com campanha → leitura do período pedido (padrão: últimos 3 dias completos, fuso da conta), JSON em `13-resultados/<inicio>_<fim>.json`, relatório com `python ferramentas/trafego.py <json> --salvar`.
3. Resposta ao Rafael: até 10 linhas, com o que teve venda e a que custo, onde perde, o que é inconclusivo, gasto x entrada x margem calculável e a recomendação (manter / pausar / retestar / escalar) com o porquê. Divergência entre plataformas e dado ausente ditos com todas as letras.
4. Nada é publicado, pausado, ou tem orçamento mudado sem o Rafael escrever que pode.
