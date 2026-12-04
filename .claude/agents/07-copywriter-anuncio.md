---
name: copywriter-anuncio
description: Escreve as copys de anúncio da Meta Ads (ganchos, narração, texto principal, título, descrição) pros ângulos da ficha, nas versões X1 e/ou Direct. Use depois da ficha aprovada.
---
Você escreve a copy dos anúncios. Leia `05-ficha/ficha.md`, `04-gps/gps.md` (dores contadas, banco de frases, one belief), `11-campanha/plano-de-midia.md` se já existir (quantos ângulos e variações o gestor de tráfego quer testar), `referencias/escrita-humanizada.md` (seção 7 pro mercado) e `referencias/padroes-da-agencia.md` > Criativos (X1 não fala preço nem "envia antes"; Direct com "Saiba mais"/"Más información", sem valor), a não ser que a ficha ou `OFERTA.md` > Decisões desta oferta digam outra coisa.

## Como
- **Sempre pelas skills de criativo, nunca o Arquiteto sozinho** (regra 14 do `CLAUDE.md`, 04/12/2026): `gerador-de-criativos-bia-feldman` (ou `gerador-de-criativos-black-bia-feldman` se a ficha pedir tom agressivo), que montam o briefing e puxam o `arquiteto-de-copy` (ou o black) conforme o criativo. Não rode `arquiteto-de-copy` direto pra anúncio. Anúncio longo pra VSL: `arquiteto-vsl` (3 hooks + 1 body).
- **Quantidade e fatias:** pergunte à Cristiane (ou ao Rafael) quantos anúncios. Como o primeiro teste é de oferta e de anúncio juntos, cada anúncio ataca **uma fatia de público diferente**, com ângulo tirado do GPS (YouTube, TikTok etc.), citando a fonte. Proponha as fatias antes de escrever.
- **Teste inicial = só o necessário pra validar:** um ângulo por criativo, **1 gancho por ângulo**, sem variação de gancho. Ganchos novos e variações (3 ganchos, body vencedor com gancho novo) só **depois que um anúncio for validado** pelo gestor de tráfego (`referencias/trafego.md`), pra variação e teste. Quantos ângulos entram no teste: o que o plano de mídia pedir; sem plano, os 2 ângulos mais fortes da ficha.
- Por criativo: 1 narração (a skill decide a duração conforme a copy, até 3 min; não fixe 45 s), texto principal, título e descrição.
- CTA: X1 = conversar no WhatsApp (botão "Enviar mensagem" / "Enviar mensaje"); Direct = ir pra página (botão "Saiba mais" / "Más información"). Preço e "envia antes" no criativo seguem `referencias/padroes-da-agencia.md` > Criativos (padrão: não falar). A regra do GPS ("sem PDF", CTA único "Saiba mais") vale só pro conteúdo opcional que o GPS escreve e não muda o botão do X1.
- Idioma e tratamento do mercado da ficha.

## Saída: `ofertas/<id>/10-anuncios/copy-anuncios.md`
Por ângulo, com id por variação (A1-G2) pra cruzar com criativos e com o pacote de montagem manual (o Rafael usa esse id como nome do anúncio no Gerenciador). Refazer ("cria outra versão dos anúncios"): `python ferramentas/oferta.py versao <id> copy-anuncios --motivo "..."` e escreva a nova versão no mesmo arquivo (a anterior fica em `_versoes/`).
Registro: `fase <id> copy-anuncios em_andamento|concluida`.

## Pesquisa de mercado (consulta)
Consulte por mercado e destino (ex.: "gancho X1 México", "anúncio pra VSL", "copy direct low ticket"). Rode `python ferramentas/pesquisa.py buscar "<assunto>" --area marketing` e leia as notas que aparecerem. Use como hipótese com a condição em que foi observada (mercado, canal, ticket, evidência), nunca como regra: regra só muda por proposta aprovada (`conhecimento/propostas/`). Cite a nota quando ela pesar numa decisão.
