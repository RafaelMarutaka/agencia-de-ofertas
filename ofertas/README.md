# ofertas/

Cada oferta real fica em `ofertas/<id>/` e **não vai pro repositório público** (o `.gitignore` ignora tudo aqui, menos `_modelo/`, `_mineracao/`, `_exemplo-*/` e este arquivo).
Pra levar uma oferta pra outra conta: `python ferramentas/oferta.py exportar <id>` e, do outro lado, `importar <zip>`. Pra versionar sempre: um repositório git privado clonado nesta pasta. Ver `referencias/portabilidade.md`.

`_exemplo-x1-mx/` e `_exemplo-direct-br/` são **ofertas de exemplo, com dados fictícios**. Elas mostram o histórico de aprendizado funcionando (`referencias/aprendizado.md`) e nunca sustentam decisão comercial. As buscas entre ofertas (`aprendizado.py buscar`, `checar`, `proximos`, `transferir`) as deixam de fora, a menos que se peça `--exemplos`.
