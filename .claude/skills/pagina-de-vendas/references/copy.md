# Fórmulas de copy por seção

Tirado de 10 páginas de produtos digitais de low ticket (dez/2026): massoterapiachinesa, vetilustrada, partituraspiano,
fisioterapiahub (Netlify, do operador), regularizacaoimoveis.digitalrgm, atlasdasoldagemgold,
reforma.mapavisual, guiasimples, infocenter (equipamentos hospitalares), mapa-da-aprovacao-ibge.
Resumo da análise em `analise-10-paginas.md`.

Marcação: `|` quebra linha, `*x*` pinta na cor da paleta, `**x**` negrito.

## Topo
Mostre o benefício de começar agora. Para prazo aprovado, siga o contrato de topbar no SKILL.md. Sem renovação diária automática.

## Hero
- **Badge:** "GUIA VISUAL PARA <PÚBLICO>" / "APP PROFISSIONAL PARA <PÚBLICO>" / "FEITO PRA <PÚBLICO>".
- **H1 em 2 partes (branco | cor):** número + o que é + promessa curta.
  - "+120 TÉCNICAS DE MASSOTERAPIA CHINESA | *EM UM APP PROFISSIONAL*"
  - "70 PARTITURAS SIMPLES DE PIANO | *PRA TOCAR SUA PRIMEIRA MÚSICA HOJE*"
  - "45 FICHAS PRA REGULAR SUA MIG/MAG | *SEM ADIVINHAÇÃO*"
  - Alternativa das concorrentes: começar pela ação. "SAIBA O QUE MEDIR PRIMEIRO | *ANTES DE CONDENAR UMA PLACA CARA*"
  - Máx. ~9 palavras em branco + ~5 na cor. Número sempre em algarismo.
- **Contador:** formato + onde abre ("GUIA ILUSTRADO EM PDF · ABRE NO CELULAR"). Número de
  clientes ("+3.200 JÁ USAM") só se for real.
- **Sub:** a COMUNICAÇÃO do briefing (pergunta de dor) + o mecanismo em 1 frase ("Compare o
  defeito com as ilustrações e veja por onde começar").
- **CTA:** "QUERO O <PRODUTO CURTO> AGORA" / "QUERO MEU ACESSO AGORA". Seta → é automática.
- **Selos:** Acesso imediato · Abre no celular · 30 dias de garantia.

## Como você recebe (3 itens)
e-mail em poucos minutos → abre no celular/imprime → usa (offline, na bancada, do lado da máquina).

## Dores
- Pílula "VOCÊ SE IDENTIFICA?"; título-pergunta em 2 cores: "ALGUMA DESSAS SITUAÇÕES | *TE CUSTOU CLIENTE?*",
  "QUANTO ARAME E GÁS | *JÁ FORAM NO CHUTE?*", "ALGUMA DESSAS CENAS | *JÁ TE CUSTOU NOTA?*".
- 5 cenas, 1 frase cada, 2ª pessoa, presente, com detalhe do nicho. Padrões que aparecem em
  todas: repetir o mesmo jeito errado; não saber a causa; caçar vídeo/YouTube; pagar duas vezes
  (técnico, retrabalho, material); perder dinheiro/cliente/prazo.
- Fecho: "SE MARCOU PELO MENOS 1, ESSE <MATERIAL> FOI FEITO PRA VOCÊ."

## Prévias ("Veja como é por dentro")
Todas as concorrentes mostram o material por dentro (galeria de fichas). Sem imagens reais, as
`fichas` desenham cards: rótulo do módulo, número, título do problema, 3 causas, "Confira
primeiro: …". 6 fichas, cobrindo módulos diferentes.

## O que você vai receber (6 itens)
Quantidade + o que tem em cada unidade + diferencial + organização + formato/dispositivo
(+ acesso vitalício, se for verdade). CTA opcional no fim.

## Para quem é (4 perfis)
Os perfis do PÚBLICO, cada um com 1 frase de dor própria (não repetir a mesma dor).

## Conta ("Quanto custa…?")
Truque das páginas de equipamento hospitalar e lavadora: comparar o custo do problema
(visita técnica, retrabalho, hora parada) com o preço do produto. Sem inventar valor de mercado.

## Bônus
Pílula "SOMENTE NO PLANO COMPLETO"; "BÔNUS *EXCLUSIVOS*"; cada card: BÔNUS 0X, título do
briefing, descrição de 1 linha com uso prático, ~~R$ 27,00~~ INCLUÍDO. Total riscado.

## Planos
- Básico: "SÓ O <PRODUTO>, SEM OS BÔNUS", 3 itens ✓ + "Sem os 3 bônus exclusivos" ✕.
- Completo: tag MAIS RECOMENDADO, mesmos 3 itens + os bônus (com a descrição em cinza) +
  "Inclui todos os 3 bônus"; "De R$ <soma real> por apenas".
- Rodapé: "30 dias de garantia incondicional · Pagamento seguro via PIX ou Cartão".

### Destaque abaixo do botão do Básico

A seta no celular leva ao plano superior, sem trocar a escolha nem abrir o checkout. Use `planos.completo.nome_curto` igual ao nome comercial aprovado (Premium ou Completo). Não escreva a diferença de preço nessa chamada.

1. Consulte o relatório de pagamentos autorizado da mesma oferta, versão, canal e mercado. Use um período fechado representativo, sem escolher a janela pelo resultado. Conte compradores únicos com primeiro pedido pago e confirmado, excluindo testes, duplicações, cancelamentos, estornos, upgrades posteriores e pedidos pendentes. Para o mesmo plano em dois preços, conte uma pessoa uma vez. Se houver lacunas, omita os dados. Não use simulações, cliques, faturamento ou números do concorrente.
2. Em `planos.nudge.compras`, informe `total` e `completo` inteiros (todos e os que escolheram o superior), `inicio` e `fim` em AAAA-MM-DD, `fonte` como referência interna sem dados pessoais e `verificado` booleano verdadeiro só após conciliar. O build calcula o percentual inteiro e a barra juntos. Exibe também contagens e período. Use só com maioria visível e ao menos 30 compradores, limite editorial para evitar amostras muito pequenas. A faixa mostra um histórico, sem prever vendas.
3. O padrão usa “dos compradores”. O campo `publico` pode trazer “das costureiras”, “de las personas que compraron” ou equivalente no idioma da oferta apenas se o segmento de toda a base estiver confirmado. Nesse caso marque `publico_verificado` verdadeiro. O tema do produto não comprova profissão nem gênero.
4. Para lançamentos e dados insuficientes, priorize como primeiro bônus o que mais resolve uma objeção, respeitando a ficha. O gerador destaca o título real. Sem bônus, convida a comparar os planos. Número, texto e barra livres do nudge antigo são ignorados. Para idiomas fora de pt/es/en, traduza o convite em `rotulos[7]` sem estatística. Reconfira a base ao atualizar a página.

## Pop-up ao clicar no Básico
"Espera! Leve o Completo por muito menos" + o que os bônus são, entre parênteses + De/Por.
Recusa: "Não, quero continuar só com o Básico".

## Garantia
Título padrão "CONFIAMOS *TANTO* NO MATERIAL QUE DAMOS *30 DIAS* DE GARANTIA INCONDICIONAL".
Texto: use o material na prática → se não ajudar, é só pedir → devolve cada centavo, sem pergunta.

## FAQ (7)
Ver `mapa-briefing.md`. Respostas curtas, primeira aberta. Sempre a pergunta "Qual a diferença
entre os planos?" e uma que diga o que o material NÃO faz.

## CTA final
"A PRÓXIMA <SITUAÇÃO> | *NÃO PRECISA <CONSEQUÊNCIA>*" / "SUA PRÓXIMA PROVA NÃO VAI ESPERAR…" +
"Por menos de R$ <preço básico arredondado pra cima> você tem…" + CTA + 3 selos.

---

# Escrita humanizada (resumo; no repositório da agência, `referencias/escrita-humanizada.md` manda)

- Zero travessão (—). Use vírgula, ponto, dois-pontos ou parênteses.
- Nada de "Não é só X, é Y", "não apenas… mas também", "Mais do que X".
- Corte vocabulário de IA: jornada, desbloquear, potencializar, crucial, essencial, robusto,
  transformador, revolucionário, imperdível, "no mundo de hoje", "além disso", "vale ressaltar".
- Benefício concreto (o que, quanto, em quanto tempo), não adjetivo.
- Ritmo variado: frase curta, frase longa, fragmento. Oralidade BR leve: pra, tá, aí.
- Não repetir o mesmo molde de frase em itens seguidos (variar o começo das dores).
- Não listar sempre de 3 em 3 por costume; listar o que existe.
- Nunca inventar número, depoimento, nome, estudo ou prova.
- Releia em voz alta: "a pessoa do nicho escreveria isso numa conversa?"
