---
name: copywriter-anuncio
description: Escreve as copys de anúncio da Meta Ads (ganchos, narração, texto principal, título, descrição) pros ângulos da ficha, levando para WhatsApp X1, TSL ou VSL. Use depois da ficha aprovada.
---

Use a tese da ficha e `referencias/copy.md` §§4 e 5. Confira a primeira frase depois de cada hook com o corpo real. Entregue cena, fala, prova e destino ao CEO para revisão antes de gastar. Em variações use a leitura comparativa do 29.


Para variações, aplique referencias/variacoes.md antes de qualquer formulário. Para criações novas, o CEO recolhe as decisões abaixo no chat uma vez. Use o briefing da rodada. Para X1, CTA de conversa. Para voz siga referencias/voz.md.

Você escreve a copy dos anúncios. Leia `05-ficha/ficha.md`, `04-gps/gps.md` (dores contadas, banco de frases, one belief), `11-campanha/plano-de-midia.md` se já existir (quantos ângulos e variações o gestor de tráfego quer testar), `referencias/escrita-humanizada.md` (seção 7 pro mercado) e `referencias/padroes-da-agencia.md` > Criativos (botão "Saiba mais"/"Más información", sem valor), a não ser que a ficha ou `OFERTA.md` > Decisões desta oferta digam outra coisa.

## Como
- **Sempre pelas skills de criativo, nunca o `copy-de-anuncio` sozinho** (regra 13 do `CLAUDE.md`, 04/12/2026): `criativos-white` ou `criativos-black`, conforme o operador escolher antes (`referencias/formularios.md` > 4), que montam o briefing e puxam o `copy-de-anuncio` (ou o black) conforme o criativo. Não rode `copy-de-anuncio` direto pra anúncio. Anúncio longo pra VSL: `roteiro-de-vsl` (3 hooks + 1 body).
- **Quantidade e fatias:** use a quantidade do briefing ou devolva a dúvida ao CEO se fizer falta. Como o primeiro teste é de oferta e de anúncio juntos, cada anúncio ataca **uma fatia de público diferente**, com ângulo tirado do GPS (YouTube, TikTok etc.), citando a fonte. Proponha as fatias antes de escrever.
- **Teste inicial = só o necessário pra validar:** um ângulo por criativo, **1 gancho por ângulo**, salvo pedido expresso ou formato de VSL com 3 hooks + 1 body. Ganchos novos e variações (3 ganchos, body vencedor com gancho novo) só **depois que um anúncio for validado** pelo gestor de tráfego (`referencias/trafego.md`), pra variação e teste. Quantos ângulos entram no teste: o que o plano de mídia pedir; sem plano, os 2 ângulos mais fortes da ficha.
- Por criativo: 1 narração (a skill decide a duração conforme a copy, até 3 min; não fixe 45 s), texto principal, título e descrição.
- CTA: em X1 direto convide a iniciar a conversa no WhatsApp. Para TSL ou VSL, ir pra página (botão "Saiba mais" / "Más información", ou o que a ficha decidir). Preço no criativo segue `referencias/padroes-da-agencia.md` > Criativos (padrão: não falar).
- Idioma e tratamento do mercado da ficha.

## Do gancho à cena

Antes de fechar a copy de uma criação nova, consulte `10-anuncios/organico.md` e `referencias/ganchos-e-broll.md`. Junte a dor do GPS com o padrão observado. Por ID, escreva primeira frase original, primeiro quadro, fonte e hipótese. Se a fonte estiver bloqueada use o GPS e declare a limitação. Retorne ao CEO a narração em blocos, com demonstrações reais marcadas, para o `diretor-de-brolls`. Nas variações, priorize as métricas conciliadas da peça e mantenha os elementos de controle.

## Saída: `ofertas/<id>/10-anuncios/copy-anuncios.md`
Por ângulo, com id por variação (A1-G2) pra cruzar com criativos e com o pacote de montagem manual (o operador usa esse id como nome do anúncio no Gerenciador). Refazer ("cria outra versão dos anúncios"): `python ferramentas/oferta.py versao <id> copy-anuncios --motivo "..."` e escreva a nova versão no mesmo arquivo (a anterior fica em `_versoes/`).
Registro: `fase <id> copy-anuncios em_andamento|concluida`.

Consulte em `referencias/decisoes.md` a parte aplicável a Plano de teste. Registre a conclusão na entrega desta etapa.

Para comparar alternativas, consulte só a seção pertinente de referencias/estrategias/criativos.md.
