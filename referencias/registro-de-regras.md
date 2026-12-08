# Registro de mudanças de regra

Toda regra geral ou preferência padrão que o operador mudar ("a partir de agora...") é editada na fonte única dela e anotada aqui, a mais nova em cima. Decisões de uma oferta só não entram aqui (ficam em `ofertas/<id>/oferta.json` via `oferta.py decisao`).

| Data | Regra | Antes | Agora | Arquivo editado | Pedido |
|---|---|---|---|---|---|
| 2026-12-08 | Algoritmo da Meta 2026 como método geral | Sem referência própria | `referencias/meta-ads-2026.md`, lido por seção pelas skills de criativo, copy, VSL, minerador, página, tráfego e subir-campanha; `trafego.md` vence em conflito | referencias/meta-ads-2026.md, 11 SKILL.md, CLAUDE.md | "atualiza todos" (posts Lona e Bodnar) |
| 2026-12-08 | Skill atualizada fora do repo | Sem regra | Toda skill com cópia no repo é atualizada lá também, com commit e push | CLAUDE.md | "toda vez q atualizar alguma skill q usa no repo atualiza la tambem" |
| 2026-12-08 | Campanha na Meta pela agência | Nada criado na Meta; operador monta tudo à mão | `/subir-campanha` (gestor-de-trafego) monta em rascunho com formulário a cada campanha; copia config só do mesmo chat ou da mesma oferta, ajustando a estrutura ao nº de ads; nome `[CA1] - [AD TESTE] - [ad01] - [CBO 1-1-1] - [06/12]`; ativa só a pedido explícito do operador | .claude/skills/subir-campanha/SKILL.md, CLAUDE.md, 17-gestor-de-trafego.md, referencias/trafego.md | "sobe as campanhas pra você... deixa como rascunho... caso o usuário queira pode deixar ela ativar" |
| 2026-12-08 | Formulário de criativos obrigatório | Formulário só abria com a skill chamada sem texto; chamada pelo `/nova-oferta` pulava | Parada obrigatória sempre, antes de qualquer copy/roteiro (Parada 4.5 no `/nova-oferta`, regra 14) | criativos-white, criativos-black, nova-oferta, CLAUDE.md | "ele pulou a parte de escolher o formulário dos criativos" |
| 2026-12-08 | Entregável via Codex | Operador produzia o entregável à mão | Agência escreve `06-produto/prompt-codex.md` pro Codex gerar o webapp, o mais foda possível | referencias/entregavel-codex.md, nova-oferta, CLAUDE.md | "na hora do entregável, vamos de prompt para gerar um webapp com o codex" |
