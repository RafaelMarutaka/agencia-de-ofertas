# Ferramentas da agência

Execute os comandos na raiz do projeto, com as [dependências](requirements.txt) instaladas.

| Tarefa | Comando |
| --- | --- |
| Consultar a pasta privada de ofertas | `python ferramentas/dados.py pasta` |
| Verificar a configuração do Codex | `python ferramentas/codex_agencia.py verificar` |
| Consultar o estado de uma oferta | `python ferramentas/oferta.py estado <id>` |
| Conferir os roteiros de anúncios | `python ferramentas/criativos.py copy <id>` |
| Analisar uma etapa do funil | `python ferramentas/diagnostico.py arquivo.json` |
| Rodar os testes locais | `python -m unittest discover -s ferramentas/testes` |

Substitua `<id>` pelo identificador da oferta. O [guia de conversão](../referencias/conversao.md) traz exemplos de entrada para o diagnóstico. Guarde os dados reais na pasta privada, fora do repositório.
