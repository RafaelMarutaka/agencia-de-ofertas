---
name: trafego
description: "Planeja mídia e lê tráfego, Meta Ads, WhatsApp, UTMify, funil, margem e desempenho por criativo quando pedirem CPA, ROAS, comparação, diagnóstico ou próximos testes."
---

Em perdas de X1, aplique o Laboratório de `referencias/laboratorio-x1.md` aos dados autorizados e reconciliados. Não duplique a coleta.


Em análise de copy, o gestor entrega uma única coleta ao `analista-de-copy-vencedora`. Compare controle e mudança por versão até o pagamento segundo `referencias/copy.md` §7. Se a ligação com o anúncio for incerta, preserve a incerteza.

# Tráfego

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 4 (Gestão de campanha) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

1. Ache a oferta: `python ferramentas/oferta.py encontrar "<termo>"` (ou o id que ele passou) e leia `OFERTA.md`.
2. Siga o agente `gestor-de-trafego` (`.claude/agents/17-gestor-de-trafego.md`):
   - sem plano ainda → plano de mídia (`11-campanha/plano-de-midia.md`);
   - "me mostra tudo pra subir" ou revisão concluída → pacote de montagem manual (`11-campanha/anuncios.json` + `python ferramentas/montagem.py <id> --registrar` → `11-campanha/montagem-manual.md`) e mostre onde está;
   - **"já subi a campanha, esse é o ID"** → `python ferramentas/oferta.py campanha <id> --id <ID>` e já começa pela leitura;
   - com campanha vinculada → leitura do período pedido (padrão: últimos 3 dias completos, fuso da conta), JSON em `13-resultados/<inicio>_<fim>.json` com unidade de entrada, compradores únicos, financeiro e o percurso da página (`referencias/aprendizado.md`), relatório e registro no histórico com `python ferramentas/trafego.py <json> --salvar --registrar`, e a decisão com `python ferramentas/aprendizado.py decidir <id> <A-leitura> --decisao "..." --motivo "..."`;
   - antes de recomendar uma rodada nova → `python ferramentas/aprendizado.py checar <id> "<o que vai mudar>"`; mudança ou erro contado pelo operador → skill `/aprendizado`.
   - Para qualquer análise, conferir todas as fontes e cortes autorizados de referencias/analise-integral.md. Priorize o MCP da Meta e use registros financeiros para confirmar pagamentos.
     - campanha nova → `python ferramentas/metricas.py acompanhar <id> ...`;
     - Atualizar pelo MCP da Meta, importar relatórios e conferir lacunas locais.
     - perguntas → `contas`, `ranking` (critério, período, gasto, volume, evidência), `comparar`, `gancho`, `diario`, `historia`, `funil`, `reuso`, `abandono`;
     - leitura da semana → `metricas.py para-leitura` e depois `trafego.py --registrar`.
   - Após conciliação, use os especialistas por decisão de `referencias/coordenacao.md` conforme o gargalo. Preserve denominadores, custos e lacunas. Não atribua uma venda à recuperação só porque ocorreu depois do contato.
3. Resposta ao operador: até 10 linhas, com o que teve venda e a que custo, onde perde, o que é inconclusivo, gasto x entrada x margem calculável e a recomendação (manter / pausar / retestar / escalar) com o porquê. Divergência entre plataformas e dado ausente ditos com todas as letras.
4. A agência só lê a Meta, fora a `/subir-campanha` (rascunho; ativa só a pedido) ("sobe pra mim" → chame essa skill). Publicar, pausar ou mudar orçamento é com o operador, no Gerenciador.
