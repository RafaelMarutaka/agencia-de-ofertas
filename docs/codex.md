# Usar a Agência no Codex e no ChatGPT

Abra a pasta da agência em uma sessão com acesso local a arquivos e terminal. No ChatGPT, use o Codex com acesso a essa pasta. Um chat que só recebe um link ou um ZIP consegue consultar o material enviado, mas precisa de acesso à pasta para instalar a agência e retomar as ofertas do computador.

## Instalação por mensagem

Selecione uma pasta vazia e cole o pedido abaixo. Se a agência já estiver instalada, abra a pasta existente e confira se a versão inclui `AGENTS.md` e `ferramentas/codex_agencia.py`. Não clone por cima de uma instalação existente.

```text
Instale a Agência de Ofertas nesta pasta vazia.
Use https://github.com/RafaelMarutaka/agencia-de-ofertas.git na branch main.
Confira Git e Python 3.12 ou superior. Leia AGENTS.md e docs/codex.md.
Rode python ferramentas/codex_agencia.py instalar --iniciar-dados --dependencias
e depois python ferramentas/codex_agencia.py verificar.
Preserve os dados do Claude. Mostre o que ficou disponível e o que falta.
```

Abra uma nova conversa na raiz, onde fica `AGENTS.md`. Experimente pedir “Quero pesquisar moldes para pets na Argentina, em espanhol, comparando página e WhatsApp. Primeiro me mostre os filtros”. O chat faz o papel de chat principal. Você escolhe as referências, a modelagem e a ficha.

## O que a instalação faz

- `instalar` transforma as definições do projeto em agentes de `.codex/agents/`, habilidades de `.agents/skills/` e guias de `.agents/agencia/`. A conversão funciona sem internet. Os arquivos gerados ficam só na pasta local.
- `--iniciar-dados` pede ao configurador da agência que crie o modelo privado se estiver ausente. Confira o local com `python ferramentas/dados.py pasta`. O padrão é a subpasta `ofertas` de `Agencia de Ofertas - Dados` na pasta do usuário. Se o Claude já usa `AGENCIA_DADOS`, use o mesmo caminho absoluto para a raiz de dados. Se a sessão precisar de permissão, libere apenas a pasta necessária. Evite editar a mesma oferta nos dois chats ao mesmo tempo.
- `--dependencias` instala os pacotes de `ferramentas/requirements.txt` em `.venv` e o Chromium do Playwright no cache local. Essa opção requer rede. No Windows, use `.venv\Scripts\python.exe` nos próximos comandos. No macOS ou Linux, use `.venv/bin/python`. Se o comando no computador for `py -3.12` ou `python3`, use esse nome no lugar de `python`.
- `verificar` compara os arquivos com as fontes e aponta dependências ausentes. A contagem mostra arquivos válidos no disco. Confirme o catálogo na nova sessão. A instalação não configura contas, conectores, logins, confiança, permissões, modelos ou cobrança.

## Mesmo fluxo em duas ferramentas

| Recurso | Claude Code | Codex com a pasta aberta |
|---|---|---|
| Instruções | `CLAUDE.md` | `AGENTS.md` |
| chat principal | `claude --agent ceo` | Chat principal, coordenado por `AGENTS.md` |
| Nova oferta | `/nova-oferta` | “Quero uma nova oferta” ou `$nova-oferta` |
| Retomada | `/oferta` | “Continue a oferta…” ou `$oferta` |
| Especialista | `.claude/agents/` | Delegação autorizada ou leitura do TOML pelo chat principal |
| Método | `.claude/skills/` | Guia equivalente em `.agents/skills/` |
| Escolha | Formulário do Claude | Controles disponíveis ou opções numeradas no chat |

Para referências compartilhadas, leia os comandos com barra como pedidos à habilidade do mesmo nome. Troque caminhos de skills do Claude pelos equivalentes locais. Para o fluxo de coordenação, formulários e imagens use os guias gerados em `.agents/agencia/`. Em vez de comandos exclusivos do Claude para anexos, entregue o arquivo local verificado. O original continua disponível para o Claude.

Se o cliente não carregar as instruções automaticamente, peça “Leia o AGENTS.md da raiz e atue como chat principal desta agência”. Se a delegação estiver indisponível, o chat principal deve consultar as definições e informar quais etapas executou diretamente. Não há garantia de botões ou subagentes em todos os clientes.

## Antes de operar

1. Peça “Confira a instalação e liste os agentes, as habilidades e as conexões disponíveis, sem acessar contas”. Verifique se `$nova-oferta` aparece no catálogo. Esta versão tem 22 agentes e 17 habilidades.
2. Peça “Simule um briefing para WhatsApp na Argentina, em ARS. Mostre as opções de criativo e pare antes da produção”. Confira idioma, canal, opções White e Black, sem refazer perguntas respondidas.
3. Abra outra conversa e peça para retomar uma oferta já salva. Confira o ID e a última decisão antes de gravar.
4. Conecte só os serviços necessários. Para métricas, priorize o MCP da Meta e concilie as demais fontes disponíveis. Para voz, use ElevenCreative MCP. Use navegador integrado, perfil pessoal apenas para login ou bloqueio autorizado. Sem acesso, relate a lacuna. Os conectores do Claude precisam estar disponíveis também na sessão do Codex.

Mídia paga exige estimativa e aprovação prévia. Campanha fica em rascunho. Se o conector não garantir rascunho, entregue o pacote local. Cadastro, checkout, cobrança, exclusão, mensagem e publicação exigem autorização específica.

## Criativos

O pesquisador identifica padrões nos primeiros três segundos dos vídeos. O diretor de B-rolls cuida das cenas de apoio. Veja [pesquisa, licenças e conferência](../referencias/ganchos-e-broll.md). Para testar sem contas, rode `python ferramentas/criativos.py buscar "sewing machine"`. O comando monta links. A sessão usa o navegador para examinar os resultados. A conferência de arquivos locais usa `ffprobe` do FFmpeg.

## Como atualizar

Para atualizar o clone e sincronizar, siga [Atualizar a Agência](atualizacao.md). Para sincronizar apenas o código local já revisado, use estes comandos na raiz.

```sh
python ferramentas/codex_agencia.py sincronizar
python ferramentas/codex_agencia.py verificar
```

A sincronização usa `.agents/agencia/manifesto.json` para reconhecer os arquivos que gerou. Antes de substituir versões gerenciadas, guarda as anteriores em `_backup/codex-…/`. Alterações manuais divergentes e cópias de fontes removidas interrompem a operação. Compare e arquive essas cópias fora das pastas geradas antes de repetir. Reinicie a conversa depois de sincronizar.

Para manter a agência, edite a fonte compartilhada na árvore original. Ajustes exclusivos do Codex ficam em `AGENTS.md` ou no conversor. Revise o conversor quando mudar a estrutura dos cabeçalhos, formulários ou seções adaptadas. Os arquivos gerados não entram no Git.
