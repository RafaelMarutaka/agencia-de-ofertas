---
tarefas: montar agente de copy com Claude; ensinar conceitos de copy pra IA; testar se a IA entende lead ou mecanismo; avaliar skill com gabarito; reduzir custo de modelo por tarefa; organizar agência em repositório com Claude Code; agente que escreve VSL erra o mecanismo
tema: agentes de IA aplicados a copy e operação
mercado: BR
canal: Direct; X1
etapa: copy; operação
fonte: https://www.youtube.com/watch?v=Q5W1A6_JKFI
publicado: 2026-12-01
evidencia: experiencia-relatada
criado: 2026-12-04
atualizado: 2026-12-04
resumo: antes de criar skills, definir cada conceito de copy (o que é, outros nomes, o que não é, relações), testar se o modelo reconhece cada um contra um gabarito feito por humano e medir qualidade e custo de cada skill
---
# Agente de IA pra copy: ontologia, avaliação com gabarito e custo por skill (VTurb 184)

## Procedimento
Derick Carneiro, no podcast da VTurb, contando como monta o agente de copy dele.

1. **O conhecimento tácito é o gargalo** (2:44:15 a 2:46:27). O que o copywriter faz sem pensar precisa virar texto pra IA.
2. **Listar tudo que o agente precisa saber** (3:25:26 a 3:26:19). Como pesquisar, como montar o briefing, como escrever VSL com e sem mecanismo do problema, de renda, do Brasil. Diz que tirou a ideia de uma tabela de requisitos citada num vídeo de terceiro.
3. **Ontologia de cada conceito** (3:26:19 a 3:28:28). Pra big idea, ângulo, gancho, lead, mecanismo do problema, mecanismo da solução, crença, oferta:
   - o que é;
   - outros nomes (big idea = ideia, conceito, grande ideia; VSL = vídeo de vendas);
   - o que não é e como difere dos vizinhos (ângulo é a perspectiva em que a informação aparece; big idea é o motivo que faria qualquer um parar);
   - relações (big idea liga com ângulo, gancho, lead).
   Ele guarda num arquivo TypeScript e num banco relacional.
4. **Avaliar se o modelo entendeu, com gabarito** (3:31:56 a 3:34:54):
   - ele mesmo marca onde está a lead em cerca de 50 VSLs;
   - um segundo modelo, sem o gabarito, recebe só a definição e marca a lead nas mesmas VSLs;
   - o Claude compara com o gabarito e reescreve a definição até as respostas baterem;
   - cuidado com definição específica demais: se todas as VSLs do gabarito abrem com "nova descoberta", o modelo aprende isso e erra a lead de história. Variar o gabarito.
   Repetir pra cada conceito.
5. **Só então criar as skills** (3:34:54) e avaliar cada uma pelo resultado: contra gabarito ou com juiz humano ("essa lead tá boa, essa tá ruim") (3:35:43).
6. **Medir custo por execução** (3:35:18 a 3:36:10). Testar o modelo barato na mesma tarefa e ficar com o mais barato que mantém a qualidade.
7. **Onde roda** (3:37:46 a 3:40:51). Pra uso interno, Claude Code e repositório privado no GitHub; pra rodar 24 h, uma máquina virtual ou um computador ligado em casa. Pra vender como produto entram servidor, banco de dados e um desenvolvedor cuidando de segurança.

## Contexto
Ele está construindo um produto de IA de copy próprio, ainda não lançado. Na visão dele, o mercado de resposta direta "vibecoda" (pede um painel ou agente pronto ao Claude) e o resultado quebra ao escalar. O exemplo é um agente de VSL de renda que inventa uma bactéria no intestino sabotando o enriquecimento (3:30:14), porque não sabe que mecanismo de saúde não cabe em oferta de renda.

## Evidência
Experiência relatada e opinião. Nada mostrado na tela, nenhum número de acerto, de custo ou de vendas. "Ninguém no mercado faz isso" (3:28:52 e 3:36:10) é opinião do Derick; o apresentador concorda só como impressão. Valores de modelo e de computador foram ditos de passagem e não conferidos. Nomes de empresas de máquina virtual ouvidos na legenda automática, não confirmados.

## Resultado
Não consegui ver. Ele não mostrou o agente funcionando nem copy gerada.

## Limitações
- Ele vende consultoria de implantação de agente (3:45:41), então tem interesse em que pareça difícil.
- O método depende de um gabarito humano bom: quem marca a lead errado ensina errado.
- Legenda automática; termos técnicos (evals, harness, MCP) foram reconstruídos pelo contexto.

## Divergências
Nenhuma dentro do episódio. O apresentador compara com ajuste fino do modelo; o Derick corrige: é uma camada de conhecimento do agente, não mexe no modelo (3:28:28 a 3:28:52).

## Aplicação
Hipótese pra agência, não regra:
- O repositório da agência já cobre a parte de definição (CLAUDE.md, referências como fonte única, skills). Falta a parte de avaliação: um gabarito com peças nossas aprovadas e reprovadas pra conferir se um agente reconhece gancho, ângulo e mecanismo como o Rafael entende.
- Teste pequeno: pegar 10 a 20 copys já aprovadas pelo Rafael, marcar o gancho e o mecanismo, e ver se o `revisor` acerta só com as definições de `referencias/`. Onde errar, a definição está ambígua.
- O exemplo da bactéria serve de checagem pro revisor: o mecanismo tem que combinar com o nicho da ficha.
- Se virar mudança de processo, vai como proposta em `conhecimento/propostas/` pro Rafael decidir.

## Fonte
- Derick Carneiro, Segredos da Escala #184, VTurb, publicado em 01/12/2026: https://www.youtube.com/watch?v=Q5W1A6_JKFI (2:44:15 a 2:46:27; 3:24:38 a 3:42:39).
