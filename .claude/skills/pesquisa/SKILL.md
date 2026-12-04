---
name: pesquisa
description: Chama o pesquisador de mercado - responde o que ele aprendeu, quanto da VTurb já foi estudado, quem ele descobriu, o que apareceu sobre vídeos editados com Claude e qual técnica de edição serve pra um criativo; roda uma rotina ("/pesquisa rotina vturb|novidades|edicao|descoberta") e agenda as quatro rotinas no Claude Desktop ("/pesquisa agendar"). Use para "o que você aprendeu de novo?", "quanto da VTurb já foi estudado?", "quem você descobriu esta semana?", "o que apareceu de bom sobre vídeos editados com Claude?", "que técnica de edição já estudamos que serviria para este criativo?", "pesquisa agora", "agenda as pesquisas".
---
# Pesquisa de mercado

Tudo só com conteúdo publicado nos últimos 6 meses (`janela_meses` em `conhecimento/rotinas.json`); o mais antigo está desatualizado. Siga o agente `pesquisador-de-mercado` (`.claude/agents/18-pesquisador-de-mercado.md`), inclusive a regra do navegador: navegador integrado do Claude Desktop primeiro; o pessoal só na etapa que comprovadamente não abre nele, e nunca guardar dado de sessão.

## Perguntas do Rafael → o que fazer
| Ele pergunta | Você roda | E responde |
|---|---|---|
| "O que você aprendeu de novo?" | `python ferramentas/pesquisa.py novidades --desde 7` (ou o período que ele disser) | 3 a 6 aprendizados: o que é, quem mostrou, tipo de evidência, link e minuto, onde está a nota |
| "Quanto da VTurb já foi estudado?" | `python ferramentas/pesquisa.py vturb-cobertura` | só episódios dos últimos 6 meses: horas estudadas ÷ total da janela, qualidade do texto, lacunas, quantos estão desatualizados ou sem data e o próximo episódio, separados |
| "Quem você descobriu esta semana?" | `python ferramentas/pesquisa.py fontes --desde 7` | quem é, especialidade, como achou e o conteúdo que justificou |
| "O que apareceu de bom sobre vídeos editados com Claude?" | `python ferramentas/pesquisa.py novidades --desde 14` + `referencias --desde 14` | o que foi examinado (efeito, segundo, como foi feito, grau de verificação) e quantas referências novas, de quem (inclusive perfis pequenos) e quais termos renderam mais |
| "Quanto da VTurb já foi estudado?" (episódio) | `python ferramentas/pesquisa.py vturb-cobertura --episodio <id>` | o que foi visto, o que está inacessível e o que falta, por minuto |
| "Que técnica de edição já estudamos que serviria para este criativo?" | leia o roteiro/cenas do criativo e rode `buscar "<problema de cada cena>" --area edicao` | por cena: a nota, o que já foi reproduzido pela agência e o que ainda é só referência |
| "Como tá a pesquisa?" | `python ferramentas/pesquisa.py painel` e `rotinas` | rotinas ativas, última e próxima execução, pendências |

## `/pesquisa rotina <vturb|novidades|edicao|descoberta>`
É o que cada tarefa agendada chama. Rode só aquela rotina, do jeito descrito no agente, começando por `git pull` na pasta do repositório e terminando com commit e push de `conhecimento/` e `escritorio/eventos.jsonl`.
- Disparada pelo agendador: `--origem agendador` em `pesquisa.py execucao`. Pedida na conversa: `--origem manual`.
- **Som sempre desligado:** todo vídeo aberto na pesquisa é silenciado e pausado na hora (agente, seção Navegador).
- Uma rotina não espera a outra. Se faltar o navegador, registre a pendência, processe o que já está no repositório e termine.

## `/pesquisa agendar` (no Claude Desktop, com a pasta do repositório aberta)
1. Leia `conhecimento/rotinas.json`. São quatro rotinas, com `cron`, `frequencia_texto` e `prompt`, no fuso America/Sao_Paulo.
2. Crie (ou atualize, se já existir com o mesmo nome) uma **tarefa agendada do Claude Desktop** por rotina:
   - nome "Pesquisa: <nome da rotina>";
   - frequência igual ao `cron`;
   - pasta de trabalho = este repositório;
   - prompt = o `prompt` da rotina (`/pesquisa rotina vturb` etc.).
   Use a ferramenta de tarefas agendadas do próprio Claude Desktop. Se ela não estiver disponível na sessão, mostre ao Rafael a tabela pronta (nome, frequência, prompt, pasta) pra ele criar em Tarefas agendadas e pare aí.
3. Registre cada uma: `python ferramentas/pesquisa.py agendada <rotina> --tarefa "<id ou nome da tarefa>" --cron "<cron>"`.
4. Dispare a primeira execução de cada tarefa **pelo próprio agendador** (botão "executar agora" da tarefa ou espere o horário). Confira com `python ferramentas/pesquisa.py rotinas`: só a rotina com execução `fim` de origem `agendador` aparece como **operacional**. Diga ao Rafael quais já estão operacionais e quais estão esperando a primeira execução.
5. Lembre o Rafael: as tarefas do Claude Desktop rodam com o computador ligado e o app aberto; execução perdida roda quando o app abre de novo.

Mudou a frequência? Edite `conhecimento/rotinas.json` e rode `/pesquisa agendar` de novo.
