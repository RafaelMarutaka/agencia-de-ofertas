# Atualizar a Agência

O pedido “Atualize a agência” autoriza atualizar este clone na main oficial, com backup. Uma pergunta sobre versões autoriza apenas consulta. Não há execução em segundo plano. Não publique nada nem altere contas ou preferências do usuário. Use Python 3.12+ e Git na raiz confiável.

1. Rode `python ferramentas/atualizar.py`. A consulta busca a main pública e mostra revisão local, revisão disponível, últimos commits e resumo dos arquivos, sem trocar a versão de trabalho. Informe ao operador as mudanças relevantes. Se necessário, revise a diferença exata com `git diff HEAD SHA`.
2. Se a atualização já foi pedida, use `python ferramentas/atualizar.py --aplicar --esperado SHA` trocando SHA pela revisão completa da consulta. No Codex acrescente `--codex` para incluir a primeira sincronização. No Claude, se o Codex já tem manifesto, ele também será sincronizado. Aplique somente a revisão consultada. Se mudar, refaça a comparação. Não execute código de origem desconhecida.
3. Informe versão final, backup local, sincronização e avisos. Reabra a conversa na mesma pasta. A instalação de dependências, quando necessária, segue o guia de cada ambiente. Uma sincronização incompleta precisa ser resolvida antes de usar as novas definições.

## Proteções

- Clone Git oficial, branch main, avanço direto sem reescrita de histórico. Alterações locais visíveis, arquivos novos não ignorados, conflitos, desvio de origem ou histórico divergente interrompem o processo. Não tente contornar com reset, limpeza, stash automático ou exclusão.
- O backup é uma branch Git **local** `_backup/atualizacao-...` criada antes do avanço. Ele preserva os arquivos versionados do commit anterior. O sincronizador preserva cópias geradas substituídas em `_backup/` e sinaliza conflitos. Nenhum desses backups inclui as ofertas privadas. Não mova dados para o repositório.
- Para consultar uma versão antiga use `git show NOME_DO_BACKUP` ou abra outra pasta com `git worktree add --detach PASTA_NOVA NOME_DO_BACKUP`. Uma reversão da pasta principal requer decisão própria.
- Se o avanço funcionar mas a sincronização falhar, preserve os dois estados, explique o conflito e repita após resolução. No ZIP sem histórico ou em fork, não aplique sobre a pasta. Oriente usar clone oficial em outra pasta e comparar as personalizações. Para uma versão antiga sem atualizador, siga a primeira atualização manual abaixo.

## Primeira atualização de um clone antigo

Confira a origem oficial, main, ausência de alterações e estado dos arquivos locais. Busque a revisão com `git fetch origin main`, compare com `git diff --stat HEAD FETCH_HEAD` e confira se o histórico permite avanço direto. Crie uma branch local de backup com nome exclusivo apontando para HEAD antes de usar `git merge --ff-only --no-overwrite-ignore FETCH_HEAD`. Se já usa Codex, execute `python ferramentas/codex_agencia.py sincronizar` e depois `python ferramentas/codex_agencia.py verificar`. Nunca substitua arquivos personalizados em caso de conflito.
