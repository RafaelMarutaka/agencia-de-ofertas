## 0. Regra de ouro: tela de entregável rolando pede edição resumida

Essa regra vale **só** quando o entregável aparece como **captura de tela rolando pra baixo** (páginas de PDF, apostila digital, lista de moldes passando na tela). Nesses trechos o produto é a estrela, então a edição fica **resumida, não removida**:
- Os elementos continuam, mas em versão compacta: uma pílula ou chips pequenos numa linha, encostados no topo, no lugar de card grande, lista longa ou contador gigante cobrindo a página.
- Um selo por vez (além da legenda). Sem slam e sem lupa grande em cima do texto da página.
- Teste final: nos snapshots desses trechos, dá pra ver a página rolando? Se não dá, compacte mais.

**Qualquer outro jeito de mostrar o entregável é edição normal**: material impresso, vídeo do produto, pessoa usando o entregável, mockup, cenas de IA. Ali vale card grande, contador, lupa, slam (se combinar), tudo.

## 0.5 País, variante e moeda

Antes de começar, defina o **mercado**. Se ele disse ("mexicano", "pra Colômbia"), use. Se não disse e não dá pra deduzir pela narração (sotaque, moeda falada, meio de pagamento), use **espanhol neutro latino** e avise na entrega. Pergunte só se for VSL ou se a narração citar preço sem moeda clara.

| Mercado | Tratamento | Moeda na tela | Número | Gíria leve (máx. 1–2 no vídeo, só se a narração já tiver esse tom) |
|---|---|---|---|---|
| Neutro (vários países) | tú / ustedes | $ (ou sem moeda) | 1,500 | nenhuma |
| México | tú | $ 130 MXN | 1,500 · $1,499.90 | checa, ahorita, padre, neta |
| Colômbia | tú (usted em público mais velho) | $ 39.900 COP | 1.500 · $39.900 | chévere, listo, parce |
| Argentina / Uruguai | **vos** (tenés, mirá, tocá) | $ 9.900 ARS | 1.500 · $9.900,50 | dale, re, posta |
| Chile | tú | $ 9.990 CLP | 1.500 | bacán, cachai |
| Peru | tú | S/ 29.90 | 1,500 · S/ 29.90 | chévere, causa |
| Equador / El Salvador / Panamá | tú | US$ 9.99 | 1,500 | nenhuma |
| Guatemala | tú (vos informal) | Q 79 | 1,500 | nenhuma |

- Formate número e moeda **à mão** com a tabela (o `Intl` do Chrome headless às vezes não agrupa 4 dígitos em espanhol).
- Meios de pagamento (OXXO/SPEI no México, Nequi/PSE na Colômbia, Mercado Pago na Argentina, Yape/Plin no Peru) **só aparecem na tela se a narração falar deles ou se o briefing disser que a oferta aceita**. Nunca invente preço, desconto, garantia ou meio de pagamento.
- Se o roteiro for de um país e a campanha de outro, avise antes de editar.

## 0.6 Resumo anti-IA em espanhol (use mesmo sem a memória)

- Corte: "sumérgete", "descubre el poder", "desbloquea", "potencia", "transforma tu vida", "en el panorama actual", "en la era digital", "en un mundo cada vez más", "crucial", "fundamental", "clave" repetido, "innovador", "revolucionario", "cautivador", "un antes y un después".
- Corte conectores empilhados: "Además", "Asimismo", "Sin embargo", "Cabe destacar que", "Es importante señalar que", "En resumen", "En conclusión". Use "y", "pero", "o sea", "entonces", "y ojo".
- Nada de "No solo X, sino también Y" / "No es X. Es Y." em sequência. Nada de trio de adjetivos.
- Frases de tamanho variado. Fala de gente: "Mira esto", "Ojo con esto", "Y ahí viene lo bueno".
- ¿ e ¡ de abertura em selos, cards e CTA. Acentos sempre certos, inclusive em MAIÚSCULAS (MÁS, CÓMO, AQUÍ, TÚ, ÚNICO).
- Nada de espanhol da Espanha (vale, guay, móvil, ordenador, vosotros, coger) e nada de falso amigo do português (propaganda, exquisito, embarazada, oficina, apellido).
- Pergunta final: "¿un mexicano/colombiano/argentino lo diría así en un anuncio?"

## 1. Materiais

No modo montar do zero, o material são os clipes, o entregável e o roteiro (ou só o produto), e a narração é você que gera: siga "Antes de tudo". Lá os clipes mudos são o normal, não precisa avisar. O resto desta seção vale pro modo só editar.

No modo só editar, o ideal é ter:

1. **Vídeo com o áudio da narração em espanhol** (.mp4/.mov). A legenda é sincronizada pela fala.
2. **Roteiro em texto**, exatamente o que é falado (com acentos e ¿¡).
3. **Texto do CTA**: vem do destino e do botão do anúncio no briefing (4.5) e do que a narração diz. Se ele mandar o texto pronto, use o dele.
4. **Briefing** completo e **mercado** (0.5), e se é **criativo** (anúncio de 15s até 3 min, com a duração que você escolher pelo que serve à copy) ou **VSL** (vídeo de vendas longo, passo 9).

Se ele mandar **só o vídeo**, não trave: a transcrição vira o roteiro e você escreve o CTA a partir do briefing (destino e botão do anúncio) e do que a narração diz, sem acrescentar promessa que ela não fez. Avise na entrega que fez isso.

Se ele pedir **pra você criar o roteiro** (criativo ou VSL), carregue a skill `copy-de-anuncio` e escreva por ela junto com o passo 10, antes de editar.

Opcionais (pergunte só se fizer sentido): nome do produto pro arquivo, selos específicos, cor de destaque diferente do dourado.

Logo de cara, meça o áudio (`ffmpeg -i raw.mp4 -af volumedetect -vn -f null -`). Se o `mean_volume` estiver perto de -91 dB, o vídeo é mudo. Avise e ofereça: (a) ele manda o roteiro e você gera a voz no ElevenLabs; (b) você escreve o roteiro pela skill `copy-de-anuncio` (com o passo 10), ele aprova e você gera a voz; (c) editar sem narração. Pra voz: `creative_list_voices` e escolha uma voz **latina** (nunca sotaque da Espanha), mexicana quando o mercado for México; diga qual escolheu.

Assim que o briefing e o material estiverem completos, mande uma frase dizendo que começou e crie a lista de tarefas (transcrição, composição, efeitos sonoros, conferência, render + mix + metadados, entrega).

## 2. Analisar o vídeo bruto

- `ffprobe` pra resolução, fps, duração e áudio.
- Contact sheet (`fps=1/2,scale=160:-1,tile=8x4`; em VSL use `fps=1/10`). Marque: onde fica rosto (selo nunca cobre rosto), **onde aparece o entregável e de que jeito** (tela rolando = regra 0; impresso, vídeo ou pessoa usando = edição normal; e, se for usar o celular no CTA, de onde vai sair o trecho, passo 4.5) e onde há fundo claro, que pede contorno forte na legenda.
- `silencedetect=n=-35dB:d=0.3` mostra os blocos de fala. `select='gt(scene,0.3)'` mostra os cortes.
- Divida a narração em **blocos de assunto** (gancho, apresentação, benefícios, entrega, CTA; em VSL, os blocos do passo 9). As viradas entre blocos são onde podem entrar transições (4.6), se o criativo usar.
- Confira se a narração está em espanhol latino do mercado certo. Se a voz tiver sotaque da Espanha ou erros de tradução (portunhol), avise antes de editar: legenda boa em cima de voz errada não salva o criativo.

## 3. Tempo de cada palavra

Confirme as ferramentas disponíveis e use os recursos autorizados da sessão.

1. Baixe o Whisper small já convertido pro faster-whisper (multilíngue, entende espanhol). Ele está publicado no npm em 4 partes. Baixe **só os tarballs, sem npm install e sem rodar script**:
   ```bash
   mkdir -p ~/whisper-pkg && cd ~/whisper-pkg
   for i in 0 1 2 3; do mkdir -p p$i; curl -sS "https://registry.npmjs.org/@skillninja/shortmovie-telop-model-p$i/-/shortmovie-telop-model-p$i-1.0.0.tgz" | tar xz -C p$i; done
   mkdir -p model && cp p0/package/{config.json,preprocessor_config.json,tokenizer.json,vocabulary.json} model/
   cat p0/package/model.bin.part0 p1/package/model.bin.part1 p2/package/model.bin.part2 p3/package/model.bin.part3 > model/model.bin
   sha256sum model/model.bin   # tem que bater com p0/package/model.sha256
   pip install --break-system-packages -q faster-whisper soundfile mutagen
   ```
   Antes, confira no registro que os pacotes só têm arquivos de dados e `scripts` vazio.
2. Passe o áudio como array. A versão do `av` instalada quebra quando abre o arquivo direto.
   ```bash
   ffmpeg -i raw.mp4 -vn -ac 1 -ar 16000 -f f32le narr16k.f32   # mono 16 kHz pra transcrição e conferência de volume
   ```
   ```python
   audio = np.fromfile('narr16k.f32', dtype=np.float32)
   model = WhisperModel('<home>/whisper-pkg/model', device='cpu', compute_type='int8')
   segs, _ = model.transcribe(audio, language='es', word_timestamps=True, beam_size=5,
                              initial_prompt='<nome do produto e 5-10 termos do nicho, em espanhol>')
   ```
   Em VSL (mais de 3 min), transcreva tudo de uma vez mesmo; o modelo aguenta. Se ficar lento, use `beam_size=3`.
3. Se esse caminho falhar, tente o ElevenLabs (`creative_transcribe_audio`, idioma espanhol). Último recurso: estimar o tempo por sílabas dentro de cada bloco de fala.

Alinhe com o roteiro, se tiver: a **grafia vem do roteiro** (tildes, ñ, ¿¡, nomes) e o **tempo vem da transcrição**. O Whisper erra acento e às vezes "aportuguesa" palavra parecida: confira cada palavra-chave. Junte números que ele quebra ("1" + ",500" → "1,500" no México; "1" + ".500" → "1.500" na Colômbia/Argentina/Chile) seguindo a tabela 0.5. Salve em `words.json`.

## 4. Composição no HyperFrames

Setup (validado):
```bash
mkdir -p ~/hf && cd ~/hf
PUPPETEER_SKIP_DOWNLOAD=1 npm i hyperframes@latest gsap@3.14.2 @fontsource/montserrat @fontsource/playfair-display
export HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_BROWSER_PATH=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
# se esse caminho não existir: find / -name chrome -path '*chrome-linux64*'
npx hyperframes telemetry disable
npx hyperframes init <nome> --example blank --non-interactive
```

Antes de compor, leia as skills que vêm no pacote: `node_modules/hyperframes/dist/skills/hyperframes/SKILL.md` e, em `references/`, os arquivos `captions.md`, `overlays.md`, `format.md`, `motion.md` e `types/vertical.md`. Siga o contrato. Não invente flag de CLI: confira no `--help`.

Regras que já deram problema:
- **GSAP local**: copie `node_modules/gsap/dist/gsap.min.js` pra `assets/` e use `<script src="assets/gsap.min.js">` no index. O CDN do template não carrega aqui.
- **Fontes**: copie os woff2 do `@fontsource` pra `assets/fonts/` e declare `@font-face` com nome próprio (ex.: `MontX`, `PlayX`) em cada arquivo de cena que usa a fonte.
- **Vídeo de fundo**: reencode pra 1080x1920 com keyframe a cada 1s (`-g 30 -keyint_min 30`, CRF 16, áudio AAC) em `assets/base.mp4`. No index, coloque o vídeo dentro de um wrapper sem tempo pra poder dar zoom: `<div id="cam" data-layout-allow-overflow><video id="base" class="clip" data-has-audio="true" playsinline ...></video></div>` (`#cam` com `transform-origin:50% 45%`). Zoom sempre no `#cam`, nunca no `<video>`.
- **fromTo repetido no mesmo elemento**: todo `tl.fromTo` depois do primeiro precisa de `immediateRender:false`. Sem isso o estado final vira o inicial (ex.: todas as palavras da legenda douradas antes da hora, selo sumido, tela inteira branca por causa do flash).
- Nada de `repeat:-1`: pulsos e quiques usam um número finito de repetições, calculado pela duração.
- Uma cena por arquivo em `compositions/` (gancho, cada selo, CTA, legendas), cada uma montada no index com `data-composition-src`. O id do host, o id da cena e a chave do timeline são iguais.
- Os elementos com tempo ficam escritos no HTML, não criados por script. Gere os arquivos com um script Python que lê o `words.json` e também grava um `sfx.json` com `[tempo, tipo]` de cada efeito sonoro (passo 5).
- Ícones em SVG inline. Emoji só do jeito de 4.0 (Noto Color Emoji ou Twemoji); emoji de sistema não renderiza no Chrome headless.
- Dois tweens no `#cam` não podem se sobrepor no tempo (o lint avisa `overlapping_gsap_tweens`).

### 4.0 Liberdade criativa (leia antes de compor)

Os valores dos passos 4.2 a 4.7 (fontes, cores, tamanhos, tipos de selo, curvas de animação) são um **ponto de partida que já funcionou**, não um molde. Cada criativo pode ter a cara dele. Seja criativo e capriche: o objetivo é parar o dedo de quem está rolando o feed e vender.

**Fixo (não muda):** formato 1080x1920; faixa segura (4.1); legenda sincronizada palavra a palavra e legível em qualquer fundo; CTA coerente com o destino e o botão do anúncio (4.5) e no ar até o fim; música de fundo de domínio público baixa por baixo da voz, aprovada por ele (passo 5); sem barra de progresso; regra 0 (tela rolando = edição compacta); no modo só editar, o vídeo original é preservado (duração, cortes, sequência e narração); texto sem cara de IA; nada inventado (preço, prova, garantia, escassez, condições de entrega ou pagamento); regras fixas da oferta (sem PDF, sem preço, sem bônus na fala nem na tela); metadados reais da exportação (passo 7).

**Opcional (nenhum efeito é obrigatório):** lavada de luz, zoom, shake, carimbo, celular no CTA, card de fechamento, contador, slam (4.7), riser e impacto (efeitos sonoros). Use só os que combinam com o produto, o público, o país e a narração.

**Livre (escolha pelo nicho, pelo tom da narração e pelas cenas):**
- **Fonte da legenda e dos selos**: qualquer fonte do `@fontsource` que fique legível grande e com contorno. Ideias: Montserrat, Anton, Bebas Neue, Archivo Black, Poppins, Oswald, Bangers, Luckiest Guy, Lilita One, Baloo 2 (infantil/pet), Playfair Display ou Cormorant (religioso, elegante). Instale com `npm i @fontsource/<nome>` e confira os acentos.
- **Estilo da legenda**: cor da palavra falada, caixa ou pílula atrás, palavra-chave com cor própria, sublinhado ou marca-texto animado, bounce, shake, palavra que cresce, uma ou duas linhas, MAIÚSCULAS ou não, posição (sempre dentro da faixa segura).
- **Paleta**: tire das cenas (cor do produto/fundo) ou do nicho (ex.: pastel pra pet e infantil, verde e dourado pra dinheiro, azul e branco pra saúde, dourado e creme pra religioso, neon pra tecnologia). O dourado é só uma opção.
- **Emojis**: pode usar em selos, cards e legenda quando combinar com o tom (sem enfiar em todo bloco). Emoji de sistema não renderiza no Chrome headless: use a fonte Noto Color Emoji (`npm i @fontsource/noto-color-emoji`, declarada no `@font-face`) ou SVG do Twemoji (`npm i @twemoji/svg`, como `<img>`).
- **Filtro e cor do vídeo**: correção de cor no `assets/base.mp4` com ffmpeg (`eq` de contraste/saturação/brilho, `curves`, `colorbalance`, `vignette`, grão leve com `noise`) ou `filter` CSS no `#cam`. Pele e produto continuam naturais.
- **Efeitos e transições**: nenhum é obrigatório, e um criativo pode ter poucos. Opções: lavada de luz, corte seco, fade, zoom punch, whip pan com blur, shake curto, glitch rápido, light leak, brilhos/partículas, máscara circular, split screen, sticker que pula, seta desenhada na hora, marca-texto passando, moldura de foto, câmera lenta num detalhe. Escolha o que serve à fala.
- **Selos e cards**: os tipos de 4.4 são exemplos. Invente outros: post-it, recibo, etiqueta de preço, notificação, checklist rabiscado, balão de conversa genérico, carimbo, régua/fita métrica, o que combinar com o produto.
- **Sons**: escolha a paleta de sons pelo conceito (suave e sem whoosh pra religioso e calmo; mais percussivo pra energia alta; só a voz e a música, sem efeitos, também vale; a música de fundo segue o passo 5). Crie tipos novos no `sfx.py` quando um efeito novo pedir e omita os que o criativo não usa.
- **Fechamento**: card de resumo, carimbo, frase final em destaque, close no produto ou só o CTA limpo (4.5). Nada disso é obrigatório.

**Como decidir:** antes de compor, escreva em 3–5 linhas o **conceito visual** do criativo (fonte, paleta, estilo da legenda, filtro, família de transição, paleta de sons, fechamento, se o celular entra e 2–3 efeitos assinatura) e siga ele do começo ao fim. Coerência dentro do vídeo, variedade entre criativos. Em variações pra teste A/B ou pra outro país, mude o conceito entre elas.

**Variedade:** não repita o mesmo kit (flash + zoom + carimbo, por exemplo) em todo vídeo. Ao fazer vários criativos, ou depois de criativos anteriores na conversa, mude pelo menos a família de transição, a paleta de sons e o fechamento entre eles. Escolha efeitos de famílias diferentes, em vez de empilhar vários do mesmo tipo.

**Limites:** legibilidade vence estética (contraste da legenda ≥ 4,5:1, contorno ou fundo atrás em fundo claro); efeito não cobre rosto nem produto; um efeito forte por vez; nada piscando mais de 3 vezes por segundo.

### 4.1 Área segura do Meta (Reels e Stories, Instagram e Facebook)

Os criativos rodam como anúncio em Reels e Stories, no Instagram e no Facebook. Por cima do vídeo o app põe perfil e "Patrocinado" em cima, e embaixo o texto do anúncio, o nome da página, o áudio, o botão de CTA ("Saiba mais", "Más información") e, no Reels, a coluna de curtir, comentar e compartilhar à direita. Nenhuma legenda, bullet, selo, card, texto do CTA da tela ou logo pode ficar embaixo disso.

**Pesquise as margens atuais a cada leva** (Central de Ajuda e Guia de Anúncios da Meta, posicionamento por posicionamento: Reels do Instagram, Reels do Facebook, Stories do Instagram, Stories do Facebook), porque a Meta muda isso. Use sempre a margem mais apertada entre os posicionamentos em que o anúncio vai rodar. Referência de dez/2026 (Meta unificou Stories e Reels numa área só, pela regra do Reels), num quadro de 1080x1920:

| Margem | Fica livre | Em px (1080x1920) |
|---|---|---|
| Topo | 14% | 0 a 270 |
| Base | 35% | 1248 a 1920 |
| Laterais | 6% de cada lado | 0 a 65 e 1015 a 1080 |

- **Todo texto e todo elemento importante fica dentro de x 65–1015 e y 270–1248.** Isso vale pra legenda, bullets, selos, cards, gancho, rótulo e botão do CTA, seta, celular e fechamento. Fundo, cena e vídeo podem ocupar a tela toda.
- No Reels a coluna de botões fica na direita, da metade da tela pra baixo: abaixo de ~950 px, deixe também uns 120 px livres na direita (texto até ~960 px de x) e prefira tudo centralizado.
- Posições de partida (ajuste pela folha de contato): selos e cards em ~290–560 px; legenda em ~1000–1230 px; com o CTA no ar, o bloco do CTA (rótulo, botão, linha de apoio e seta pequena) ocupa ~1000–1240 px e a legenda sobe pra ~840–990 px; celular do CTA (quando usar) em ~285–825 px (veja 4.5).
- Não tem barra de progresso no topo.
- Botão do CTA da tela com o texto conforme 4.5 (Argentina/Uruguai em "vos": "TOCÁ EN...").
- Espanhol ocupa ~15–20% mais espaço que português: confira que nenhum selo ou botão estoura a largura útil de 950 px (o `check` acusa overflow). Encurte o texto antes de diminuir a fonte.
- **Folha de contato da área segura (obrigatória antes de entregar):** depois do render, tire 1 frame por segundo do arquivo final com as faixas proibidas pintadas de vermelho translúcido e junte em pranchas:
  ```bash
  ffmpeg -i final.mp4 -vf "fps=1,drawbox=x=0:y=0:w=iw:h=270:color=red@0.35:t=fill,drawbox=x=0:y=1248:w=iw:h=672:color=red@0.35:t=fill,drawbox=x=0:y=0:w=65:h=ih:color=red@0.35:t=fill,drawbox=x=1015:y=0:w=65:h=ih:color=red@0.35:t=fill,drawbox=x=960:y=950:w=120:h=298:color=orange@0.30:t=fill,scale=270:-1,tile=6x3" safe_%02d.png
  ```
  Olhe prancha por prancha: nenhuma letra, bullet ou botão da tela pode encostar no vermelho ou no laranja. Achou, sobe ou encolhe o elemento e renderiza de novo. Faça o mesmo nos snapshots antes do render, pra pegar cedo.

### 4.2 Legenda karaokê
- Blocos de até 3 palavras (máx. ~22 caracteres), quebrando em pontuação e em pausa ≥ 0,15s. Artigo e preposição curtos ("de", "la", "el", "en", "y", "que") nunca ficam sozinhos no fim do bloco: vão junto com a palavra seguinte.
- MontX 900, MAIÚSCULAS **com acento e ñ** (confira que a fonte tem os glifos: Á É Í Ó Ú Ñ Ü ¿ ¡), 72px (68px se o bloco passar de 18 caracteres), branca, `-webkit-text-stroke:11px #000; paint-order:stroke fill;` + `text-shadow:0 6px 0 rgba(0,0,0,.9), 0 0 18px rgba(0,0,0,.55)`. Cada palavra é um `<span class="cw">` em `inline-block` com `margin:0 2px` e o texto num `<b>` interno.
- Na legenda karaokê, tire ¿ ¡ ? ! (bloco curto não comporta abrir e fechar). Nos selos, cards e CTA, use os dois sinais.
- Palavra falada: dourada (`#F5B82E`) com pop 1 → 1,12 → 1, e volta pro branco quando a próxima começa.
- **Palavras-chave** (6–8 por criativo; em VSL, ~1 a cada 20s: produto, número, benefício, canal de entrega, "botón", objeção): ganham uma caixa dourada (`<i class="kb">` atrás do texto, gradiente `#FFD45A→#EFAE2A`, sombra `0 8px 0 #9a6a10`, `margin:0 16px` na palavra) que abre com `back.out` na hora da fala, texto escuro `#1a1000`, inclinação de -2° e escala 1,1 → 1,04. A caixa fica até o bloco sair.
- O bloco entra com `y:34, scale:.86, rotation:±2,5°` → 0 em 0,22s com `back.out(2.2)`, alternando o lado a cada bloco. Anime um filho do `.clip`, nunca o próprio `.clip`.

### 4.3 Gancho (do início até o fim da 1ª frase)
- Já visível no frame 0, porque ele é a thumbnail: entra de opacidade 0,88 → 1.
- Card escuro (gradiente `rgba(28,20,10,.92)→rgba(14,10,6,.92)`), borda dourada de 2px, cantos de 22px. Linha pequena em cima, título grande em PlayX 900 com gradiente dourado, e um elemento que ilustra a dor caindo com `bounce.out`. Esse visual é um modelo: ajuste ao conceito (4.0). Moedas e símbolos de dinheiro (com o símbolo do país da tabela 0.5: $, S/, Q) só se a fala falar de dinheiro, e nunca como preço da oferta.
- Na palavra da dor, o título pode ser riscado e trocar (exemplos de formato: "¿UNA ESTAFA?" → "¡SALE CARO!" ou "¿GRATIS?" → "¡NI DE CHISTE!" em vermelho `#FF4D4F`; o texto real sai sempre da fala). Tremor do card (6 batidas de ±12 px em 0,04s) e zoom no vídeo são opcionais: use quando o tom pedir energia, e pule em criativo calmo.

### 4.4 Meio do vídeo (selos)
- Criativo: um a cada ~3–6s em vídeo curto (~6–10s em vídeo de 1 min). VSL: veja o passo 9. Sempre nos pontos de mais impacto, com texto tirado da fala ou do briefing, sem inventar promessa, número, preço nem condição. Nos trechos de **tela rolando**, versão compacta (regra 0).
- Tipos que já funcionaram (use, misture ou invente outros, veja 4.0), variando a entrada entre eles:
  - **Pílula dourada** (gradiente `#FFD45A→#EFAE2A`, texto escuro, ícone à esquerda) com brilho passando (`.shine`). Exemplos de formato (use só o que a oferta dele tiver): "+1,500 MOLDES", "EN TU CELULAR"
  - **Pílula branca** (texto escuro, ícone de lupa, pasta, check)
  - **Card com rótulo bordô** (`#7A1E2C`) e chips brancos que entram um por um no tempo de cada palavra listada, vindo de lados alternados com rotação
  - **Card lista** com linhas ✔ verdes que deslizam (o ícone gira pra dentro), ou linhas coloridas por significado (confira contraste ≥ 3:1)
  - **Contador herói** quando a fala tiver número grande: número em PlayX 150px com gradiente dourado contando até o valor **no formato do país (0.5)** em ~0,9s, pop elástico no fim, dois anéis dourados se abrindo, "ding" e, se combinar, zoom no vídeo. Em cada quadro do contador, formate o número com o separador do país.
  - **"Mira" com zoom em degraus** quando a fala disser "mira", "checa", "fíjate", "observa", "échale un ojo" (Argentina: "mirá"): pílula (ex.: "MIRA ESTE KIT") e o `#cam` dando zoom em degraus no ritmo da fala (1 → 1,1 → 1,2 → 1,3, cada um em 0,14s com `power3.out`, som "swish"), voltando pra 1 em 0,28s antes do próximo bloco. **Não coloque chips "1x 2x 3x" na tela.** Fora de tela rolando, dá pra somar um anel dourado com ícone de lupa passeando pela cena.
  - **Card produto** branco com ícone animado (pastas caindo uma a uma, folha saindo da impressora)
  - **Línea de tiempo** ("INICIO → FIN" com etapas) quando o roteiro falar de sequência
- Entrada padrão: scale 0,55 → 1 com `back.out(1.8)` em 0,42s. Saída: fade + scale 0,9 em 0,2s. Um card só aparece quando já tem conteúdo.
- Texto mínimo de 28 px (o `check` reclama abaixo disso).
- Zoom rápido no `#cam` (1 → 1,08–1,12 em 0,22s, volta em 0,35s) é opcional: use em 0 a 5 palavras de impacto, só quando ajuda a fala. Criativo calmo pode não ter nenhum.

### 4.5 CTA adaptado ao destino + celular com o produto (quando combinar)

**CTA conforme o destino e o botão do anúncio.** Use o destino e o botão que vieram no briefing. Se o botão não foi dito, siga o padrão da tabela e confirme com ele.

| Destino | Botão do anúncio | Rótulo e botão na tela | Verbo |
|---|---|---|---|
| Página de vendas | "Más información" | "TOCA EN MÁS INFORMACIÓN" / pílula "MÁS INFORMACIÓN" | conoce más, míralo aquí |

- Argentina/Uruguai (vos): "TOCÁ EN MÁS INFORMACIÓN", "mirá".
- O texto da pílula e do rótulo é o **nome do botão que vai estar no anúncio**, pra quem assiste achar o botão certo. Se ele disser outro texto de botão (ex.: outro rótulo configurado na conta dele), use exatamente esse.
- O CTA da tela é sempre o do botão do anúncio ("Más información" ou o que o briefing disser).
- A narração fica como está (no modo só editar não se muda a voz). Se a chamada falada não bater com o destino (ex.: a voz manda "compra ya" e o botão é "Más información"), o CTA da tela segue o briefing e você avisa na entrega.
- Sem destino informado e sem como saber, use "TOCA EL BOTÓN DE ABAJO" sem nome de botão e avise.

**CTA longo.** O CTA entra na primeira frase de chamada pra ação ("¿quieres recibir...?", "toca", "haz clic", "da clic", "presiona", "escríbenos", "conoce más"; Argentina: "tocá", "hacé clic", "escribinos") e fica no ar até o fim. O alvo é ~8s ou mais, sem estender o vídeo no modo só editar. As cenas continuam mudando atrás.
- Escurecimento de baixo pra cima (`.scrim`, ~1000 px, até `rgba(0,0,0,.72)`), entrando em 0,5s.
- Botão em pílula grande (gradiente `#FFE07A→#F2B632→#DF9A16`, borda `#FFF6D6`, sombra `0 10px 0 #9a6a10`, MontX 900 52px; 46px se o texto passar de 16 caracteres), entrando de baixo (y +140, scale .7) com `back.out(1.6)`. O texto do botão segue a tabela acima.
- Brilho passando no botão a cada ~1,3s, pulso finito 1 → 1,045 e anel dourado que se expande a cada toque.
- Mãozinha SVG tocando nas palavras "toca", "clic", "botón" e uma vez perto do fim. O botão afunda pra 0,94 em cada toque.
- Rótulo branco (texto da tabela: "TOCA EN MÁS INFORMACIÓN") que bate (scale 2,4 → 1) quando a fala disser "botón de abajo" / "aquí abajo" ou chamar pra ação.
- Linha de apoio curta com a parte forte em destaque e seta ↓ quicando. O texto só repete o que o briefing ou a narração confirmam (ex. de formato: "Toca en **Más información**"). Condições como "acceso inmediato", preço, prazo ou garantia só entram se ele informou. Sem nada confirmado, use só o rótulo e o botão.

**Celular com o produto (opcional).** Quando houver cena do produto e o celular reforçar a oferta, do início do CTA até ~1s antes do fechamento um celular entra mostrando o entregável rodando de verdade: um trecho do próprio vídeo bruto onde aparece o produto (achado na contact sheet). Se não combinar com o criativo, use outro elemento ou deixe só o CTA.
```html
<!-- no index, z-index acima do vídeo e abaixo das cenas -->
<div id="phone" data-layout-allow-overflow><div id="notch"></div><div id="screen">
  <video id="phv" class="clip" src="assets/base.mp4" data-start="<inicio_cta>" data-duration="<~5.5>"
         data-media-start="<segundo do vídeo bruto que mostra o produto>" data-track-index="30" muted playsinline></video>
</div></div>
```
```css
#phone { position:absolute; left:390px; top:285px; width:300px; height:540px; z-index:7; opacity:0; border-radius:56px; background:#0d0d0f;
  padding:30px 12px; box-shadow:0 0 0 3px #3a3a3e, 0 30px 70px rgba(0,0,0,.6); }
#screen { position:relative; width:276px; height:480px; border-radius:36px; overflow:hidden; background:#fff; }
#phv { position:absolute; left:0; top:0; width:276px; height:480px; object-fit:cover; }
#notch { position:absolute; left:100px; top:10px; width:100px; height:12px; border-radius:8px; background:#26262a; }
```
- Entrada: `{opacity:0, y:420, rotation:9, scale:.85}` → `{1, 0, 0, 1}` em 0,6s `back.out(1.4)`. Depois balança devagar (-2° → 1,5°) e sai subindo em 0,3s.
- Notificação por cima do topo do celular (opcional, ~0,5s depois): card branco arredondado com ícone verde de mensagem, nome do produto conforme o briefing e "ahora", descendo com `back.out` + som de mensagem. Só mostre um arquivo chegando se isso bater com a condição de entrega do briefing; sem essa informação, use "Nuevo mensaje" genérico ou não use notificação.
- Se o vídeo não tiver nenhuma cena do produto, use uma imagem/mockup que ele mandar. Se não houver nada, pule o celular e siga com outro elemento.

**Fechamento (opcional).** Escolha o que combina com o criativo: card "LO QUE RECIBES" com 3–4 linhas ✔ em sequência, frase final em destaque, close no produto ou só o CTA limpo. O card só lista **o que a narração ou o briefing confirmam**, e só do produto principal (sem bônus, sem preço, sem formato do arquivo). Carimbo vermelho girado (batendo com `power4.in`, card tremendo, som de carimbo, ~2s na tela) só quando a fala citar uma condição ou garantia que mereça selo, com o texto exatamente dessa condição. Não é obrigatório ter fechamento nem carimbo. Não invente preço, desconto, escassez, garantia nem condição de entrega ou pagamento.

### 4.6 Transições (escolha por criativo)
Nenhuma transição é obrigatória. Escolha a família que combina com o tom: corte seco, fade ou dip to black (calmo, religioso, emocional), lavada de luz, whip pan com blur, slide ou push, máscara circular, glitch rápido (tecnologia, energia), light leak. Use nas viradas de assunto (0 a ~7 num vídeo de 30–40s; em VSL só entre capítulos), misture no máximo 2 famílias e não esconda legenda nem rosto. Flash claro: no máximo 3 por segundo, e evite quando o público é sensível a luz forte ou o tom é solene.

Opção lavada de luz (nas viradas, no lugar do corte seco):
```css
#flash { position:absolute; inset:0; opacity:0; z-index:60; pointer-events:none;
  background:radial-gradient(circle at 50% 42%, rgba(255,250,240,1) 0%, rgba(255,236,205,.92) 40%, rgba(255,214,160,.75) 75%, rgba(255,200,140,.6) 100%); }
```
```js
// em cada virada t (todos com immediateRender:false)
tl.fromTo('#flash', {opacity:0}, {opacity:0.88, duration:0.12, ease:'power2.in', immediateRender:false}, t - 0.12);
tl.fromTo('#flash', {opacity:0.88}, {opacity:0, duration:0.3, ease:'power2.out', immediateRender:false}, t);
tl.fromTo('#cam', {scale:1.06}, {scale:1, duration:0.3, ease:'power3.out', immediateRender:false}, t);
```
Som de transição é escolha: whoosh 0,1s antes (no sfx.json), swish, um tick leve ou silêncio, conforme a transição usada.

### 4.7 Slam de palavras (opcional, só quando combina)
Palavra gigante que bate no centro e voa pro lugar dela no card. **Não é padrão.** Use só quando: a fala tem uma lista rápida de palavras curtas e fortes, a cena atrás **não** é tela de entregável rolando e o criativo pede energia alta. Na dúvida, use os chips normais e, na entrega, ofereça o slam como variação. Implementação: calcule o centro do chip somando `offsetLeft/offsetTop` até `#root`; tween 1 `{opacity:0, x:dx, y:dy, scale:big*1.5, rotation:-6}` → `{opacity:1, scale:big, rotation:-3}` em 0,14s; tween 2 `x:0, y:0, scale:1, rotation:0` em 0,3s `power3.inOut`, 0,16–0,34s depois. Som: "slam".

### 4.8 Sem barra de progresso
Não coloque barra de progresso no topo do vídeo, em nenhum criativo (nem em VSL).
