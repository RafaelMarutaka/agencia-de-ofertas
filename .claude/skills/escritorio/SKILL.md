---
name: escritorio
description: Abre o escritório 3D da agência no navegador, com os 16 agentes trabalhando ao vivo. Use para "abre o escritório", "quero ver os agentes", "escritório virtual".
---
# Escritório

1. Na raiz do repositório, rode em segundo plano:
   - Agentes rodando nesta máquina (Claude Code local): `python escritorio/servidor.py`
   - Agentes rodando no Projeto (nuvem): `python escritorio/servidor.py --github` (lê os eventos da branch main do GitHub; passe o nome da branch se for outra)
2. Abra `http://127.0.0.1:8765` no navegador (Brave).
3. Pra ver só a demonstração: `http://127.0.0.1:8765/?demo`
4. Avise que o terminal precisa ficar aberto enquanto ele quiser ver o escritório.
