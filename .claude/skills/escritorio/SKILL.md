---
name: escritorio
description: Abre o escritório 3D da agência no navegador (localhost), reaproveitando o servidor se já estiver de pé, com os agentes ao vivo, a oferta atual, a fase, quem está com a bola, bloqueios e última atualização. Use para "abre o escritório", "quero ver os agentes", "escritório virtual".
---
# Escritório

1. Na raiz do repositório:
   - agentes rodando neste PC: `python escritorio/abrir.py`
   - agentes rodando na nuvem (Projeto): `python escritorio/abrir.py --github` (branch `main`; passe outra se for o caso). Nesse modo eventos E ofertas vêm do GitHub, nunca misturados com o disco local.
   - pra marcar a oferta atual junto: `--oferta <id>`
2. O script confere se o escritório já responde (`/saude`), sobe o servidor se precisar, espera ficar pronto e abre o navegador. Se outro programa estiver na porta 8765, ele não mexe e usa a próxima: diga ao Rafael a porta que saiu na linha `ESCRITORIO <url> ...`.
3. Sessão na nuvem (linha `ESCRITORIO remoto`): repasse as instruções impressas pra ele abrir o escritório no PC com `--github`, e lembre que os agentes daqui dão push de `escritorio/eventos.jsonl` e `ofertas/` ao fim de cada fase.
4. O selo do topo diz de onde vêm os dados: **ao vivo · local**, **ao vivo · github:main**, **desatualizado (N min)** quando há agente "trabalhando" sem novidade há mais de 20 min, **sem conexão** quando o GitHub não respondeu, e **demonstração** só em `http://127.0.0.1:<porta>/?demo`.
