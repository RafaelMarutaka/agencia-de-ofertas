## Variação de criativo validado (workflow de ads validados)

Ao variar uma peça validada, execute referencias/variacoes.md antes do formulário. Peça apenas os criativos validados se ainda faltarem. Preserve o tom, use a análise integral e escolha automaticamente as variações. Formulário completo e escolha de voz abaixo valem para criação nova. Reutilize as respostas já confirmadas pelo CEO.

**Antes de variar, desmonte o vencedor.** Assista o vídeo (ou o mp4 que ele mandar) e anote: a copy do gancho e onde ele termina, o visual do gancho (cena, enquadramento, card), o avatar (quem aparece, aparência, cenário), o formato, o body, o CTA e o conceito visual. Mostre isso em poucas linhas junto com o plano das variações, na mesma aprovação. Isso é o que fica igual.

**Regra de todos os tipos:** cada variação mexe só no que o tipo manda mexer. Todo o resto continua idêntico ao vencedor (mesmo áudio recortado do mp3 dele, mesmo body, mesmo CTA, mesmo conceito visual), pra que o resultado do teste diga o que funcionou.

**Nomenclatura:** C = criativo (o body), H = hook. C1H1 é o criativo 1 com o hook 1. Use isso no nome do arquivo, com o tipo depois: `<produto>-C1H4-hookvisual_stories-reels_1080x1920.mp4`. Tipos: `hookvisual`, `avatar`, `hookcopy`, `formato`, `empilhado`. No empilhado use `+` no lugar de `&` (ex.: `C1H1+H2`), porque `&` quebra nome de arquivo.

### 1. Variação de hook visual (3 a 5 versões)

Mesma copy do gancho, só cinematografia nova.
- O áudio do gancho é o original, recortado do mp3 do vencedor. Nada de voz nova e o Arquiteto não entra.
- Body, CTA e plano visual do body ficam iguais. Muda só o plano do gancho (as cenas até o fim da 1ª frase).
- **Mesmo tema, outras cenas:** validou "receita com café" → café com canela (mão fazendo, close), café gelado (copo bonito, preparo rápido), café no liquidificador, café "shot" em 3 segundos. Validou "mulher com sobrepeso" → tentando fechar a calça, no espelho segurando a barriga, na balança, olhando uma foto dela.
- **Outro tema que ainda casa com a fala:** transformação (antes/depois, roupa larga, fita métrica), barriga inchada (close com a mão apertando).
- Cada cena nova tem que bater com a palavra falada naquele momento. Se a fala diz "café", tem café na tela.
- Fundos na ordem da seção "Fundos dos criativos": material próprio ou licenciado primeiro, IA somente se faltar cena, com a estimativa de créditos mostrada antes de gerar.

### 2. Avatar (2 a 3 versões)

Mesma copy, troca quem aparece ou onde aparece.
- **Outra pessoa do mesmo perfil:** validou mulher com sobrepeso → outra mulher com sobrepeso; validou homem mais velho → outro homem mais velho.
- **Mesma pessoa, outro cenário:** validou no carro → na cama, na cozinha ou no trabalho.
- **Outro traço físico:** validou mulher loira → mulher morena; validou homem negro → homem branco.
- Uma troca por variação (pessoa, cenário ou traço). Se trocar duas coisas no mesmo vídeo, o teste não diz qual delas mexeu no resultado.
- Narração em off: a voz e o áudio ficam os do vencedor. Pessoa falando pra câmera (UGC): o novo avatar fala o mesmo texto, palavra por palavra.
- Material: clipes autorizados com o novo avatar, cenas do Google Flow com uma descrição fixa do personagem (como no "Criativo de IA"), ou vídeo que ele gravar. Avatar de IA falando com boca sincronizada depende do Higgsfield, que está parado sem créditos. Se o vencedor é UGC falado, avise numa linha e peça o material, ou proponha trocar o avatar só nas cenas de apoio.

### 3. Variação de copy do hook (3 a 5 versões)

Ganchos novos pra falar com micro-públicos diferentes dentro do mesmo público. Muda o ângulo, o ponto de vista ou a situação do gancho. O core fica: mesma promessa, mesmo mecanismo, mesmo tema central do anúncio.
- **Eixos pra variar (um por gancho):** POV (quem fala: a própria pessoa em relato, o parceiro, a amiga, o expert), situação (a cena em que a dor aparece), gatilho emocional (vergonha, ciúme, medo de perder, frustração, raiva de "já ter tentado tudo") e subsegmento (pós-parto, 40+, recém-separado, falha ocasional ou constante etc.). Os eixos reais saem da pesquisa do Arquiteto no país do mercado (passo 0.5), não desta lista. Ganchos em espanhol do país, com a tradução PT-BR embaixo.
- Exemplo de emagrecimento (em português só pra ilustrar), hook base "Você faz dieta, corta tudo… e mesmo assim a barriga não vai embora?": pós-parto com corpo travado, efeito sanfona depois de tentar de tudo, a calça "do seu tamanho" que não passa, compulsão à noite, barriga que grudou depois dos 40. Todas levam pro mesmo mecanismo do body.
- A produção segue as regras abaixo, que valem pra qualquer teste de gancho com o body vencedor.

Quando ele disser que um criativo ganhou e quer testar ganchos (ou levar o vencedor pra outro destino, como da TSL pra VSL), mantenha o body igual de verdade, pra só o gancho mudar no teste.
- **Copy:** só os ganchos novos, pelo Arquiteto e com pesquisa nova no país, um ângulo ou micro público por gancho, cada um terminando de um jeito que leve à primeira frase do body. O CTA muda só se o destino mudou (botão no idioma do país). O pós-CTA fica o original.
- **Voz:** a mesma do vencedor (ache o voice_id pelo nome no `creative_list_voices`). Gere numa TTS só todos os ganchos e as frases novas de CTA, um parágrafo por linha. Baixe uma vez, transcreva e corte cada trecho pelo alinhamento das palavras, no ponto mais silencioso entre frases.
- **Narração de cada variação:** gancho novo + o áudio original do body vencedor (recortado do mp3 dele) + CTA novo + o pós-CTA original. Pausas de 0,15 a 0,45s, ganho do áudio novo igualado ao original e fade de 8 ms nas emendas. Os tempos das palavras saem por deslocamento, sem transcrever de novo.
- **Visual:** o plano do body vencedor fica igual (cenas, selos, celular). Muda o plano do gancho e o texto do CTA. Mesmo conceito visual do vencedor pra emenda não aparecer; varie só o estilo do card do gancho entre as variações.
- **Nome do arquivo:** marque o teste pela nomenclatura C/H (ex.: `<produto>-C1H3-hookcopy_stories-reels_1080x1920.mp4`; pra outro destino, `<produto>-wpp-C1H3-hookcopy_stories-reels_1080x1920.mp4`).

### 4. Formato (3 hooks pra 1 body)

A mesma mensagem do vencedor num formato novo, com a copy adaptada ao formato pelo Arquiteto, em espanhol do país do passo 0.5. Começa com 3 hooks pra 1 body (3 vídeos). O body do formato novo é gravado uma vez e os 3 hooks entram na frente dele, com a mesma montagem do teste de gancho acima.
- **Formatos:** UGC; expert falando com autoridade; podcast; headline + cinematografia; TED talk; caixa de perguntas; mitos x fatos; react; só cinematografia; ad feio; back and forth (perguntas e respostas feitas pela mesma pessoa do UGC).
- O core continua o do vencedor (dor, promessa, mecanismo, oferta). O Arquiteto reescreve só o que o formato pede: em mitos x fatos, a dor vira mitos derrubados; na caixa de perguntas, a objeção vira a pergunta; no podcast e no back and forth, a fala vira diálogo.
- Ele escolhe o formato. Se não escolher, sugira 2 ou 3 que combinem com a oferta, em meia linha cada, e diga por quê.
Confira saldo e custo atual da ferramenta selecionada. Preserve música aprovada, área segura e ângulos por público. Para mídia paga, 720p, até 15 segundos por cena, modelo caro só para UGC, estimativa e aceite prévios.
- **Ad feio:** de propósito com cara de amador (texto simples, print, celular na mão, pouco efeito). Aqui a regra de variedade de efeitos (4.0) dá lugar ao visual cru, mas área segura, legenda e nada inventado continuam valendo.
- Nome: `<produto>-C2H1-formato-<nome-do-formato>_stories-reels_1080x1920.mp4`.

### 5. Empilhamento (2 a 5 hooks)

Hooks vencedores juntos no mesmo anúncio, um atrás do outro, antes do body. Mínimo 2, máximo 5.
- **Mesmo criativo:** validou C1H1 e C1H2 → faz o C1H1+H2.
- **Criativos diferentes:** validou C1H1 e C2H3 → faz o C1H1+H3 (body do C1) e o C2H3+H1 (body do C2). O primeiro hook é o do criativo dono do body.
- Montagem: recorte o áudio e o plano visual de cada hook dos vencedores (mp3 e mp4 dele) e emende como no teste de gancho (pausas de 0,15 a 0,45 s, ganho igualado, fade de 8 ms). Os tempos das palavras saem por deslocamento.
- Confira se o último hook leva bem à primeira frase do body. Se a passagem ficar truncada, uma frase-ponte curta pelo Arquiteto, na mesma voz, e diga isso na entrega.
- Hooks de criativos com visual diferente: legenda e card do gancho no estilo do criativo dono do body, pra parecer um vídeo só.
- Empilhar deixa o vídeo mais longo. Diga a duração nova na entrega.

**Entrega das variações:** por arquivo, o código C/H, o tipo, o que mudou e o que ficou igual ao vencedor. Revisão quadro a quadro e área segura valem pra todas.

**Na dúvida:** o pedido explícito vence ("legenda", "edita", "coloca efeitos" com vídeo pronto = só editar; "faz os criativos", "monta", "escolhe os melhores" com clipes = montar do zero). Sem pedido claro, olhe o material: vídeo com narração do começo ao fim = pronto; vários clipes curtos sem fala + entregável = montar do zero. Se ainda não der pra saber, pergunte numa frase. Vídeo pronto + clipes extras = só editar, usando os extras só se ele pedir pra trocar alguma cena.
