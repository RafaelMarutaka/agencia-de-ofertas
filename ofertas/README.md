# ofertas/

Cada oferta real fica em `ofertas/<id>/` e **não vai pro repositório público** (o `.gitignore` ignora tudo aqui, menos `_modelo/`, `_mineracao/`, `_exemplo-*/` e este arquivo).
Pra levar uma oferta pra outra conta: `python ferramentas/oferta.py exportar <id>` e, do outro lado, `importar <zip>`. Pra versionar sempre: um repositório git privado clonado nesta pasta. Ver `referencias/portabilidade.md`.
