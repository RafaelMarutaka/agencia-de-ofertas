# Meta Ads 2026: como o algoritmo escolhe (fonte única)

Método geral (prioridade 7 do `CLAUDE.md`). Onde conflitar com `referencias/trafego.md`, vale o `trafego.md`. Números da Meta citados aqui são de estudos dela, não meta nem garantia pra nossa conta.
Origem: posts de Felipe Lona (@Lonamkt_) e Ira Bodnar (Ryze AI), dez/2026, com dados de Meta Engineering e relatórios de resultado da Meta.

Cada skill lê só a sua seção:
| Seção | Quem lê |
|---|---|
| 1. Criativo e copy de anúncio | `criativos-white`, `criativos-black`, `producao-de-criativos*`, `copy-de-anuncio*`, `roteiro-de-vsl` |
| 2. Mineração | `minerador-de-oferta` |
| 3. Página | `pagina-de-vendas`, copywriter-pagina |
| 4. Gestão de campanha | `trafego`, `subir-campanha`, gestor-de-trafego |

## 0. A base (todos)
O [Andromeda da Meta](https://engineering.fb.com/2026/10/28/ml-applications/meta-andromeda-next-gen-ads-retrieval-gpu-co-design/) recupera candidatos para a classificação personalizada dos anúncios. A menção de um perfil na copy não garante entrega exclusiva ou automática a esse grupo. Compare resultados e confira os sinais de conversão.

**De onde vem a orientação da agência**

- [VTurb, episódio 182, Rodrigo Krueger](https://segredosdaescala.com.br/episodios/182-rodrigo-krueger/) descreve anúncios de ICP, o perfil de cliente ideal. A equipe levanta perfis e abre cada anúncio com uma mensagem para um deles. Localize “anúncios de ICP” na transcrição.
- [VTurb, episódio 172, Ruy Guimarães](https://segredosdaescala.com.br/episodios/172-ruy-guimaraes/) separa ideia, ângulo, formato, nível de consciência e público. No capítulo sobre Andromeda e Advantage, exemplifica com profissionais de áreas diferentes.
- [VTurb, episódio 179, Marconi Romulo](https://segredosdaescala.com.br/episodios/179-marconi-romulo/) recomenda identificar com quem a peça fala e qual a motivação antes de testar a mensagem em outro grupo.

A exigência de registrar o trecho literal do hook é uma decisão editorial da agência. Aplique a revisão de [atributos pessoais](https://achearegra.internetlab.org.br/regras/meta/violacoes-de-privacidade-e-atributos-pessoais/) antes da entrega.

## 1. Criativo e copy de anúncio
- **Conceitos diferentes, não variações.** Dez versões quase iguais contam como uma ideia só ("Creative limited"). Cada criativo do teste muda ângulo, pessoa no vídeo e/ou formato. Isso reforça a regra 13 do `CLAUDE.md` (cada criativo ataca uma fatia de público).
- **Mude a mensagem, não a oferta.** O mesmo produto pra situações diferentes: iniciante / quem já faz / quem quer escalar. Tire as fatias do `04-gps/gps.md`.
- Identifique no hook o grupo ou o contexto, como “na troca de plantão da enfermagem”. Em temas sensíveis, trate o contexto sem inferir características pessoais.
- **Assunto claro nos 3 primeiros segundos:** fala + texto na tela + produto em quadro dizendo o benefício. Curiosidade sem ligação com a oferta atrai a pessoa errada. Criativo vago ou "artístico" chega no público errado.
- **Teste os argumentos em vídeo.** Cada ângulo começa com uma ação do nicho e mantém clipes em movimento no corpo. Imagens são complementares após o gancho. Estático só se o operador pedir pra validar argumento rápido (ex.: 4 ângulos × 3 imagens); o argumento que vender vira vídeo.
- **Ganchos:** testar 3 a 5 primeiras frases com o resto da copy igual. Escolher o vencedor por retenção inicial + CTR de link + conversão, não só CTR (clique mais caro pode dar venda mais barata).
- **Criativo cansado:** preserve a ideia. Primeiro imagens/cenas novas com a mesma copy, depois headlines novas com a imagem vencedora, só então a copy inteira. Um anúncio novo por variação; o original segue rodando enquanto der lucro.
- **IA da Meta** (tamanhos, fundos, versão em vídeo) só pra multiplicar um vencedor. Conceito novo é nosso.
- **Remarketing:** não repita o mesmo anúncio. Prova social real, resposta a uma objeção, demonstração.
- **Parceria (perfil de criador):** quando houver criador autorizado, testar a mesma oferta pela página e pelo criador, com o resto igual.
- Nada disso libera inventar prova social ou resultado (regra geral 5).

## 2. Mineração (Biblioteca de Anúncios)
- Anúncio ativo há 30, 60 ou 90 dias e criativo com muitas versões no ar ao mesmo tempo = sinal de que vende. A biblioteca não mostra gasto nem ROAS: é sinal, não prova.
- Pesquise pelo domínio e abra a página do anunciante. A contagem por palavra-chave pode vir 10 a 20 vezes inflada.
- Se 15 de 40 anúncios de uma marca exploram o mesmo mecanismo, esse argumento merece estudo.
- Extraia gancho, promessa, mecanismo, prova e CTA, e modele a lógica sem copiar (regra geral 6).

## 3. Página
- A página continua o argumento vencedor do anúncio. Anúncio que promete facilidade e página que abre com preço perde a pessoa.
- Teste 5 a 10 headlines no anúncio e leve as melhores pra um A/B na página. CTR alto sozinho não prova que o título vende.
- Conversão da página pesa tanto quanto o tráfego: 1.000 cliques a R$1 com 2% = CPA R$50; com 4% = R$25.

## 4. Gestão de campanha
- **Medição:** pixel + API de Conversões juntos, deduplicados pelo mesmo `event_id`, com e-mail e telefone em hash. Cerca de 65% dos usuários de iPhone recusam rastreamento. Compare eventos recebidos com pedidos pagos (100 vendas não podem virar 200 eventos). Confira se o checkout envia o Purchase pelo servidor.
- **Evento de otimização:** a Meta acha mais do evento que você manda. O resto (começar por evento anterior, liberar compra depois) segue `trafego.md`.
- **CPA = CPM ÷ (1000 × CTR × conversão)**, taxas em decimal. CPM alto não é motivo pra pausar sozinho.
- **Não descarte ideia com pouco gasto:** R$2 gastos com CPA-alvo de R$20 não é dado. O corte segue `trafego.md` (1,5 × CPA máximo sem venda).
- **Fadiga ou outra coisa?** Compare 7 dias com os 7 anteriores. Frequência subindo (1,8 → 3,2) e CTR caindo = saturação. CPM subindo em várias campanhas com CTR estável = leilão. CTR estável e conversão caindo = página ou checkout.
- **Anúncio que não recebeu verba** (CBO com vários anúncios): os promissores podem ir pra uma campanha separada com orçamento controlado e limite de perda pelo CPA. No nosso 1-1-1 isso quase não acontece.
- **Verba:** de 10% a 20% pra teste, o resto nos validados. Não espalhe pouca verba em muitos anúncios.
- **Não mexa no que está vencendo:** mudança grande de orçamento, público ou criativo volta pro aprendizado. Escala em degraus (`trafego.md`). Criativo novo entra como anúncio novo.
- **Escale pelo lucro, não pelo ROAS:** ROAS de equilíbrio = 1 ÷ margem. Olhe o ROAS marginal (quanto o gasto extra trouxe a mais).
- **Remarketing:** ROAS alto não prova venda adicional. Com volume, teste de incrementalidade (lift) antes de subir verba de remarketing.
- **Posicionamentos:** compare custo por venda em Reels, Status do WhatsApp e Threads. Clique pro WhatsApp (X1) se mede pela venda: 100 conversas a R$3 com 10 vendas = CPA R$30, não R$3.
- **Lista de clientes:** suba a lista dos melhores compradores como sugestão no público Advantage+ e atualize todo mês.
- **Recomendações da IA da Meta:** uma por vez, e confira se ela só aumenta o orçamento.
