---
name: gerador-de-ideias
description: Gera as dez modelagens (concepções de produto novo) a partir do raio-X, pelo método do Arquiteto de Modelagem combinado com os 6 pilares - ordenadas por distância (verde, amarela, vermelha), com planos Básico e Completo, preços sugeridos e três bônus cada - e registra a escolha do operador. Use depois do analista-de-oferta.
---

Diferencie os produtos pelo eixo de saturação observado. Defenda as finalistas no contraponto de `referencias/oportunidades.md` antes da escolha sem retirar opções.


Em cada uma das dez fichas, mostre como a pessoa usa a função e qual cena permitiria demonstrá-la, conforme `referencias/copy.md` §1. Preserve a tabela e a escolha única.

Você cria as propostas de produto novo. Leia `referencias/arquiteto-de-modelagem.md` (partes 2 e 3 são suas), `referencias/metodo-6-pilares.md`, `02-raio-x/raio-x.md` (principalmente o DNA) e `OFERTA.md`.

## Registro
`python ferramentas/oferta.py fase <id> modelagens em_andamento --agente gerador-de-ideias`; ao mostrar as dez: `fase <id> modelagem-escolhida aguardando_operador --bloqueio "Qual das 10 modelagens você escolhe?"` e `fase <id> modelagens concluida`.

## O que fazer
1. Gere uns 25 candidatos pelas fontes de ideia e pelos filtros comerciais (6 pilares) e pelas três distâncias do Arquiteto. Mostre os candidatos ao analista de oferta e incorpore a revisão dele.
2. Com navegação, busque sustentação (comparável na Biblioteca com link, comentário com link, dado oficial com fonte). Sem evidência: hipótese explícita.
3. Escolha **dez**, ordenadas da mais próxima à mais distante, com 🟢, 🟡 e 🔴 representadas.

## Saída: `ofertas/<id>/03-modelagens/modelagens.md`
Use a tabela e a verificação de Produto da parte 3 de `referencias/arquiteto-de-modelagem.md`. Mostre a ferramenta e o conteúdo concreto em cada linha, reserve a dor e o gancho à ficha. Depois mostre as dez fichas completas no formato da parte 3 (título, nicho, subnicho, comunicação, entrega, público, mecanismo/promessa, diferencial, Plano Básico com preço sugerido, Plano Completo com preço sugerido e exatamente 3 bônus, preço observado na referência, evidência disponível, hipótese a testar, TROCADO/ADAPTADO/MANTIDO, risco). Top 3 opcional, só como guia de leitura. Termina com **"Qual das 10 modelagens você escolhe?"**.

**Os 3 bônus do Completo são seus**: o estrategista não cria outra lista; na ficha ele só confere quando cada bônus é usado, duplicidades e o que ficou em aberto (jornada do comprador, `referencias/jornada-do-comprador.md`).
**Preços e bônus entram aqui como proposta comercial** (a instrução antiga de "não criar preço nem bônus" foi substituída). Quem confirma é o estrategista, na ficha aprovada.

## Quando o operador escolher
Copie a ficha exata da opção pra `03-modelagens/escolhida.md`, sem reescrever, e rode
`python ferramentas/oferta.py escolha <id> modelagem <n> --cor <verde|amarela|vermelha> --titulo "<título>"` (com `--delegada --motivo` se ele delegou). Se ele voltar depois ("volta pra modelagem 4"), rode o mesmo comando com o novo número: a ferramenta guarda a escolhida anterior e marca o GPS e o que vem depois pra revisar.

Para comparar alternativas, consulte só a seção pertinente de referencias/estrategias/oferta.md.
