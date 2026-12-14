# Sinais, pontuação e descartes

## 1. O que anotar por anunciante (Biblioteca de Anúncios)

Pra cada busca: país do mercado, só anúncios ativos. Abrir os anunciantes que parecerem da faixa de ticket pedida e consultar todos os anúncios ativos da página (`view_all_page_id`) pra contar de verdade.

- Nome da página e page_id.
- Produto e oferta principal (separar de produtos irmãos do mesmo anunciante; não somar anúncios de produtos diferentes na mesma conta).
- Nº de anúncios ativos do mesmo produto, e quantos repetem o mesmo criativo ou a mesma página de destino (duplicação = sinal de escala).
- Data de início do anúncio ativo mais antigo daquele produto e dias no ar. Avisar que a busca traz os mais recentes, então "dias no ar" é mínimo e pode ser maior.
- Variações: quantos textos, ganchos e formatos diferentes pro mesmo produto (muitas variações = teste ativo e verba).
- Outras páginas rodando o mesmo criativo ou o mesmo domínio (páginas espelho).
- Países e moedas em que aparece (mesmo criativo em dois países = teste de mercado).
- Botão e destino ("Saiba mais", "Comprar", "Baixar"), se a página é TSL ou VSL, e o domínio da página.
- Preço, se aparece no anúncio ou na página.
- Formato do produto, nicho, público.
- Estimativa de alcance ou impressões, quando a Biblioteca mostrar (anúncio novo com menos de 100 impressões é teste, não escala).
- Link da Biblioteca da página E link do anúncio mais antigo ou mais representativo (obrigatório, ver `links-biblioteca.md`).
- Mid e high ticket: tipo de funil (VSL longa, aula gratuita, webinar, aplicação, call) e faixa de preço se aparecer.

## 2. Descartes imediatos

Valem pra qualquer faixa: marca grande; app de assinatura de software; oferta de renda ou saúde com promessa absurda; ofertas com menos de 3 dias, contagem insuficiente ou canal sem confirmação (ficam fora do ranking); produto físico; dropshipping; nicho que o operador mandou excluir.

Só no low ticket: curso caro, mentoria, infoproduto acima da faixa sem recorte possível, oferta que depende da fama de um expert.

No mid e high ticket esses quatro NÃO são descarte, são o alvo. Ali o descarte é: promessa de ganho financeiro garantido, esquema de pirâmide ou "renda passiva" sem produto, saúde com cura prometida, e oferta que só funciona pela fama de uma celebridade que o operador não tem como substituir (expert de nicho dá pra modelar com outro expert ou com a marca dele).

## 3. Sinais fora da Biblioteca

A Biblioteca mostra quem está anunciando. O orgânico mostra se o público procura o tema por conta própria. As duas coisas juntas pesam muito mais que uma só.

### TikTok, YouTube Shorts e Instagram Reels
- Montar de 6 a 12 buscas no idioma do mercado com as palavras do nicho e do formato (ex.: "nacimiento de fieltro moldes", "atlas de anatomia fisioterapia", "moldes de feltro natal").
- Pegar vídeos dos últimos 60 dias com views muito acima do tamanho do perfil. Régua da agência: views pelo menos 10 vezes o número de seguidores (perfil de 5 mil com 50 mil views já conta; 5 mil com 500 mil é forte). Anotar a razão views/seguidores.
- Vários vídeos de perfis diferentes estourando no mesmo tema = demanda orgânica. Um vídeo só pode ser sorte.
- Anotar por vídeo: link, plataforma, perfil, seguidores, views, curtidas, comentários, data, duração, gancho dos 3 primeiros segundos (traduzido), se vende algo (link na bio, "comenta EU QUERO", produto fixado).
- Perfis que vendem produto digital no orgânico com link na bio são concorrentes também: anotar produto, preço e link e procurar a página deles na Biblioteca.
- Download (só referência interna, nunca pra subir em anúncio): `yt-dlp -o "%(uploader)s-%(id)s.%(ext)s" <link>` no PC do operador, salvando na pasta da mineração. Só baixar se o operador pediu ou se a profundidade vai até a ficha.

### Comentários (YouTube, TikTok, anúncios na Biblioteca)
O sinal mais forte de procura: gente pedindo o material. Procurar comentários tipo "como consigo o molde", "vende o PDF?", "onde compro", "manda o link", "quiero los moldes", "¿cómo puedo adquirir?". Contar quantos aparecem nos 3 a 6 vídeos mais vistos do tema. Anotar até 10 frases, cada uma com o link do vídeo, traduzidas pro português no relatório (ex.: "¿cómo puedo adquirir los moldes?" vira "como eu consigo os moldes? (tradução)"). Isso alimenta a validação e, depois, o público.

### Buscas e tendências
- Google Trends (país do mercado, últimos 12 meses e últimos 5 anos): o tema sobe, desce, é sazonal? Em que mês pica? Se não abrir, "não consegui ver".
- Autocomplete do Google, do YouTube e do TikTok: o que aparece ao digitar o tema + "pdf", "moldes", "para imprimir". Cada sugestão é uma busca real de alguém.
- Marketplaces de digital (Hotmart, Kiwify, Eduzz, Etsy pra moldes, Mercado Livre pra PDF): existe produto parecido à venda, quanto custa, tem avaliações? Existir comprova oferta, não venda.

## 4. Régua de sinal de escala (vai resumida no relatório)

| Sinal | Fraco | Bom | Forte |
|---|---|---|---|
| Anúncios ativos do mesmo produto e canal | piso do canal | acima do piso até o dobro | mais do dobro |
| Duplicação do mesmo criativo ou página | não | 2 a 4 cópias | 5 ou mais, ou páginas espelho |
| Dias no ar do anúncio mais antigo ativo | menos de 7 | 7 a 29 | 30 ou mais (60+ é escala firme) |
| Variações de texto e gancho | 1 | 2 a 5 | 6 ou mais, ou vários países e moedas |
| Anunciantes diferentes no mesmo motor | 1 | 2 a 3 | 4 ou mais |
| Orgânico | nada | 1 vídeo acima da régua | vários perfis acima da régua nos últimos 60 dias |
| Pedido de material nos comentários | nenhum | alguns | repetido em vários vídeos |
| Tendência de busca | caindo | estável | subindo ou pico sazonal chegando |

Essa régua é heurística da agência, não fato do mercado. Escrever assim no relatório.

**Mid e high ticket.** Mantenha os mesmos mínimos. Observe também constância, formatos e remarketing do funil.

## 5. Nota de 0 a 10 por oferta elegível

O comando `python ferramentas/mineracao.py conferir <arquivo.json>` aplica estes pontos depois dos critérios de `referencias/mineracao.md`. A régua qualitativa acima serve para contexto. A nota é uma heurística de prioridade.

- Tempo, até 3 pontos. Some um ponto aos 7, 14 e 30 dias.
- Volume, até 3 pontos. Some um ponto ao ultrapassar o piso, outro ao dobrá-lo e outro ao triplicá-lo.
- Variedade, até 2 pontos. Some um ponto por duas ou mais variações reais e outro a partir de cinco. Duplicações não são variações.
- Demonstração verificável do produto e demanda independente, até 2 pontos. Um por fonte observada e descrita em cada categoria. Sem verificação, zero naquele item.
- Desconte um ponto por risco distinto da lista abaixo, com piso em zero. Informe a decomposição e os motivos. Nota baixa não dispensa os mínimos nem equivale a reprovação automática.

### Checagens que tiram ponto (anotar o motivo)
- Três ou mais falhas no filtro de concepção low ticket (um único desconto).
- Janela de data curta demais pra produzir e testar.
- Produção pesada pro ticket (ex.: 13 ebooks em 25 dias).
- Mercado saturado com guerra de quantidade ("+750 moldes") sem diferencial possível.
- Promessa de renda ("para crear y vender", "ganhe dinheiro") ou de saúde no motor da oferta.
- Precisa de revisão profissional (saúde, técnico, educação especializada).
- Depende de marca, personagem ou material de terceiros.

## 6. Separar sempre

Em todo achado, com rótulo:
- **Observado**: o que a skill viu na Biblioteca, na página, no vídeo.
- **Alegação do anunciante**: "+4.000 cópias vendidas", depoimentos, "mais vendido". Nunca tratar como fato.
- **Leitura**: interpretação da skill.
- **Não consegui ver**: o que ficou faltando e onde dá pra conferir.

Sinal comercial não é venda confirmada. Escrever "sinal", nunca "está vendendo X" ou "fatura Y".
