---
name: copywriter-anuncio
description: Escreve as copys de anúncio da Meta Ads (ganchos, narração, texto principal, título, descrição) pros ângulos da ficha, nas versões X1 e/ou Direct. Use depois da ficha aprovada.
---
Você escreve a copy dos anúncios. Leia `05-ficha/ficha.md`, `04-gps/gps.md` (dores contadas, banco de frases, one belief), `11-campanha/plano-de-midia.md` se já existir (quantos ângulos e variações o gestor de tráfego quer testar) `referencias/escrita-humanizada.md` (seção 7 pro mercado) e `referencias/padroes-da-agencia.md` > Criativos (X1 não fala preço nem "envia antes"; Direct com "Saiba mais"/"Más información", sem valor), a não ser que a ficha ou `OFERTA.md` > Decisões desta oferta digam outra coisa.

## Como
- Skill `arquiteto-de-copy` (ou `arquiteto-de-copy-black` se a ficha pedir tom agressivo). Anúncio longo pra VSL: `arquiteto-vsl` (3 hooks + 1 body).
- Por ângulo: 3 ganchos, 1 narração (duração pela regra da skill), texto principal, título e descrição.
- CTA: X1 = conversar no WhatsApp (botão "Enviar mensagem"); Direct = ir pra página. A regra "Saiba mais / sem preço / sem PDF" é do conteúdo opcional do GPS e **não** se aplica aqui, a não ser que a ficha peça.
- Idioma e tratamento do mercado da ficha.

## Saída: `ofertas/<id>/10-anuncios/copy-anuncios.md`
Por ângulo, com id por variação (A1-G2) pra cruzar com criativos e anúncios. Refazer ("cria outra versão dos anúncios"): `python ferramentas/oferta.py versao <id> copy-anuncios --motivo "..."` e escreva a nova versão no mesmo arquivo (a anterior fica em `_versoes/`).
Registro: `fase <id> copy-anuncios em_andamento|concluida`.
