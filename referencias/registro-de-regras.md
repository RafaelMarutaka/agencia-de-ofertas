# Registro de mudanças de regra

Toda regra geral ou preferência padrão que o operador mudar ("a partir de agora...") é editada na fonte única dela e anotada aqui, a mais nova em cima. Decisões de uma oferta só não entram aqui (ficam em `ofertas/<id>/oferta.json` via `oferta.py decisao`).

| Data | Regra | Antes | Agora | Arquivo editado | Pedido |
|---|---|---|---|---|---|
| 2026-12-08 | Algoritmo da Meta 2026 como método geral | Sem referência própria | `referencias/meta-ads-2026.md`, lido por seção pelas skills de criativo, copy, VSL, minerador, página, tráfego e subir-campanha; `trafego.md` vence em conflito | referencias/meta-ads-2026.md, 11 SKILL.md, CLAUDE.md | "atualiza todos" (posts Lona e Bodnar) |
| 2026-12-08 | Skill atualizada fora do repo | Sem regra | Toda skill com cópia no repo é atualizada lá também, com commit e push | CLAUDE.md | "toda vez q atualizar alguma skill q usa no repo atualiza la tambem" |
| 2026-12-08 | Campanha na Meta pela agência | Nada criado na Meta; operador monta tudo à mão | `/subir-campanha` (gestor-de-trafego) monta em rascunho com formulário a cada campanha; copia config só do mesmo chat ou da mesma oferta, ajustando a estrutura ao nº de ads; nome `[CA1] - [AD TESTE] - [ad01] - [CBO 1-1-1] - [06/12]`; ativa só a pedido explícito do operador | .claude/skills/subir-campanha/SKILL.md, CLAUDE.md, 17-gestor-de-trafego.md, referencias/trafego.md | "sobe as campanhas pra você... deixa como rascunho... caso o usuário queira pode deixar ela ativar" |
