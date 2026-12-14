---
name: gps-da-oferta
description: Monta o GPS do público de uma oferta, app ou infoproduto com dados reais (YouTube, Biblioteca de Anúncios da Meta, TikTok, Play Store e App Store) - dores contadas, palavras exatas, inimigo, desejo e one belief. Use para "monta o GPS dessa oferta", "acha as dores desse nicho", "define o one belief", dentro ou fora da agência.
---

Consulte `referencias/cinco-classicos.md` nas seções A e B. Reuse os sinais de público e mercado. Registre consciência e sofisticação separadamente e associe cada benefício à prova no produto.

Use `referencias/copy.md` §2 para passar ao `diretor-de-copy` o contexto da tentativa anterior, a objeção e o estágio provável de consciência com fonte. Reaproveite a pesquisa local.

# GPS da oferta

Siga o agente `gps-da-oferta` (`.claude/agents/16-gps-da-oferta.md`).

- **Dentro da agência:** ache a oferta (`python ferramentas/oferta.py encontrar "<termo>"`), leia `03-modelagens/escolhida.md` e grave tudo em `ofertas/<id>/04-gps/`. Se já existe GPS pro mesmo país e idioma, abra uma versão nova (`python ferramentas/oferta.py versao <id> gps --motivo "..."`) em vez de outra pesquisa.
- **Fora da agência** (só um nicho ou produto): pergunte numa mensagem só o que faltar entre nicho e produto, país e idioma, concorrentes ou apps conhecidos e dor já usada nos anúncios; grave em `gps/<slug>/` no diretório de trabalho e envie os arquivos.
- Conteúdo (quiz, anúncio, VSL) só se ele pedir, com as regras da etapa 5 do agente.
- Linguagem do público (antes e depois da compra) na mesma coleta: `referencias/linguagem-do-publico.md`; relatório com `python ferramentas/gps_contagem.py --linguagem <linguagem.jsonl>`. Reaproveite a pesquisa salva quando ela atender.
- Contagem das dores sempre com `python ferramentas/gps_contagem.py <coleta.jsonl>`.
