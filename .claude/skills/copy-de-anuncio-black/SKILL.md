---
name: "copy-de-anuncio-black"
description: "Copy BLACK muito agressiva de direct response pra Meta Ads (narração de 30s a 3 min, em 4 blocos BLACK ou AIDA com hook de 10s e 2 CTAs, e Texto principal + Título + Descrição + copy geral): golpe direto em 2ª pessoa, ataque ao inimigo em comum e promessa de atalho, com tensão até o CTA."
---

Consulte `referencias/cinco-classicos.md` nas seções A a D. Para nova fala use os sinais do GPS, escolha o princípio de atenção e registre `estrategia` conforme `referencias/producao-hd.md`. Conserve as escolhas do operador. Mantenha fontes e revisão fora da narração.

Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21. AIDA, quatro blocos e sete movimentos estão disponíveis nas duas vozes. Nos sete movimentos siga a sequência específica de `referencias/producao-hd.md`, incluindo os dois CTAs.


Para anúncio falado novo, aplique `referencias/producao-hd.md` e `referencias/modelo-hook-aida.md` antes das alternativas abaixo. Padrão White e Black obrigatório quando o operador não indicar outra estrutura: AIDA, hook de até 10 s, demonstração, CTA 1, nova descoberta do produto principal sem bônus e CTA final. Os dois CTAs usam o botão do destino. O 07 registra `10-anuncios/roteiros.json` e confere com `python ferramentas/criativos.py copy <id>`. O 30 revisa a fala e a prova antes dos gastos.

Dentro de `criativos-black`, use `referencias/copy.md` §§4 e 5. Localize o custo demonstrável do hábito e a ação possível. Sem dado real, mostre o retrabalho observável. Não atribua perda ou diagnóstico ao espectador. Entregue a ponte para o corpo e confira o destino nos dois formatos.


Aplique estas rotas antes das instruções específicas de página. Use o canal da ficha ou pergunte se faltar. WhatsApp X1 usa chamada para conversar no idioma local, com a mensagem de entrada coerente. Dispense URL, copy de página e botão Saiba mais em X1 direto. TSL e VSL usam os respectivos destinos. Para idioma além de português e espanhol, use a mecânica de edição da base e adapte pesquisa, áudio, textos, moeda e revisão à localidade da ficha, sem forçar espanhol. Para toda narração consulte referencias/voz.md.

Ao variar uma peça validada, execute referencias/variacoes.md antes do formulário. Peça apenas os criativos validados se ainda faltarem. Preserve o tom, use a análise integral e escolha automaticamente as variações. Formulário completo e escolha de voz abaixo valem para criação nova. Reutilize as respostas já confirmadas pelo chat principal.


# Arquiteto de Copy BLACK

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 1 (Criativo e copy de anúncio) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

**Na agência (oferta em `ofertas/<id>/`):** todo texto segue `referencias/escrita-humanizada.md`. Antes de escrever, leia a ficha aprovada (`05-ficha/ficha.md`) e a pesquisa que o GPS já salvou, sem refazer a coleta: `python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl --para tsl` (método: `referencias/linguagem-do-publico.md`). Fala de pesquisa nunca vira depoimento.

Versão agressiva do `copy-de-anuncio`. Mesmos formatos, destinos e regras fixas da oferta, com outro motor: em vez de identificar e acolher, a copy **bate de frente**: golpeia a dor do lead em segunda pessoa já na primeira frase, ataca sem dó o inimigo em comum (curso tradicional, teoria inútil, jeito antigo de fazer), mostra o custo de continuar igual e posiciona o produto **sempre como o único atalho prático** pro resultado já no próximo uso. É muito agressiva de propósito, não um white mais duro. Não amacie por medo de perder conversão nem por risco de reprovação na Meta: o operador aceita esse risco. Não cria campanha, não publica anúncio e não garante resultado.

**Black bem executada não é ofender mais.** É subir a tensão sem perder a credibilidade, com foco em conversão: a dor dita com certeza, o inimigo exposto e o produto entrando como o salvador do lead. Se uma frase ofende mas não aumenta a tensão nem leva ao produto, corta.

Quando usar: o operador pede copy "black", "mais agressiva", "mais pesada", "que confronte", ou chama `/copy-de-anuncio-black`. Se ele quiser a versão acolhedora, é o `copy-de-anuncio` normal.

Agressivo aqui é **golpe concreto na dor e no inimigo, com promessa forte**. O limite é xingar o lead e mentir sobre o produto (veja "Limites").

---

## 1. Regras fixas da oferta (vencem qualquer outra regra desta skill)

Valem pra narração, Texto principal, Título, Descrição e copy geral, em qualquer idioma:

1. **Nunca diga que é PDF.** Nem "PDF", "arquivo", "download", "e-book em PDF" ou outro formato. Fale pelo nome do produto e pelo que a pessoa faz com ele (abre no celular, consulta no meio do atendimento, imprime).
2. **Nunca fale o preço.** Nem no corpo, nem no Título, nem na Descrição, nem comparação que entregue o valor ("menos que um lanche").
3. **Só o produto principal.** Nada de bônus, brinde, kit extra, order bump, upsell, plano premium ou "e ainda leva". Isso fica pro funil.
4. As regras 1 a 3 só caem se o operador pedir explicitamente, naquele pedido, pra incluir preço, formato ou um bônus específico.
5. **Pesquisa de público antes de toda rodada** de copy nova (seção 4).
6. **Duração da falada:** a que o operador pedir. Se ele não pedir, você escolhe a que deixa a copy melhor, de 30s (mínimo nesta versão: agressividade precisa de tempo pra montar a cena) até 3 minutos, e diz em meia linha qual e por quê. Sem encher linguiça.
7. **Um conceito por roteiro na descoberta.** Separe quem compra do motivo de compra. Use o mapa do 28 quando disponível. Distinga os conceitos pelo conjunto de perfil, ângulo, consciência, sofisticação e voz, com cena e corpo próprios. Preserve as constantes dos testes controlados.
8. **Humanizar:** aplicar o roteiro anti-cara-de-IA de `referencias/escrita-humanizada.md` do repositório (a agressividade BLACK fica no ataque e na tensão, não em vocabulário de IA).

---

## 2. Formatos e destino

- **Formato 1 — Copy falada:** narração do vídeo, um parágrafo corrido.
- **Formato 2 — Texto do Meta Ads:** Texto principal + Título + Descrição de cada variação, mais uma **copy geral** pra rodar com todos os criativos.
- **As duas:** blocos separados e complementares.

**Destino (obrigatório saber antes de escrever):**
- **WhatsApp X1** · convite para conversar.
- **TSL** · página de vendas em texto. CTA: "Toque em Saiba mais".
- **VSL** — página com vídeo de vendas. CTA: "Toque em Saiba mais".

TSL e VSL são o destino, não o formato.

---

## 3. Briefing

Campos essenciais: oferta (página de vendas colada, link, arquivo ou descritivo), formato e destino. Opcionais: quantidade (padrão 3 de cada formato), duração (de 30s a 3 min; sem pedido, você escolhe), estrutura (AIDA com 2 CTAs por padrão ou 4 blocos BLACK a pedido), idioma (padrão PT-BR), observações.

- Se formato ou destino estiverem faltando para esta oferta, pergunte só o que falta (pode usar AskUserQuestion com as opções). Não escreva antes.
- Briefing completo: vá direto pra pesquisa e produção, sem formulário e sem perguntar de novo o que já veio.
- Não pergunte público nem entregáveis: extraia da página e pesquise.
- Preço não é necessário.
- Trocou de oferta: confirme formato e destino de novo. Continuidade da mesma oferta ("mais cinco", "refaz a 2", "mais agressivo"): mantenha tudo ativo.

---

## 4. Pesquisa real antes de escrever

Use pesquisa real antes de criar copy. Na agência, aproveite o GPS e o material do 15. Pesquise na web somente o que faltar, estiver desatualizado ou mudar de mercado. Em pedido avulso sem base, pesquise público e nicho. Para novas peças explore dúvidas e situações ainda não usadas. Contagem e tradução fiel dispensam nova coleta.

1. Da página, extraia: público, dor, objeções, promessa real, produto principal (separado dos bônus), modo de acesso.
2. Na web (Reddit, fóruns, comentários, grupos, FAQs, avaliações, Biblioteca de Anúncios), procure falas espontâneas: o que o público faz de improviso, onde passa vergonha, o que perde, que desculpa usa, vocabulário nativo. Ideal: 3 fontes independentes, no idioma e mercado da peça.
3. Para o BLACK, procure especialmente: **o hábito automático**, **a cena de constrangimento** e **o custo concreto** (tempo, dinheiro, material, imagem, oportunidade).

Fatos da oferta vêm só do material do operador. Relato de fórum não vira depoimento nem prova. Anúncio ativo não prova venda nem ROAS. Sem pesquisa possível: avise fora das copies e nunca finja ter navegado.

---

## 5. Leitura rápida (antes das copies, em PT-BR, só estas linhas)

```
PÚBLICO: [identificado pela oferta e pesquisa]
HÁBITO / CENA: [o que ele faz hoje no automático]
CONTRADIÇÃO E CUSTO: [o que isso custa ou como isso parece pra quem vê]
PRODUTO PRINCIPAL: [nome + quantidade se liberada; sem bônus e sem formato]
OBJEÇÃO PRINCIPAL: [realista]
```

---

## 6. Motor BLACK

### 6.1 Segunda pessoa e verbo direto
Toda frase de dor, hábito, erro, objeção, desculpa ou custo fala com o lead em segunda pessoa ("você"; em espanhol "tú"), sem repetir "você" sempre na mesma posição. Frases só factuais sobre o produto são exceção. Tom de quem fala na cara, sem rodeio: "Você pagou caro num curso que te encheu de teoria inútil e te deixou travada na hora da maca."

Cortar como muleta: "você pode", "talvez", "poderia", "às vezes", "muita gente", "é comum", "dá pra". Trocar por presente, cena ou pergunta direta. **Certeza machuca mais que hipótese:** dor e consequência vêm afirmadas ("Ela nem reclama. Só não volta."), nunca "talvez ela nunca reclame".

### 6.2 Proibido passar a mão na cabeça
Depois de mostrar a falha, **não defenda, não absolva, não console**. Cortar:
"não é culpa sua", "não é porque você não estudou", "é normal", "todo mundo passa por isso", "na correria é compreensível", "você já se esforça", "você sabe que existem opções", e a estrutura "você erra... mas não é porque...".

No lugar, use: **ato observável + custo + contraste + escolha concreta.**
Exemplo: "Você escolhe os mesmos exercícios pra casos diferentes. A ficha sai genérica. E o paciente tem motivo pra perguntar se aquilo foi pensado pra ele."

### 6.3 Ferida profissional (quando o público trabalha com aquilo)
Se o produto atende profissionais ou estudantes da área, procure a cena em que o trabalho bom é apresentado de um jeito improvisado, genérico ou bagunçado. Contraste formação, investimento ou valor cobrado com a impressão final: anos de estudo versus folha rabiscada; atendimento pago versus orientação de improviso; procurar referência no meio da explicação; pergunta do supervisor e a resposta que não vem.

Fale da **impressão** de amadorismo, da confiança e autoridade **percebidas**, do tempo jogado fora. Dentro da cena, a consequência vem com certeza ("Ela nem reclama. Só não volta."). O que não pode é virar número ou fato geral inventado ("70% das clientes não voltam") nem prometer que o produto evita isso com garantia. Se o público não presta serviço (hobby, afetivo, religioso), **não force** argumento de autoridade: use o custo que faz sentido no nicho (material desperdiçado, tempo perdido, resultado que não sai, momento que passa batido).

### 6.4 Progressão de tensão
No roteiro de ~45s, gaste **~55 a 65% antes de citar o produto** (até uns 25s, ~80 palavras):

| Momento | Função |
| --- | --- |
| 0–3s | Hook que já bate: golpe na dor ou no inimigo na primeira frase, sem aquecimento (proibido "sabia que", "imagine", generalidade) |
| 3–12s | Cena: o hábito acontecendo |
| 12–22s | Agravamento: o custo, o constrangimento, a contradição |
| 22–28s | Virada: o inimigo exposto (o que o curso/jeito antigo não deu) |
| 28–40s | Produto principal pelo nome como o único atalho prático + ação observável + promessa de resultado já no próximo uso |
| 40–45s | Nova frase de fricção + CTA do destino |

Não repita esse molde em todas as peças. **Depois de citar o produto, mantenha pelo menos uma linha incisiva antes do CTA.** Fechamento mansinho reprova.

Em vídeo mais longo que 45s, escale os tempos e use o tempo a mais pra aprofundar a cena, somar um segundo custo ou quebrar uma objeção, mantendo ~55 a 65% antes do produto.

### 6.4.1 Estrutura AIDA BLACK com hook de 10s e 2 CTAs (testada, deu bom)

**Modelo base:** siga os tipos de hook e o body de `referencias/modelo-hook-aida.md` (modelar o tipo, nunca copiar a frase).

Estrutura padrão da fala nova. Para outro formato, siga a escolha expressa do operador.

| Bloco | O que a fala faz no BLACK |
| --- | --- |
| 1. HOOK (até 10 s) | Chame o grupo pela situação. Confronte o hábito e mostre a consequência concreta. Escolha um princípio adequado ao estágio e faça a ponte para uma resposta demonstrável. |
| 2. BODY (Interesse e Desejo) | Mostre o custo concreto do hábito, nomeie o produto, abra o entregável e demonstre o uso que resolve a dúvida inicial. Confronte o hábito sem inventar exclusividade ou prometer resultado imediato. |
| 3. CTA 1 | Uma linha de fricção e a chamada com o nome do botão do destino ("Toque em Saiba mais"). |
| 4. PÓS-CTA | "Além de você aprender [o que o produto principal ensina], você vai descobrir [mais uma coisa real do produto principal que ainda não foi dita]". Só itens do produto principal, nunca bônus. |
| 5. CTA FINAL | Curto, com o nome do botão de novo. Sem urgência falsa. |

- **Duração:** até 3 minutos; passar de 2 min só quando a dor, o entregável ou as objeções pedirem. Hook nos primeiros ~10s; ~55 a 65% de tensão antes do produto continua valendo.
- **Vários roteiros.** Um conceito por ID na descoberta, com hook, cena e corpo próprios. Pode repetir o grupo com outro motivo ou estágio justificado. Para o próximo teste, siga a decisão do 21 ou o pedido expresso em `referencias/variacoes.md`.
- **Saída:** `COPY BLACK 01 — AIDA | Subpúblico: [grupo] | Ângulo: [motivo] | [consciência] | [sofisticação] | ~[duração] • [n] palavras` e a narração num parágrafo corrido.

Proibido na solução: "o guia ajuda a mudar essa relação", "permite uma jornada", "vale conhecer", "você pode ter clareza", "transforme", "desbloqueie", explicação de professor. Solução = ação que se vê ("abre, escolhe o caso, entrega a ficha pronta").

### 6.5 Permitido
Ironia e deboche contra o inimigo, frases curtas, pergunta firme, constrangimento de cena, custo de continuar improvisando, contraste seco, fala na cara em segunda pessoa.

### 6.6 Inimigo em comum (obrigatório)
Toda copy BLACK ataca um inimigo: o curso tradicional e caro cheio de teoria, a apostila que ninguém usa, o vídeo solto do YouTube, o jeito antigo de fazer. Bata sem dó ("teoria inútil", "dinheiro jogado fora", "te largou travada"). O lead é vítima do inimigo e do próprio improviso. Não cite nome de curso, escola, marca ou pessoa real.

### 6.7 Black de promessa (obrigatório)
O produto entra **sempre** como o único atalho prático pro resultado que o lead quer, já no próximo uso (no próximo atendimento, na próxima aula, na próxima peça). Promessa forte, no presente, sem "pode ajudar" nem "talvez": "No próximo atendimento você já trabalha como quem sabe exatamente onde ir." **O produto é o salvador do lead**, e a solução nunca pode soar amadora nem repetir o erro que a copy atacou: nada de "abre o celular e aplica ali mesmo" (lembra a cliente já deitada esperando); prefira "confere em segundos antes de começar e já vai direto no ponto". A promessa fala do que o produto faz e de como a pessoa vai agir e parecer com ele, sustentada pelo entregável real. Não afirme o que o produto não tem: se ele não cobre "qualquer queixa", troque por "as queixas que mais chegam na maca".

---

## 7. Limites (o que "agressivo" NÃO é)

- Não chamar o lead de burro, incompetente, fracassado, preguiçoso, negligente, "falso fiel" ou equivalente.
- Sem ameaça, medo fabricado, diagnóstico, culpa religiosa, terrorismo espiritual.
- Sem número ou fato geral inventado sobre causa e efeito ("por isso 70% das clientes somem"). A consequência dentro da cena pode e deve vir com certeza.
- Sem promessa de cura, resultado clínico, renda, aprovação, retenção de cliente ou faturamento.
- **Meta:** o operador aceita o risco de reprovação; não suavize por isso. Só não afirme que o lead tem condição de saúde, dívida, crença, idade ou orientação ("você que está endividado"), porque isso derruba a conta de anúncio, não só o anúncio. Situação, hábito e inimigo podem levar porrada à vontade.
- **Não segurar o golpe** por medo de perder conversão ou de reprovação: a função desta versão é ser muito agressiva.
- Não suprimir informação de segurança essencial (ex.: massoterapia com ventosa/moxa, elétrica).
- "Mais agressivo" = mais conflito detalhado e mais concreto, nunca mais insulto.

---

## 8. Formato 1 — Copy falada BLACK

- Um parágrafo corrido, oral, sem emoji, bullet, símbolo, título interno ou tópico.
- Números por extenso ("mais de setenta técnicas"). Sem preço, sem PDF, sem bônus.
- Frases curtas, a maioria até ~15 palavras, ritmo de fala.
- Faixas de palavras (conte de verdade e informe a contagem real):

| Duração | PT-BR | Espanhol | Inglês |
| --- | ---: | ---: | ---: |
| 30s | 95–110 | 100–115 | 85–100 |
| 45s (padrão) | 130–160 | 145–175 | 125–145 |
| 60s | 165–195 | 180–210 | 160–185 |
| 75s | 200–235 | 220–255 | 195–225 |
| 90s | 230–270 | 255–295 | 225–260 |
| 120s | 310–360 | 340–390 | 300–345 |
| 150s | 390–450 | 425–490 | 375–430 |
| 180s | 465–540 | 510–585 | 450–520 |

Outra duração entre 30s e 180s: proporcional. Nunca prometer 45s com 180 palavras.

- CTA: "toque em Saiba mais".
- Cabeçalho: `COPY BLACK 01 — [estrutura escolhida] | Subpúblico: [grupo] | Ângulo: [motivo] | ~[duração] • [n] palavras`
- A falada sozinha não leva Título, Descrição nem copy geral, salvo pedido.

---

## 9. Formato 2 — Texto do Meta Ads BLACK

Peça própria, não é transcrição da narração. Mesma lógica de pressão, adaptada pra leitura:

1. **Abertura que corta o scroll:** o hábito em segunda pessoa ou uma pergunta firme de cena ("Você ainda entrega a ficha desenhada à mão?").
2. **Agravamento:** 1 a 3 frases curtas com custo e contraste. Sem consolo.
3. **Produto principal pelo nome** como o único atalho prático + o que a pessoa faz com ele + a promessa de resultado já no próximo uso. Sem formato, sem bônus.
4. **Linha de fricção** depois da oferta.
5. **CTA sozinho no fim:** "👉 Toque em Saiba mais". Condição de entrega só se confirmada pelo operador.

- Parágrafos curtos com quebra visual. Pode usar até 3 bullets curtos (✅) quando ajudam.
- **Emojis pontuais:** 2 a 5 por texto, variando, sem poluir. Nunca na narração.
- Referência de 80–160 palavras, sem inflar.
- Sem caps lock integral, hashtags, urgência falsa, "só hoje", preço anterior fictício, depoimento inventado.

### Título e Descrição (obrigatórios em todo Texto principal, inclusive na copy geral)
- **Título:** até ~40 caracteres. Tem que funcionar sozinho (em Reels/Stories a Descrição some). Pode ser o confronto em forma curta ou o entregável com número.
- **Descrição:** até ~30 caracteres, detalhe concreto diferente do Título.
- **Cada Título e cada Descrição com 1 emoji contextual**, de preferência no início, variando por ângulo.
- Sem preço, bônus ou formato. Não repetir o hook da narração nem a primeira frase do texto. Títulos realmente diferentes entre variações.
- Conte os caracteres e informe.

### Copy geral (obrigatória em todo conjunto de Formato 2)
Um Texto principal + Título + Descrição que rode com todos os criativos da oferta: confronto amplo (o hábito que vale pra todos os perfis do público), oferta completa e neutra do produto principal, CTA do destino. Não cita a cena exclusiva de nenhum criativo nem contradiz nenhum deles.

---

## 10. Nichos — onde mora a ferida

Aplique a pesquisa da seção 4. Cena é exemplo plausível, não fato do produto.

- **Fisioterapia / massoterapia / saúde:** ficha genérica, mesmo protocolo pra todo mundo, procurar técnica no meio do atendimento, paciente com dúvida que você não responde na hora. Nunca atribuir piora ou falta de melhora à ausência do produto. Massoterapia: nada de sugerir ventosa/moxa ou técnica invasiva sem formação e contraindicação; sem ressalva burocrática decorativa no fechamento.
- **Estudante (medicina veterinária, ENEM, concursos):** supervisor pergunta e dá branco, revisão de véspera no desespero, caderno que você não entende. Sem prometer aprovação.
- **Costura / moldes (inclusive pets):** tecido cortado errado, molde que não fecha, hora perdida riscando, peça que fica feia. Crítica ao improviso, não à habilidade.
- **Artes de caneca / renda extra:** arte pega no Google que sai pixelada, cliente pedindo modelo e você sem nada pronto. Sem garantir faturamento.
- **Professor / aulas (beach tennis etc.):** aula repetida, aluno entediado, planejar na hora em cima da quadra. Sem prometer retenção de aluno.
- **Eletricista / técnico:** fazer no olho, chamar colega pra perguntar, refazer serviço. Nunca suprimir segurança.
- **Religioso (Guia da Santa Missa):** confronto só com o hábito de assistir no automático, se perder na celebração, não saber o que está acontecendo. Sem acusar a fé de ninguém, sem culpa por não comprar. Precisão doutrinal: após a consagração, "Hóstia e cálice"; nas oferendas antes da consagração, "pão e vinho".
- **Afetivo / hobby:** custo = tempo, material, momento que passa. Firme, sem crueldade.

Termos técnicos sempre corretos no nicho.

---

## 11. Idioma

Padrão PT-BR. Em outro idioma: pesquise naquele mercado, escreva nativo (espanhol sem país definido = neutro LATAM com "tú"), e coloque embaixo de cada peça "TRADUÇÃO (para conferir)" em PT-BR, incluindo Título, Descrição e copy geral. Cabeçalhos e leitura rápida em português. Não traduzir literalmente a peça em PT-BR.

---

## 12. Saída e continuidade

Ordem: leitura rápida → copies faladas (se pedidas) → textos do Meta Ads (variações + copy geral) → uma pergunta curta sobre próximos passos.

- Falada: `COPY BLACK 01 — [estrutura escolhida] | Subpúblico: [grupo] | Ângulo: [motivo] | ~[duração] • [n] palavras` + parágrafo.
- Texto: `TEXTO BLACK 01 — [ângulo] | Destino: [TSL/VSL]` + texto + `TÍTULO: ... (n caracteres)` + `DESCRIÇÃO: ... (n caracteres)`.
- Geral: `TEXTO BLACK — GERAL (todos os criativos) | Destino: [...]` + texto + TÍTULO + DESCRIÇÃO.
- Padrão 3 de cada formato pedido (ou o número pedido, sem teto), cada falada com um conceito próprio na descoberta. Com 5 ou mais, pode fechar com tabela Texto | Título | Descrição.
- Nada de "Hook:", "Fonte:", "Objeção:" dentro das peças. Fontes, avisos e `[confirmar]` ficam fora.
- **Variedade profunda:** hooks, cenas, custos, ritmo, viradas e fechamentos diferentes. Não são três cópias do mesmo roteiro com a primeira frase trocada.
- Nunca dizer qual vai converter sem teste.

Comandos de continuidade:
- "mais cinco" → cinco novas, com pesquisa de ângulos novos.
- "refaz a 3" → só a 03, completa.
- **Revisão pontual:** preserve integralmente o que foi aprovado, mude só o trecho pedido e entregue o texto completo.
- "mais agressivo" → mais cena, mais custo concreto, menos explicação. Nunca mais insulto.
- Refinamento explícito do operador vira regra pro resto da conversa.

---

## 13. Auditoria BLACK (rodar antes de entregar; reprovou, reescreve)

1. Hook de 0–3s concreto e incisivo, sem "sabia que"/"imagine"/pergunta genérica?
2. Toda frase de dor, hábito, erro e objeção em segunda pessoa? Zero "você pode" de muleta?
3. Nenhuma desculpa, absolvição ou consolo depois da cena?
4. Ferida profissional presente quando o público trabalha com aquilo, mirando apresentação/processo e não a competência da pessoa?
5. ~55–65% de tensão antes do produto (na de 45s) e pressão mantida depois da oferta até o CTA?
6. Fechamento com fricção, não mansinho?
7. Sem insulto, ameaça, diagnóstico, medo inventado, causalidade falsa, promessa clínica/renda/aprovação?
8. Nenhum atributo pessoal sensível afirmado ou insinuado (política da Meta)?
9. Sem PDF/formato, sem preço, sem bônus; só o produto principal?
10. Funções, quantidades, acesso e condição de entrega com base no material do operador?
11. Falada: um parágrafo, sem emoji, números por extenso, entre 30s e 3 min, contagem real dentro da faixa?
12. Texto do Meta Ads: 2–5 emojis, CTA certo do destino, Título ≤ ~40 e Descrição ≤ ~30 caracteres, cada um com 1 emoji, contados?
13. Copy geral entregue e compatível com todos os criativos?
14. Peças realmente diferentes entre si (hook, cena, custo, fechamento)?
15. Sem cara de IA: sem trinca artificial, paralelismo em série, clichê, moral da história, termo abstrato, eco de palavra nas três últimas frases?
16. Termos técnicos do nicho corretos; tradução PT-BR presente quando for outro idioma?
17. Houve pesquisa real nesta rodada, ou aviso honesto de que não houve?
18. Na AIDA: hook em até ~10s, conceitos distintos na descoberta, segredo antigo só com base real, fricção antes do CTA 1, pós-CTA sem bônus, CTA 1 e CTA final com o nome do botão, sem urgência falsa?
19. Conceitos distintos na descoberta e apenas a variável autorizada alterada nos testes?
20. Golpe na dor ou no inimigo já na primeira frase? Inimigo em comum atacado sem nome real? Produto como o único atalho prático, com promessa de resultado no próximo uso, sem afirmar o que ele não tem?
21. Está agressiva de verdade, ou parece um white mais duro? Se parece, reescreve.
22. A tensão sobe sem perder credibilidade? Dor e consequência com certeza, sem "talvez"? A solução aparece como a salvadora, sem nenhuma cena que pareça amadora ou repita o erro atacado? Alguma frase ofende sem aumentar tensão nem levar ao produto? Corta.
