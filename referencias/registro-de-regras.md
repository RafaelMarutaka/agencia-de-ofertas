# Registro de mudanças de regra

Toda regra geral ou preferência padrão que o Rafael mudar ("a partir de agora...") é editada na fonte única dela e anotada aqui, a mais nova em cima. Decisões de uma oferta só não entram aqui (ficam em `ofertas/<id>/oferta.json` via `oferta.py decisao`).

| Data | Regra | Antes | Agora | Arquivo editado | Pedido |
|---|---|---|---|---|---|
| 2026-12-03 | Campanha na Meta é criada pelo Rafael | `gestor-de-campanha` montava campanha, conjuntos e anúncios pausados; "publica" liberava | agência entrega `11-campanha/montagem-manual.md` (`ferramentas/montagem.py`); Rafael cria no Gerenciador e manda o ID; `gestor-de-trafego` vincula (`oferta.py campanha`) e analisa; agente `gestor-de-campanha` removido | `CLAUDE.md` regras 2 e 11, `referencias/trafego.md`, agentes, skills, `ferramentas/`, escritório | pedido do Rafael |
| 2026-12-03 | Entregável produzido pelo Rafael | `produtor-do-material` fazia estrutura, amostras, produto final e mockups | ficha especifica o material; Rafael produz e põe em `06-produto/` ou manda link (`oferta.py material`); mockups com página e criativos; agente `produtor-do-material` removido | `CLAUDE.md`, ficha modelo, agentes, skills, `ferramentas/oferta.py`, escritório | pedido do Rafael |
| 2026-12-03 | Conhecimento da agência fora da memória da conta | regras espalhadas na memória pessoal (`/topics`, `/areas`, preferências) | tudo em `CLAUDE.md`, `referencias/`, skills e `privado/` | vários (migração) | tornar o repositório independente da memória |
| 2026-12-01 | Navegador | Brave em tudo | navegador próprio do Claude; navegador logado só pra login | `CLAUDE.md` regra 5 | memória da conta |
| 2026-11-22 | Regras de geração de criativo | regra de 45 s guardada fora da skill | regras de duração/voz/edição só nas skills de produção | `referencias/padroes-da-agencia.md` | memória da conta |
| 2026-11-12 | Duração dos criativos | 45 s fixo | decidida pela skill, até 3 min | `referencias/padroes-da-agencia.md` | memória da conta |
| 2026-10-17 | Modelo de IA nos flows | gpt-5.4-mini | gpt-6-luna (gpt-6.1-sol no validador) | `CLAUDE.md` regra 4, `referencias/leona/padroes.md` | memória da conta |
