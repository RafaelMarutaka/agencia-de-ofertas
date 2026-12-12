## Fundos dos criativos: orgânicos primeiro, Google Flow quando faltar

O fundo padrão de todo criativo montado do zero são **vídeos orgânicos do Pinterest, do YouTube, do YouTube Shorts e do TikTok** ligados ao tema da oferta, de qualquer país. Clipes que ele mandar e o entregável real continuam valendo junto. Cena gerada por IA só entra quando não houver orgânico bom pra aquela parte da fala.

### Minerar e baixar os orgânicos (yt-dlp no PC dele)

- **Quantos:** por oferta, você escolhe sozinho de **30 a 50 vídeos orgânicos** aprovados pro banco de fundos, sem pedir aprovação dele vídeo por vídeo. Baixe mais candidatos do que isso (uns 60 a 80) porque parte cai no filtro. Distribua entre os ângulos e as cenas do roteiro (objeto, mãos, ação, ambiente, pessoa usando), sem lotar de vídeo parecido.
- **Qualquer país:** vale vídeo de qualquer lugar. Busque em espanhol, português e inglês (e no idioma que mais tiver vídeo do tema) pra achar mais e melhor.
- **Onde roda:** no PC dele, pelo shell (`mcp__remote-devices__device_bash`), numa pasta conectada (ex.: `Downloads\criativos-fundos\<produto>\`). O workspace daqui não alcança essas plataformas. Antes, rode `yt-dlp --version`. Se não tiver no PATH, procure o executável que o Rafa Downloader usa; se não achar, peça pra ele instalar (`winget install yt-dlp`) e não instale você. Sem shell no PC, peça pra ele abrir o app do Claude no computador (ou baixar pelo Rafa Downloader e anexar os vídeos).
- **Buscas por plataforma** (termos do tema da oferta e de cada ângulo: o objeto, a ação, o ambiente, a fatia de público, ex.: costurando, embrulhando presente, atendendo cliente):
  - YouTube Shorts: `yt-dlp "ytsearch40:<termo> shorts" --match-filter "duration<=90" --flat-playlist --print "%(id)s|%(duration)s|%(title)s"` pra listar; depois baixe os escolhidos pela URL.
  - YouTube (vídeo normal): `yt-dlp "ytsearch20:<termo>" --flat-playlist --print "%(id)s|%(duration)s|%(title)s"`. Vídeo longo pode ser horizontal e ter muita fala na câmera: baixe só os trechos bons com `--download-sections "*1:20-1:45"` depois de olhar o vídeo, pra não baixar tudo.
  - TikTok: o yt-dlp não busca no TikTok. Abra a busca (tiktok.com/search?q=<termo>) no navegador do Claude desktop, leia a página e junte os links dos vídeos; depois baixe com o yt-dlp pela URL.
  - Pinterest: abra a busca de vídeos (pinterest.com/search/videos/?q=<termo>) no navegador do Claude desktop e junte os links dos pins de vídeo; o yt-dlp baixa pela URL do pin (`pinterest.com/pin/<id>/`). Pin que for só imagem não serve como fundo de vídeo.
  - Gaste as buscas com cabeça: comece pelos termos mais visuais e vá trocando até fechar os 30 a 50 aprovados.
- **Baixar:** `yt-dlp -f "bv*[height>=1080]+ba/bv*+ba/b" --merge-output-format mp4 -o "%(extractor)s_%(id)s.%(ext)s" <url>`. Prefira vertical. Traga pro workspace com `device_stage_files`.
- **Filtro (obrigatório, vídeo por vídeo):** contact sheet a 1 frame por segundo (`fps=1,scale=180:-1,tile=6x4`) e frames em tamanho real dos candidatos. **Só entra vídeo sem legenda e sem nenhum texto na tela** do começo ao fim do trecho usado: legenda queimada, título, sticker, @ do criador, marca d'água, logotipo, preço, emoji ou seta escrita = descarta (ou usa só um trecho comprovadamente limpo). Rosto pode aparecer. Descarte também: marca de produto em destaque, vídeo tremido, escuro, borrado ou de baixa resolução, e o que não combina com a fala e o ângulo. Se der, rode OCR (`tesseract`) em 1 frame por segundo pra pegar texto pequeno que passou batido.
- **Banco de fundos:** guarde os aprovados em `fundos/<produto>/` com um `fundos.csv` (arquivo, link de origem, plataforma, o que mostra, ângulo, trecho bom in/out, ou o motivo do descarte). Reaproveite entre criativos e levas, mudando trecho, ordem, espelhamento e zoom. Mande pra ele uma prancha com os aprovados só pra ele ver o que entrou, sem parar o trabalho esperando resposta.
- **Na edição:** tira o áudio original sempre. Corte em trechos de ~1,5 a 3,5s, cada um mostrando o que a fala diz, como os clipes ("Como escolher os clipes"). Horizontal = o próprio vídeo desfocado de fundo, sem cortar rosto. Não use o mesmo vídeo por muito tempo seguido.

### Cenas do Google Flow quando faltar orgânico

- **Quando:** uma parte da fala não tem fundo orgânico bom. Gere cenas gerais (ambiente, mãos fazendo, objetos, produto em uso sem marca) e, se combinar, **UGC de fundo** (pessoa fazendo algo, reagindo, mostrando), desde que saia bom e natural.
- **UGC só visual:** o Gemini/Flow não é bom com fala. Nada de pessoa falando pra câmera, boca mexendo ou lip sync. Peça no prompt a pessoa em silêncio, de boca fechada, fazendo a ação. A voz é sempre a narração do ElevenLabs e a legenda vai por cima.
- **Prompt:** vertical 9:16, cara de vídeo de celular de gente comum, luz natural, câmera parada ou lenta, sem texto, sem logotipo, sem marca, sem pessoa real ou famosa, sem antes e depois de corpo ou saúde. Ambiente e gente do país do mercado. O entregável nunca é gerado: entra a tela ou o material real.
- **Estimativa de créditos antes de gerar (obrigatória):** mostre quantas cenas, o modelo, o custo por clipe (conferido na tela do Flow; se não der, o último valor conhecido marcado como estimativa), o total, o total com folga de refação (~1,5x) e quanto come do saldo dele, se der pra ver. Use o modelo mais barato que entregue bem, a menor resolução que a ferramenta deixar escolher, sem áudio se houver a opção, e a duração mínima que cobre a cena (até 15s). Só gera com o ok dele; se ele não estiver acompanhando, deixe a lista pronta e siga com o que já tem.
- **Gerar:** leia a skill `built-in-browser`, use o navegador do Claude desktop e abra labs.google/fx/tools/flow numa aba nova. Login é com ele, não digite senha. Não mexa em plano nem configuração. Gere cena por cena e baixe sem criar link público; os arquivos caem em Downloads (pegue os mais novos pelo horário e faça o stage).
- **Ficou estranho, descarta.** Mão ou dedo deformado, rosto mudando, pele de plástico, movimento robótico, olhar vazio, objeto derretendo, texto inventado, boca mexendo como se falasse. Duas tentativas ruins: simplifique o prompt e tente mais uma; se ainda falhar, use imagem complementar (abaixo) ou outro orgânico, e avise.
Confira saldo e custo atual da ferramenta selecionada. Preserve música aprovada, área segura e ângulos por público. Para mídia paga, 720p, até 15 segundos por cena, modelo caro só para UGC, estimativa e aceite prévios.
- **Na entrega:** quantas cenas do Flow foram geradas, quantas entraram e os créditos gastos, e um arquivo com os prompts.

### Criativo de IA (historinha)

Quando a skill orquestradora mandar o modo criativo de IA (ou ele pedir "criativo de IA", "historinha com IA"): um personagem vive a dor, acha o novo caminho e chega na cena do futuro. A copy chega pronta e aprovada pela skill de copy que a orquestradora escolheu; aqui é só produção.
- **Roteiro de cenas:** quebre a copy em cenas do tamanho que o Flow gera por clipe (confira na tela, não suponha). Cada cena com: trecho da fala, o que aparece, personagem, lugar, luz e movimento de câmera.
- **Mesmo personagem do começo ao fim:** uma descrição fixa (idade, cabelo, roupa, casa) repetida igual em todo prompt, e a imagem dele gerada no ChatGPT como referência ou primeiro frame, se o Flow aceitar. Na LATAM, ambiente e gente do país.
- Clipe sem fala e sem boca mexendo (regra do UGC acima); a voz é a do ElevenLabs. Vertical 9:16; se só sair horizontal, avise e reenquadre na edição. O entregável é o real, nunca gerado.
- **Aprovação:** mostre o roteiro de cenas com a estimativa de créditos (acima) na mesma aprovação dos roteiros.
- **Gerar:** no Flow, como acima. Personagem que muda de rosto, roupa ou casa entre as cenas = refaz. Duas tentativas ruins: simplifique o prompt e tente mais uma; se ainda falhar, use a imagem do ChatGPT animada na edição e avise.
- Higgsfield exige custo verificado e autorização prévia do lote.
- **Montar:** pelo fluxo normal desta base (voz, tempos, cenas cortadas na fala, imagens, legenda, CTA, música aprovada, área segura, revisão quadro a quadro, render).
- **Entrega extra:** destino, quantos clipes foram gerados e quantos entraram, créditos gastos, e um arquivo de texto com os prompts de cada cena e a descrição fixa do personagem, pra ele refazer ou variar depois.

## Imagens complementares (Codex CLI ou ChatGPT no navegador do Claude desktop)

Quando os clipes não cobrem uma cena do roteiro (o gancho pede um objeto, um lugar, um mapa antigo, uma agenda, um público específico), gere imagens complementares. **Sempre** (pedido do operador): no modo montar do zero e no criativo de IA, todo criativo leva imagens do ChatGPT. Pelo menos a cena da dor (na versão black, o hábito em flagrante) e a cena do futuro de cada criativo, a cena de abertura quando nenhum fundo entrega a ação, a referência do personagem no criativo de IA e o que mais o roteiro pedir, tudo numa leva só pra todos os criativos. No modo só editar, só gera se ele pedir. Só entra imagem que ficou boa, faz sentido com a fala e não deixa o vídeo parado; se nenhum caminho funcionar, avise numa linha e siga com os fundos.

**Quando:** depois do roteiro aprovado e da escolha dos clipes, antes de montar o plano de cenas. Liste as cenas que faltam, uma linha por imagem (criativo, frase da fala, o que a imagem mostra).

**Prompt (vale pros dois caminhos):**
- Vertical 9:16, foto realista com cara de foto de celular (não parece propaganda), luz natural, sem texto e sem logotipo.
- Pessoas, casas, objetos e ambientes plausíveis no país do criativo (0.5). Nada que denuncie Brasil: tomada, embalagem, placa, uniforme, bandeira.
- Texto dentro da imagem só quando ele é o próprio assunto, e aí no espanhol do país. Confira letra por letra depois.
- Nunca: pessoa real ou famosa, marca real, preço, PDF, bônus, print de depoimento, antes e depois de saúde ou corpo.
- Várias imagens num pedido só, numeradas, cada uma descrita por inteiro. O prompt pode ser em português.

**Caminho 1: Codex CLI (preferido).** Roda no PC do operador, logado com a conta do ChatGPT dele (sem chave de API). O `$imagegen` no prompt aciona a ferramenta de imagem embutida (gpt-image-2), que salva em `~/.codex/generated_images/<sessão>/`.
- Só funciona com o shell do computador dele (`mcp__remote-devices__device_bash`). Sem esse shell, vá direto pro caminho 2.
- Antes, rode `codex --version` e `codex exec --help`, e confira o login conforme o help. Não invente flag. Se não estiver instalado ou logado, não instale nem faça login por ele: avise numa linha e vá pro caminho 2.
- Peça pra salvar uma cópia PNG com nome curto numa pasta conectada. Exemplo de formato: `codex exec "Gere com $imagegen uma imagem vertical 9:16, foto realista... e salve uma cópia em <Downloads>\criativos-img\<produto>\cocina.png"`.
- Traga pro workspace com `device_stage_files`. Se a cópia não apareceu, procure em `~/.codex/generated_images/` (pedindo acesso à pasta se precisar).
- Erro, falta de login, cota ou demora em duas tentativas: vá pro caminho 2.

**Caminho 2: ChatGPT no navegador do Claude desktop.**
- Leia a skill `built-in-browser` antes do primeiro passo. O login no ChatGPT fica salvo nesse navegador; se pedir login, ele entra (você não digita senha). Se o navegador do Claude desktop não estiver disponível, use o navegador logado dele (`privado/config.json > operador.navegador_logado`) como reserva.
- Abra chatgpt.com numa aba nova e mande todas as imagens numa mensagem só ("Gere N imagens separadas, uma por item, todas verticais 9:16..." com a lista numerada). Não troque o modo do ChatGPT (Chat ou Work) sem ele pedir.
- Espere todas aparecerem (miniaturas ao lado da primeira; 7 imagens levaram uns 4 minutos).
- Baixar: ícone de baixar/compartilhar no canto da imagem → "Todas as N imagens desta série" → no diálogo, o botão "Baixar". Nunca "Copiar link" nem rede social (cria link público).
- Os arquivos caem em Downloads, às vezes como `<guid>.tmp` enquanto o navegador termina. Esses .tmp já são as imagens inteiras: liste a pasta, pegue os mais novos pelo horário, faça o stage e converta pra PNG com PIL.

**Conferência:** olhe cada imagem em tamanho médio antes de usar (mãos e dedos, rosto, texto inventado, objeto deformado, cara de propaganda, cara de Brasil). Ruim não entra, ou peça outra. Quando terminar de gerar, avise o operador com uma prancha de todas (SendUserFile) dizendo qual vai em qual criativo.

**Na edição:** imagem entra com Ken Burns (zoom lento), nunca parada, no máximo ~3 a 4s por imagem. Se a fala pedir, dê um segundo enquadramento com zoom num detalhe, ou quebre com um clipe. Registre a imagem no dicionário de imagens do gerador antes de usar. Na entrega, diga quais imagens geradas entraram em cada criativo.
