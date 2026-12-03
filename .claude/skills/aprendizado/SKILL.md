---
name: aprendizado
description: Histórico de aprendizado das ofertas do Rafael (X1 pelo WhatsApp e Direct com TSL ou VSL). Registra em linguagem comum mudança, teste, erro, leitura e decisão no histórico único da oferta, e responde o que mudou desde a última rodada, por que abandonamos um gancho, o que estava no ar quando as vendas caíram, em que minuto a VSL mostra o produto e quantos chegaram, que dúvidas apareceram entre quem pagou e quem não pagou, se um erro já aconteceu em outra oferta, o que do X1 vale no Direct e qual decisão tomar primeiro. Use para "troquei o gancho", "o checkout do Premium estava abrindo o Básico", "mudei a primeira mensagem do México", "coloquei a demonstração mais cedo na VSL", "abre o histórico desta oferta", "o que vale fazer agora?".
---
# Aprendizado das ofertas

O método e as definições estão em `referencias/aprendizado.md` (fonte única). As ferramentas são `ferramentas/aprendizado.py`, `ferramentas/trafego.py --registrar` e `ferramentas/gps_contagem.py --objecoes`. Nenhum agente novo: o dono do histórico é o `gestor-de-trafego`, e cada agente registra o que produziu ou viu (seção "Aprendizado" de cada um).

## 1. Ache a oferta
Use o id, ou `python ferramentas/oferta.py encontrar "<o que ele disse>"`. Mais de uma: pergunte qual, mostrando id e nome. Os comandos de `aprendizado.py` aceitam o id ou um termo que ache uma oferta só.

## 2. Ele contou uma mudança, um teste ou um erro: registre sem pedir formulário
Tire da frase o que der e pergunte só o que faltar pra recuperar depois: a data, qual anúncio, plano ou mercado. Não exija experimento formal.

| Ele disse | Comando |
|---|---|
| "troquei o gancho do A1" | `aprendizado.py registrar <id> --tipo mudanca --titulo "troquei o gancho do A1-G1" --origem rafael --anuncio A1-G1 --mudou "..." --motivo "..." [--comparavel "..."]` e, se gerou arquivo novo, `veiculacao ... --desde <data>` |
| "o checkout do Premium estava abrindo o Básico" | `registrar <id> --tipo erro --titulo "..." --destino tsl --sintoma "..." --causa "..." --causa-status confirmada\|investigando --reconhecer "..." --condicao destino=tsl --condicao checkout.plataforma=<plataforma>`; depois da correção, `atualizar <id> <A-id> --correcao "..."` e, conferido no celular, `--verificacao "..."` |
| "mudei a primeira mensagem do México" | `registrar <id> --tipo mudanca --titulo "..." --mercado MX --origem rafael --componente flow:<chave>=v<n>` |
| "coloquei a demonstração mais cedo na VSL" | `componente <id> --tipo vsl --chave <vsl> --versao v<n> --elemento primeira_demonstracao=<s> ...` e `registrar <id> --tipo mudanca --destino vsl ...` |
| "subi a página nova" / "publiquei o flow" | `componente <id> --tipo pagina\|flow\|checkout ... --desde <data> --elemento ...` |
| "subi estes anúncios" (com os ids) | `oferta.py campanha <id> --id <campanha>` e um `veiculacao` por anúncio e destino |
| "aquela venda era do A2, a atribuição estava errada" | `releitura <id> <A-leitura> --leitura "..." --categoria medicao --por-que-parecia-razoavel "..."` |
| "decidi pausar o A1" | `decidir <id> <A-leitura> --decisao "..." --motivo "..."` |
| "isso funcionou, guarda" | `registrar <id> --tipo aprendizado --titulo "..." --reaproveitar "..." --contexto "..."` |

- O registro de mudança já avisa se algo parecido deu errado antes e se as condições ainda valem.
- Diga ao Rafael numa linha o id do registro, o que ficou anotado e o que mais mudou no mesmo período.

## 3. Perguntas
| Pergunta | Comando | Como responder |
|---|---|---|
| "Abre o histórico desta oferta e mostra o que mudou desde a última rodada" | `historico <id> --desde-rodada` | mudanças, versões que entraram no ar e erros desde a última rodada ou leitura, em até 8 linhas, com os ids |
| "Por que abandonamos esse gancho? Era o anúncio ou mais à frente?" | `explicar <id> --anuncio <A1-G1>` | entrada barata e pouco comprador = depois do clique; entrada cara = anúncio. Inclua a decisão, o motivo da época e as releituras |
| "Quais dúvidas apareceram antes do Pix/OXXO e também entre quem pagou?" | `objecoes <id> --etapa antes_do_pagamento` | tamanho dos grupos, cada objeção uma vez por conversa, desconhecido separado; hipótese não é objeção |
| "Qual versão da TSL e qual checkout estavam no ar quando as vendas caíram?" | `no-ar <id> --data <dia da queda>` (e `historico <id> --tipo leitura`) | versões, para onde ia cada botão, anúncios e mudanças ou erros a até 3 dias |
| "Em que minuto a VSL mostra o produto e quantos chegaram lá?" | `vsl <id> [--data D]` | minuto e segundo, quantos chegaram ÷ plays (e ÷ visitas), a abertura do anúncio ao lado da abertura da VSL |
| "Já tivemos esse erro em outra oferta? Como resolvemos?" | `buscar "<sintoma>" --tipo erro` e `checar <id> "<o que vai fazer>"` | oferta, data, causa, correção, verificação e se as condições valem hoje |
| "Qual aprendizado do X1 vale no Direct e o que muda?" | `transferir --de x1 --para direct` | o aprendizado, onde valeu, se já foi levado, e as diferenças de contexto |
| "Com os dados de hoje, qual decisão você tomaria primeiro?" | `proximos [--oferta <id>]` (o CEO responde) | até 3 passos com evidência e link, ação, o que observar, esforço e verba |
| "X1 ou Direct está dando mais dinheiro?" | `comparar <x1> <direct>` | custo por comprador e margem após mídia por comprador, com volume e cobertura; avise moeda, mercado ou período diferentes |

## 4. Regras
- Dado ausente não é zero. Pagamento pendente dentro da janela não é perda. Pouca verba não é desempenho.
- Nunca apague nem reescreva registro. Correção, verificação e nova leitura entram como registro novo.
- Fora do repositório público: dados pessoais, conversas brutas e comprovantes. O histórico fica na pasta da oferta, que também já fica fora.
- Oferta de exemplo (`ofertas/_exemplo-*`) valida o fluxo e nunca sustenta conclusão comercial. Ela só entra nas buscas com `--exemplos`.
- A agência não cria nem mexe em campanha na Meta, e não produz o entregável. A correção na Meta (pausar, trocar destino no anúncio) é do Rafael. A correção na página, no checkout ou no flow, a agência só faz no escopo autorizado (regras 2 e 3 do `CLAUDE.md`).
