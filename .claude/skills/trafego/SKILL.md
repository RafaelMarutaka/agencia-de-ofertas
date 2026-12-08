---
name: trafego
description: Chama o gestor de tráfego pra uma oferta - plano de mídia e pacote de montagem manual antes do lançamento (o operador cria a campanha no Gerenciador), ou leitura de desempenho depois (Meta Ads, Utmify, checkout no mesmo período, moeda e fuso), com o que manter, pausar, retestar ou escalar. Use para "monta o plano de mídia", "me mostra tudo que preciso pra subir na Meta", "já subi a campanha, esse é o ID", "como tá a campanha", "analisa os últimos 3 dias", "o que eu pauso", "quanto gastei e quanto entrou", e métricas diárias por anúncio e por peça: "em qual conta rodei a oferta X e quais os 4 melhores criativos por CPA", "compara esses quatro", "qual teve o melhor gancho e qual trouxe mais compradores", "esse criativo sempre foi caro ou piorou? dia a dia", "o problema foi no anúncio, na página, na VSL ou no checkout?", "já usamos esse vídeo em outra oferta?", "por que abandonamos esse anúncio?", "os dados estão em dia?".
---
# Tráfego

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 4 (Gestão de campanha) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

1. Ache a oferta: `python ferramentas/oferta.py encontrar "<termo>"` (ou o id que ele passou) e leia `OFERTA.md`.
2. Siga o agente `gestor-de-trafego` (`.claude/agents/17-gestor-de-trafego.md`):
   - sem plano ainda → plano de mídia (`11-campanha/plano-de-midia.md`);
   - "me mostra tudo pra subir" ou revisão concluída → pacote de montagem manual (`11-campanha/anuncios.json` + `python ferramentas/montagem.py <id> --registrar` → `11-campanha/montagem-manual.md`) e mostre onde está;
   - **"já subi a campanha, esse é o ID"** → `python ferramentas/oferta.py campanha <id> --id <ID>` e já começa pela leitura;
   - com campanha vinculada → leitura do período pedido (padrão: últimos 3 dias completos, fuso da conta), JSON em `13-resultados/<inicio>_<fim>.json` com unidade de entrada, compradores únicos, financeiro e o percurso da página (`referencias/aprendizado.md`), relatório e registro no histórico com `python ferramentas/trafego.py <json> --salvar --registrar`, e a decisão com `python ferramentas/aprendizado.py decidir <id> <A-leitura> --decisao "..." --motivo "..."`;
   - antes de recomendar uma rodada nova → `python ferramentas/aprendizado.py checar <id> "<o que vai mudar>"`; mudança ou erro contado pelo operador → skill `/aprendizado`.
   - **métricas diárias** (`referencias/metricas.md`, dados num repositório privado do operador):
     - campanha nova → `python ferramentas/metricas.py acompanhar <id> ...`;
     - todo dia → `metricas.py sincronizar`, `metricas.py status` e `python ferramentas/dados.py salvar`;
     - perguntas → `contas`, `ranking` (critério, período, gasto, volume, evidência), `comparar`, `gancho`, `diario`, `historia`, `funil`, `reuso`, `abandono`;
     - leitura da semana → `metricas.py para-leitura` e depois `trafego.py --registrar`.
3. Resposta ao operador: até 10 linhas, com o que teve venda e a que custo, onde perde, o que é inconclusivo, gasto x entrada x margem calculável e a recomendação (manter / pausar / retestar / escalar) com o porquê. Divergência entre plataformas e dado ausente ditos com todas as letras.
4. A agência só lê a Meta, fora a `/subir-campanha` (rascunho; ativa só a pedido) ("sobe pra mim" → chame essa skill). Publicar, pausar ou mudar orçamento é com o operador, no Gerenciador.
