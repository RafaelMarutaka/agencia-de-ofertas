# Aprendizado: Moldes de fieltro (EXEMPLO X1)

> Gerado por `ferramentas/aprendizado.py` a partir de `historico.jsonl` (só acrescenta; nada é apagado). Método: `referencias/aprendizado.md`.

> **EXEMPLO IDENTIFICADO.** Dados fictícios pra validar o fluxo. Não sustenta nenhuma conclusão comercial.

## Resumo

- Nenhum erro aberto
- Reaproveitar: [A-0018](#a-0018) quando o anúncio promete mostrar o material, o primeiro passo depois do clique mostra páginas reais antes do preço (vale em: X1 MX, ticket MX$100 a MX$200, público frio, SPEI/OXXO; a saudação em áudio entrou no mesmo dia (não isolado))
- Decisão [A-0005](#a-0005) (2026-11-10): pausar A1-G1 (gancho da prévia) e manter A2-G1
- Decisão [A-0017](#a-0017) (2026-11-23): manter A1-G1 com o flow de prévia e levar a prévia pro A2-G1

## No ar agora

- flow:funil-previa=v1 desde 2026-11-16 · primeira mensagem mostra 3 páginas reais antes do preço (prévia); pagamento só depois
- flow:funil-principal=v2 desde 2026-11-16 · saudação por áudio de 8 s no lugar do texto
- anúncio A1-G1 → x1 flow funil-previa=v1 (arquivo `10-anuncios/criativos/A1-G1.mp4`)
- anúncio A2-G1 → x1 flow funil-principal=v2 (arquivo `10-anuncios/criativos/A2-G1.mp4`)

## Histórico (mais antigo primeiro)

<a id="a-0001"></a>
### A-0001 · 2026-11-03 · Versão no ar: flow funil-principal v1 no ar

- origem: agencia
- No ar: 2026-11-03 a 2026-11-16 · paga antes: primeira mensagem já pede o pagamento
- Elementos: fluxo: paga_antes; primeira_mensagem: saudação + preço + SPEI/OXXO; pagamento: spei+oxxo; contribuicao: variável (MX$100 a MX$200)

<a id="a-0002"></a>
### A-0002 · 2026-11-03 · Anúncio veiculado: A1-G1 → x1 (flow funil-principal=v1)

- x1
- Anúncio A1-G1 (id 120000000000001) · arquivo `10-anuncios/criativos/A1-G1.mp4` · copy A1-G1 · destino x1 flow funil-principal=v1
- No ar: 2026-11-03 a 2026-11-16
- No vídeo: primeiro frame: mãos folheando o molde no celular; primeira frase: Mira por dentro los 30 moldes; demonstracao s: 2.0; promessa: ver o material por dentro antes de decidir; cta: Enviar mensaje

<a id="a-0003"></a>
### A-0003 · 2026-11-03 · Anúncio veiculado: A2-G1 → x1 (flow funil-principal=v1)

- x1
- Anúncio A2-G1 (id 120000000000002) · arquivo `10-anuncios/criativos/A2-G1.mp4` · copy A2-G1 · destino x1 flow funil-principal=v1
- No ar: 2026-11-03 a 2026-11-16
- No vídeo: primeiro frame: nacimiento pronto na mesa; primeira frase: Por 100 pesos armas el nacimiento completo; demonstracao s: 6.0; promessa: preço baixo e resultado pronto; cta: Enviar mensaje

<a id="a-0004"></a>
### A-0004 · 2026-11-09 · Leitura de resultado: Leitura 2026-11-03 a 2026-11-09

- MX · x1
- Período afetado: 2026-11-03 a 2026-11-09
- Tipo de leitura: desempenho com volume
- Moeda MX$ · janela de confirmação 72 h · cobertura: meta ok, leona ok (etiquetas por etapa), xpag extrato ok, utmify não usada no X1
  - A1-G1: 150 conversas (contatos identificados na Leona), 4 compradores, custo por comprador MX$ 75,00, margem por 100 MX$ 106,67 → sugerido **retestar** (desempenho com volume: decisão retestar com volume)
  - A2-G1: 75 conversas (contatos identificados na Leona), 9 compradores, custo por comprador MX$ 33,33, margem por 100 MX$ 920,00 → sugerido **escalar** (desempenho com volume: decisão escalar com volume)
- No ar naquela data: flow:funil-principal=v1, A1-G1→x1, A2-G1→x1
- Outras mudanças no mesmo período: 2026-11-03 A-0001 versão no ar: flow:funil-principal=v1
- Arquivos: `13-resultados/2026-11-03_2026-11-09.json`, `13-resultados/2026-11-03_2026-11-09.md`
- Decisão A-0005 (2026-11-10): pausar A1-G1 (gancho da prévia) e manter A2-G1 · motivo: A1-G1 com custo por comprador de MX$75 contra MX$33 do A2-G1, os dois com MX$300 de gasto
- **Nova leitura A-0008 (2026-11-14)**: com os OXXO confirmados, A1-G1 teve 7 compradores (MX$43 por comprador). O gancho não trouxe público ruim: faltava medir o OXXO e o flow pedia pagamento antes de mostrar a prévia que o anúncio prometia (falha de medição ou atribuição). Por que a original parecia razoável: na época a Leona mostrava 4 pagos e o A2-G1 tinha o dobro de compradores com o mesmo gasto; pausar protegia a verba do teste

<a id="a-0005"></a>
### A-0005 · 2026-11-10 · Decisão: pausar A1-G1 (gancho da prévia) e manter A2-G1

- MX · x1
- Por quê: A1-G1 com custo por comprador de MX$75 contra MX$33 do A2-G1, os dois com MX$300 de gasto
- Evidência na época: A-0004: Leitura 2026-11-03 a 2026-11-09
- Decisão: pausar A1-G1 (gancho da prévia) e manter A2-G1
- Resultado: abandonado
- Limitações: 5 OXXO do A1-G1 ainda dentro da janela de 72 h
- Sobre: [A-0004](#a-0004)

<a id="a-0006"></a>
### A-0006 · 2026-11-12 · Erro: OXXO pago não marcado como pago na Leona

- MX · x1 · origem: agencia
- Período afetado: 2026-11-03 a 2026-11-11
- Sintoma: extrato da XPag com 7 pagamentos do A1-G1 e a Leona com 4
- Causa: webhook da XPag pra OXXO não aplicava a etiqueta pago (só SPEI aplicava) (confirmada)
- Correção: webhook de OXXO religado na integração da XPag
- Verificação depois: 14/11: 3 pagamentos OXXO de teste marcados como pagos em até 10 min
- Como reconhecer se voltar: extrato do meio de pagamento com mais pagos que a etiqueta pago da Leona, só em OXXO
- Situação: **verificado**
- Condições: canal=x1, flow.pagamento=spei+oxxo, mercado=MX
- No ar naquela data: flow:funil-principal=v1, A1-G1→x1, A2-G1→x1
- Outras mudanças no mesmo período: 2026-11-03 A-0001 versão no ar: flow:funil-principal=v1
- Atualização A-0007 (2026-11-14): verificacao: 14/11: 3 pagamentos OXXO de teste marcados como pagos em até 10 min; status: verificado

<a id="a-0009"></a>
### A-0009 · 2026-11-16 · Rodada: Rodada 2: A1-G1 volta com flow de prévia

- MX · x1
- Por quê: releitura A-0008: o problema era medição e o flow, não o gancho
- No ar antes da mudança: flow:funil-principal=v1, A1-G1→x1, A2-G1→x1

<a id="a-0010"></a>
### A-0010 · 2026-11-16 · Mudança: flow de prévia pra quem vem do A1-G1

- MX · x1 · origem: rafael
- Por quê: o anúncio promete ver por dentro e o flow começava pedindo pagamento
- O que mudou: primeira mensagem mostra 3 páginas reais antes do preço (prévia); pagamento só depois
- O que ficou comparável: mesmo criativo A1-G1, mesma copy, mesmo público, mesmo preço MX$100 a MX$200
- Hipótese: mostrar antes de cobrar aumenta compradores por conversa
- No ar antes da mudança: flow:funil-principal=v1, A1-G1→x1, A2-G1→x1
- Outras mudanças no mesmo período: 2026-11-16 A-0011 versão no ar: flow:funil-previa=v1; 2026-11-16 A-0013 mudança: mudei a primeira mensagem do México (saudação com áudio); 2026-11-16 A-0014 versão no ar: flow:funil-principal=v2

<a id="a-0011"></a>
### A-0011 · 2026-11-16 · Versão no ar: flow funil-previa v1 no ar

- origem: rafael
- Por quê: A-0010: flow de prévia pra quem vem do A1-G1
- No ar: 2026-11-16 a hoje · primeira mensagem mostra 3 páginas reais antes do preço (prévia); pagamento só depois

<a id="a-0012"></a>
### A-0012 · 2026-11-16 · Anúncio veiculado: A1-G1 → x1 (flow funil-previa=v1)

- x1
- Anúncio A1-G1 (id 120000000000001) · arquivo `10-anuncios/criativos/A1-G1.mp4` · copy A1-G1 · destino x1 flow funil-previa=v1
- No ar: 2026-11-16 a hoje
- No vídeo: primeiro frame: mãos folheando o molde no celular; primeira frase: Mira por dentro los 30 moldes; demonstracao s: 2.0; promessa: ver o material por dentro antes de decidir; cta: Enviar mensaje

<a id="a-0013"></a>
### A-0013 · 2026-11-16 · Mudança: mudei a primeira mensagem do México (saudação com áudio)

- MX · x1 · origem: rafael
- Por quê: teste do Rafael no mesmo dia
- O que mudou: saudação por áudio de 8 s no lugar do texto
- No ar antes da mudança: flow:funil-principal=v1, A1-G1→x1, A2-G1→x1
- Outras mudanças no mesmo período: 2026-11-16 A-0010 mudança: flow de prévia pra quem vem do A1-G1; 2026-11-16 A-0011 versão no ar: flow:funil-previa=v1; 2026-11-16 A-0014 versão no ar: flow:funil-principal=v2

<a id="a-0014"></a>
### A-0014 · 2026-11-16 · Versão no ar: flow funil-principal v2 no ar

- origem: rafael
- Por quê: A-0013: mudei a primeira mensagem do México (saudação com áudio)
- No ar: 2026-11-16 a hoje · saudação por áudio de 8 s no lugar do texto

<a id="a-0015"></a>
### A-0015 · 2026-11-16 · Anúncio veiculado: A2-G1 → x1 (flow funil-principal=v2)

- x1
- Anúncio A2-G1 (id 120000000000002) · arquivo `10-anuncios/criativos/A2-G1.mp4` · copy A2-G1 · destino x1 flow funil-principal=v2
- No ar: 2026-11-16 a hoje
- No vídeo: primeiro frame: nacimiento pronto na mesa; primeira frase: Por 100 pesos armas el nacimiento completo; demonstracao s: 6.0; promessa: preço baixo e resultado pronto; cta: Enviar mensaje

<a id="a-0016"></a>
### A-0016 · 2026-11-22 · Leitura de resultado: Leitura 2026-11-16 a 2026-11-22

- MX · x1
- Período afetado: 2026-11-16 a 2026-11-22
- Tipo de leitura: desempenho com volume
- Moeda MX$ · janela de confirmação 72 h · cobertura: meta ok, leona ok, xpag ok (webhook OXXO corrigido)
  - A1-G1: 140 conversas (contatos identificados na Leona), 12 compradores, custo por comprador MX$ 25,00, margem por 100 MX$ 814,29 → sugerido **escalar** (desempenho com volume: decisão escalar com volume)
  - A2-G1: 80 conversas (contatos identificados na Leona), 9 compradores, custo por comprador MX$ 33,33, margem por 100 MX$ 700,00 → sugerido **escalar** (desempenho com volume: decisão escalar com volume)
- No ar naquela data: flow:funil-previa=v1, flow:funil-principal=v2, A1-G1→x1, A2-G1→x1
- Outras mudanças no mesmo período: 2026-11-16 A-0010 mudança: flow de prévia pra quem vem do A1-G1; 2026-11-16 A-0011 versão no ar: flow:funil-previa=v1; 2026-11-16 A-0013 mudança: mudei a primeira mensagem do México (saudação com áudio); 2026-11-16 A-0014 versão no ar: flow:funil-principal=v2
- Arquivos: `13-resultados/2026-11-16_2026-11-22.json`, `13-resultados/2026-11-16_2026-11-22.md`
- Decisão A-0017 (2026-11-23): manter A1-G1 com o flow de prévia e levar a prévia pro A2-G1 · motivo: A1-G1 foi de 4 pra 12 compradores com o mesmo gasto; a saudação em áudio mudou no mesmo dia nos dois flows, então parte do ganho pode ser dela

<a id="a-0017"></a>
### A-0017 · 2026-11-23 · Decisão: manter A1-G1 com o flow de prévia e levar a prévia pro A2-G1

- MX · x1
- Por quê: A1-G1 foi de 4 pra 12 compradores com o mesmo gasto; a saudação em áudio mudou no mesmo dia nos dois flows, então parte do ganho pode ser dela
- Evidência na época: A-0016: Leitura 2026-11-16 a 2026-11-22
- Decisão: manter A1-G1 com o flow de prévia e levar a prévia pro A2-G1
- Resultado: melhor
- Sobre: [A-0016](#a-0016)

<a id="a-0018"></a>
### A-0018 · 2026-11-23 · Aprendizado: anúncio que promete ver por dentro pede flow de prévia

- MX · x1
- Evidência na época: A-0004 x A-0016: A1-G1 de MX$75 (MX$43 na releitura) pra MX$25 por comprador
- O que reaproveitar: quando o anúncio promete mostrar o material, o primeiro passo depois do clique mostra páginas reais antes do preço
- Em que contexto vale: X1 MX, ticket MX$100 a MX$200, público frio, SPEI/OXXO; a saudação em áudio entrou no mesmo dia (não isolado)
- Condições: canal=x1, veiculacao.promessa=ver por dentro
- No ar naquela data: flow:funil-previa=v1, flow:funil-principal=v2, A1-G1→x1, A2-G1→x1
- Arquivos: `13-resultados/2026-11-16_2026-11-22.md`

