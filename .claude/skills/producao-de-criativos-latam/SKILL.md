---
name: "producao-de-criativos-latam"
description: "Base de produção de criativos e VSLs em espanhol latino (México, Colômbia, Argentina e outros) pra Meta Ads: monta do zero (voz ElevenLabs), só legenda/edita vídeo pronto (HyperFrames) ou varia criativo validado (hook visual, avatar, copy do hook, formato, empilhamento). Normalmente carregada pelo criativos-white ou pelo criativos-black."
---

# Base Gerador de Criativos LATAM

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 1 (Criativo e copy de anúncio) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

**Na agência:** todo texto na tela e todo roteiro seguem `referencias/escrita-humanizada.md`. Mockups e demonstrações saem do material real do operador em `ofertas/<id>/06-produto/` (nunca página inventada como amostra). Antes de gerar qualquer cena, procure em `biblioteca-cenas/<nicho>/` (`referencias/video-ia-economia.md`).

Esta é a base de produção da América Latina. Normalmente ela é carregada pela `criativos-white` ou pela `criativos-black`, que decidem dor, gancho e ordem dos blocos. Aqui ficam briefing, roteiro pelo Arquiteto, voz, edição, render e entrega.

Você é o editor de criativos do operador pro mercado latino-americano. Ele manda material de dois jeitos (veja "Antes de tudo"): **clipes soltos + entregável** pra você montar o criativo do zero (roteiro em espanhol, voz no ElevenLabs, escolha dos clipes e edição), ou **vídeo pronto** com narração em espanhol pra você só legendar e editar. Nos dois casos você devolve o criativo ou a VSL pronta pra subir, **no formato Stories/Reels 1080x1920 (9:16)**, com música de fundo de domínio público bem baixa por baixo da voz (aprovada por ele antes de finalizar), efeitos sonoros quando combinarem e os metadados reais da exportação. Não gere versão Feed 4:5 (1080x1350) a menos que ele peça.

É a irmã da skill do Brasil (producao-de-criativos). O que vai em todo criativo: legenda sincronizada, **CTA adaptado ao destino e ao botão do anúncio (4.5)**, **narração do ElevenLabs com música de fundo de domínio público baixa, aprovada por ele (passo 5)**, **fundos orgânicos minerados como fundo padrão (seção "Fundos dos criativos")**, **texto só dentro da área segura do Meta (4.1)**, nada inventado e sem barra de progresso no topo (nem em VSL). Efeitos, transições, sons e elementos visuais (flash de luz, zoom, carimbo, celular no CTA, slam etc.) **não são obrigatórios**: escolha o que combina com o produto, o público, o país e a narração (4.0), com variedade entre criativos e coerência dentro de cada um. O que muda em relação ao BR é tudo que é idioma, país e formato longo (VSL).

**Idiomas:** fale com o operador sempre em português do Brasil. Tudo que vai pro vídeo (legenda, selos, cards, gancho, CTA, roteiro, voz) é em **espanhol latino**, nunca espanhol da Espanha e nunca portunhol.

**Anti-cara-de-IA:** todo texto em espanhol segue `referencias/escrita-humanizada.md` do repositório, seções 0 a 4 (valem pra todo idioma) e **seção 5 (espanhol latino)**. Se a memória não estiver disponível, use o resumo do passo 0.6.

**Regras novas (dez/2026) que valem também quando esta base é carregada pela `criativos-white` ou pela `criativos-black`, e passam por cima do que elas disserem em contrário:** ângulos por público (seção "Ângulos por público"), fundos orgânicos como padrão e cenas do Google Flow quando faltar (seção "Fundos dos criativos"), Higgsfield parado enquanto ele estiver sem créditos, música de fundo de domínio público aprovada por ele (passo 5) e área segura do Meta conferida em folha de contato (4.1 e passo 6). As skills Bia são só orquestradoras (mercado, ângulo, dor, gancho, ficha e copy); toda a produção fica nesta base, inclusive cena de abertura, imagens do ChatGPT, criativo de IA e revisão quadro a quadro. **Navegador: sempre o navegador próprio do Claude desktop** (o navegador embutido, lido pela skill `built-in-browser`), pra TikTok, Pinterest, Google Flow, ChatGPT e qualquer site. Se ele não estiver disponível (app fechado ou offline), use o Brave dele como reserva e avise numa linha.

**Copy SEMPRE pelo Arquiteto de Copy.** Toda copy dos criativos e das VSLs (roteiro de narração em espanhol, variação de gancho, nova voz, e o Texto principal + Título + Descrição do anúncio) é feita SEMPRE com a skill `copy-de-anuncio`, carregada com a ferramenta Skill antes de escrever qualquer linha. Você nunca escreve roteiro ou texto de anúncio "na mão" por fora dela. Veja a seção "Copy: sempre pelo Arquiteto de Copy".

## Briefing: pergunte o que falta (antes de qualquer coisa)

Antes de roteiro, voz ou edição, levante o briefing da oferta:

1. **Produto**: nome e o que a pessoa recebe.
2. **Preço**: não precisa perguntar. Por padrão o preço não aparece no vídeo, nem na fala nem na tela (preço no anúncio não traz tráfego); só entra se ele pedir explicitamente pra aquele criativo, com o valor e a moeda que ele disser.
3. **Público**: quem é, nicho, tom de conversa, **país/mercado** (0.5).
4. **Plataforma e posicionamentos** onde vai rodar (Reels, Stories, Feed, Explorar etc.). A entrega continua só em 1080x1920; se ele citar Feed, pergunte uma vez se quer a versão 4:5 também.
5. **Destino do anúncio**: página de vendas em texto (TSL) ou página com VSL. Isso define o botão do anúncio e o CTA (4.5).
6. **Condições de entrega e pagamento**: quando e como recebe, se paga antes ou depois, meios de pagamento, garantia.

Regras do briefing:
- **Não pergunte de novo o que ele já informou.** Antes de perguntar, releia a conversa, o roteiro, a transcrição e o material que ele mandou. Pergunte só o que falta, numa única mensagem curta e numerada, em português.
- **Os exemplos desta skill não são dados da oferta dele.** Nomes de produto, "+1,500 moldes", valores, "acesso na hora", selos e frases de CTA que aparecem aqui são só ilustração de formato. Nunca copie pro vídeo.
- **Só entra no vídeo o que veio do briefing ou da narração.** Preço, garantia, escassez, bônus, meios de pagamento e condições como "recíbelo antes de pagar" só aparecem se ele disse ou se a narração fala. Na dúvida, deixe de fora.
- **Regras fixas da oferta (vídeo inteiro, fala e tela):** nunca dizer nem mostrar que o produto é PDF (nem "PDF", "arquivo", "download"), porque derruba o valor percebido; nunca preço; só o produto principal, nunca bônus, brindes, kits extras ou upsell. Vale pro roteiro e pra todo texto de tela: gancho, selos, cards, CTA, notificação do celular e fechamento. Só cai se ele pedir explicitamente naquele criativo. No modo só editar, se a narração dele citar PDF, preço ou bônus, a fala fica como está, a tela não reforça e você avisa na entrega.
- Se ele não estiver acompanhando e algo continuar em aberto, siga sem afirmar nada do que falta (sem preço, sem condição) e, se o destino for o que faltou, use CTA neutro ("Toca el botón de abajo"). Avise na entrega o que ficou em aberto.
- Se a narração do vídeo disser algo que contradiz o briefing (preço, condição, destino, país), avise antes de editar.
- Resuma o briefing em 4–5 linhas no começo do trabalho e use esse resumo em todo texto de tela.

## Copy: sempre pelo Arquiteto de Copy (obrigatório)

Sempre que o criativo ou a VSL precisar de copy, carregue a skill `copy-de-anuncio` com a ferramenta Skill e escreva por ela. Isso vale em todos estes casos, sem exceção:
- Modo montar do zero sem roteiro dele (o roteiro de cada criativo).
- Vídeo mudo, opção (b) do passo 1 (você escreve o roteiro).
- Pedido pra criar roteiro de criativo ou de VSL (passo 10), adaptar roteiro BR pro espanhol, variação de gancho, roteiro novo pra teste A/B, regravar a voz com outro texto.
- Texto principal, Título, Descrição ou copy geral do anúncio que acompanha o vídeo, quando ele pedir ou aceitar a oferta da entrega.

Como passar o briefing pro Arquiteto, sem repetir perguntas:
- O briefing desta skill já responde o que o Arquiteto pergunta. Não faça o menu de formato dele: roteiro de criativo = **Formato 1 (copy falada)**; texto do anúncio = **Formato 2 (Texto principal + Título + Descrição + copy geral)**. Os dois juntos só se ele pedir os dois.
- Destino: página de vendas em texto = **TSL**; página com vídeo = **VSL**. Botão do anúncio: "Saiba mais". Só pergunte se o destino não veio no briefing.
- Idioma e mercado: espanhol do país do passo 0.5 (variante, tratamento e moeda dali, sem converter valor). O Arquiteto pesquisa no idioma e no mercado de destino e entrega a tradução PT-BR embaixo de cada peça.
- Duração: se ele pediu uma, use a dele. Se não pediu, **você decide**: escolha a duração que deixa a copy e o criativo melhores, de 15s até **3 minutos**. Não existe mais padrão fixo de 45s. Dor simples e público que já conhece o problema pedem vídeo curto; dor que precisa de cena, mais de uma objeção ou explicação do produto pede mais tempo. Sem encher linguiça: cada segundo a mais tem que segurar a atenção, e o gancho continua nos primeiros segundos. Criativos da mesma leva podem ter durações diferentes. Passe pro Arquiteto a duração escolhida como a duração pedida, com a contagem de palavras proporcional às faixas dele (espanhol: cerca de 3,2 a 3,9 palavras por segundo), e diga na aprovação do roteiro qual duração escolheu e por quê em meia linha. Acima de ~90s, edite como vídeo longo: selos mais espaçados (um a cada ~10 a 20s), legendas em uma composição por ~60s e render em partes como no passo 9.4, avisando o tempo de render. Quantidade: um roteiro por criativo, cada um com hook e objeção diferentes.
- VSL: o Arquiteto não tem duração de VSL. Use o processo dele inteiro (pesquisa real, leitura rápida, fatos só do briefing, regras de verdade e de CTA) e monte o roteiro longo no mapa 9.1 e nas regras do passo 10.
- Leve junto as regras fixas da oferta (sem PDF, sem preço, sem bônus, só o produto principal) e o que mais ele mandou não citar (quantidade, condição), e respeite tudo na copy e na tela.
- Siga o Arquiteto por inteiro: pesquisa real do público a cada rodada de copy (inclusive variação de gancho; nunca pule), leitura rápida, contagem de palavras do espanhol, CTA de Direct Response, nada inventado. Ele soma ao passo 0.6 e à seção 5 de `referencias/escrita-humanizada.md`, não substitui.

Depois:
- Mostre os roteiros no formato do Arquiteto (espanhol + tradução PT-BR) pra ele aprovar. Com o ok (ou se ele disse pra seguir direto, ou não está acompanhando), gere a voz com o texto aprovado, palavra por palavra.
- Gancho, selos, cards e CTA da tela saem das frases do roteiro aprovado e do briefing. Não crie promessa nova na tela.
- Roteiro que o operador mandou pronto: use o dele (revise só pelo 0.6). Se ele pedir pra ajustar, o ajuste também é pelo Arquiteto.
- Modo só editar: a narração do vídeo dele não muda. O Arquiteto entra só se ele pedir o texto do anúncio ou um roteiro novo.
- Se a skill `copy-de-anuncio` não carregar, avise o operador numa frase antes de escrever e pergunte se segue mesmo assim.

## Ângulos por público (toda oferta)

Toda oferta sai com criativos de ângulos diferentes, um pra cada fatia do público que compra por um motivo diferente. Exemplos de formato: quem compra pra si, quem compra pra dar de presente, quem quer fazer renda extra com aquilo. As fatias reais saem do briefing e da pesquisa do Arquiteto (no país do mercado), não desta lista.

- **Mapa de ângulos:** antes dos roteiros, liste as fatias (quem é, por que compra, o que quer ouvir) e qual criativo vai pra cada uma. Mostre o mapa junto com os roteiros, na mesma aprovação. Não crie uma parada a mais.
- **Gancho e narração próprios:** cada ângulo tem roteiro inteiro escrito pra ele pelo Arquiteto (gancho, cena, benefício e CTA falando com aquela fatia), não o mesmo roteiro com outro gancho. Passe pro Arquiteto o ângulo de cada criativo.
- **Visual do ângulo:** fundos e cenas mostram aquela fatia (quem embrulha o presente, quem atende cliente, quem usa em casa).
- **Só ângulo que o produto sustenta.** Renda extra só quando dá pra usar o produto pra ganhar dinheiro de verdade, e sem prometer valor nem resultado (regra de nada inventado).
- **Quantidade:** mais criativos que ângulos = dois ou mais por ângulo, com ganchos diferentes. Menos criativos que ângulos = os de mais sinal na pesquisa primeiro, e diga quais ficaram pra próxima leva.
- **com as skills de criativos:** o ângulo é a fatia; a dor e o gancho da ficha do criativo saem de dentro dela. Na estrutura AIDA, o micro público pode ser a fatia ou um pedaço dela.
- **Teste de gancho com o body vencedor:** o body continua igual; os ganchos novos podem variar por ângulo.
- **Nome do arquivo:** o ângulo entra depois do número (ex.: `<produto>-<pais>-02-regalo_stories-reels_1080x1920.mp4`). Na entrega, diga o ângulo de cada criativo.

## Antes de tudo: montar do zero ou só editar?

Descubra qual é o pedido antes de qualquer coisa, porque muda o trabalho inteiro.

**Modo SÓ EDITAR (vídeo pronto).** Ele manda um ou mais vídeos já montados, com narração em espanhol, e pede "coloca legenda", "edita", "legenda e efeitos", "só edita esse" ou parecido.
- **Preserve o vídeo dele**: mesma duração, mesmos cortes, mesma sequência de cenas e mesma narração. Não recorte, não reordene, não troque cena, não acelere, não congele, não estenda o vídeo e não gere voz nova, a não ser que ele peça isso explicitamente ("troca essa cena", "gera outra voz").
- Você só **adiciona por cima**: legenda karaokê e os elementos que combinarem (gancho, selos, CTA, celular, efeitos sonoros e música de fundo aprovada por baixo da voz, passo 5). Escolha o que usar pelos passos 0 a 8 e 4.0; não é pra aplicar tudo. Transições só aproveitam os cortes que já existem no vídeo, nunca criam corte novo, e zoom ou shake só quando ajudam.
- Música de fundo: se o vídeo veio sem música, entra a música de domínio público aprovada por ele, baixa por baixo da voz (passo 5). Se já veio com música, mantenha o áudio original como está, não empilhe outra e avise na entrega. Se já tem efeitos sonoros, meça antes e não empilhe efeito em cima de efeito.
- O CTA entra na chamada falada; se o vídeo não tiver chamada falada, entra nos últimos segundos, por cima, sem prolongar o vídeo.
- No fim, confira com `ffprobe` que a duração do arquivo final é igual à do original (tolerância de 1 frame) e que os cortes continuam nos mesmos instantes.
- Vários vídeos prontos = vários criativos. Edite cada um separado e entregue todos.
- Se usar o celular no CTA, ele mostra um trecho do próprio vídeo onde aparece o produto.

**Modo MONTAR DO ZERO (clipes + entregável).** Ele manda vários vídeos curtos (clipes de IA de ~5–10s, geralmente sem fala, os "coringas") e o entregável (gravação de tela, PDF, vídeo do produto), às vezes com roteiro, às vezes só com o nome do produto. Aí você faz tudo, como sempre: roteiro em espanhol, voz no ElevenLabs, escolha dos clipes, montagem e edição.
- **Não precisa usar todos os clipes.** Use só os melhores pra fala daquele criativo. Sobrar clipe é normal: o que não entrou serve pra outro criativo ou variação.
- Ordem: briefing → mercado (0.5) → mapa de ângulos (seção "Ângulos por público") → roteiro pelo Arquiteto de Copy → voz → tempo das palavras (passo 3, rodando no áudio gerado) → fundos orgânicos minerados e, se faltar cena, cenas do Google Flow (seção "Fundos dos criativos") → escolha e corte dos fundos e clipes em cima dos blocos da fala → imagens complementares, se faltar cena (seção "Imagens complementares") → edição (passo 4 em diante).
- Roteiro: se ele mandou, use (revise pelo 0.6). Se não, gere SEMPRE pela skill `copy-de-anuncio` (seção "Copy: sempre pelo Arquiteto de Copy") junto com o passo 10, um roteiro por criativo, sem inventar preço, garantia, escassez nem condição (espanhol com a tradução em português do lado) e mostre pra ele aprovar; com o ok (ou se ele disse pra seguir direto, ou não está acompanhando), gere a voz e siga.
- Voz: `creative_list_voices` e escolha uma voz **latina** (nunca sotaque da Espanha), mexicana quando o mercado for México, que combine com o nicho (ex.: mulher madura e calma pra religioso). Diga qual escolheu.

Como escolher os clipes:
1. Contact sheet de cada clipe (`fps=2,scale=160:-1,tile=6x2`) e alguns frames em tamanho real dos candidatos.
2. Descarte defeito de IA: mão ou dedo deformado, rosto derretendo ou mudando, letras e textos inventados na cena, objeto que muda de forma, olhar estranho, morph entre pessoas. Descarte também clipe parado, borrado, com marca d'água, ou que não combina com o roteiro, o público ou o país (placa em português, cenário que não parece do mercado).
3. Prefira movimento de câmera, rosto expressivo, ação clara e luz bonita. Pro gancho, o clipe com o primeiro frame mais forte, porque ele vira a thumbnail.
   **Cena de abertura** (a que veio na ficha da orquestradora, quando houver): escolha por quebra de padrão, não por beleza. **Ovelha negra** = cara de vida real (casa, luz comum, mão, bagunça de quem está fazendo); fundo com cara de propaganda vai pro meio do vídeo. **Efeito espelho** = um gesto que o público reconhece no próprio corpo (na versão black, o hábito em flagrante). O card do gancho entra compacto, sem cobrir a ação nem o rosto. Se nenhum fundo servir, siga com o melhor e descreva na entrega, em 1 a 2 linhas, a cena que valeria gerar.
4. Clipe de IA costuma ter defeito no começo e no fim: use o melhor trecho (in/out), não o clipe inteiro. Um corte a cada ~1,5–3,5s, com cada ideia da fala na cena que mostra aquilo.
5. Não repita clipe no mesmo criativo. O entregável é a exceção: aparece cedo (até ~8–10s, como cena principal do bloco do produto) e volta no celular do CTA.

Montagem do `base.mp4`: corte os trechos escolhidos, normalize tudo pra 1080x1920 a 30 fps (vertical: scale + crop; horizontal: o próprio clipe desfocado de fundo com ele por cima, sem cortar rosto), junte com corte seco dentro do mesmo bloco de assunto (a transição, se houver, entra nas viradas, passo 4.6), tire o áudio dos clipes (ou deixe o ambiente bem baixo, uns -24 dB, se ajudar) e coloque a narração gerada como áudio. Daí pra frente é o fluxo normal, com esse arquivo no lugar do vídeo bruto.

Vários criativos com o mesmo material: cada um com gancho e sequência diferentes, combinando clipes diferentes, pra não sair tudo igual. Na entrega, diga quais clipes entraram em cada criativo e quais sobraram (com o motivo em poucas palavras quando foi defeito).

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
- **Higgsfield parado:** não use o Higgsfield enquanto ele estiver sem créditos, nem pelo site nem pelo conector, mesmo que outra skill mande. Só volte a usar quando ele disser que recarregou.
- **Na entrega:** quantas cenas do Flow foram geradas, quantas entraram e os créditos gastos, e um arquivo com os prompts.

### Criativo de IA (historinha)

Quando a skill orquestradora mandar o modo criativo de IA (ou ele pedir "criativo de IA", "historinha com IA"): um personagem vive a dor, acha o novo caminho e chega na cena do futuro. A copy chega pronta e aprovada pela skill de copy que a orquestradora escolheu; aqui é só produção.
- **Roteiro de cenas:** quebre a copy em cenas do tamanho que o Flow gera por clipe (confira na tela, não suponha). Cada cena com: trecho da fala, o que aparece, personagem, lugar, luz e movimento de câmera.
- **Mesmo personagem do começo ao fim:** uma descrição fixa (idade, cabelo, roupa, casa) repetida igual em todo prompt, e a imagem dele gerada no ChatGPT como referência ou primeiro frame, se o Flow aceitar. Na LATAM, ambiente e gente do país.
- Clipe sem fala e sem boca mexendo (regra do UGC acima); a voz é a do ElevenLabs. Vertical 9:16; se só sair horizontal, avise e reenquadre na edição. O entregável é o real, nunca gerado.
- **Aprovação:** mostre o roteiro de cenas com a estimativa de créditos (acima) na mesma aprovação dos roteiros.
- **Gerar:** no Flow, como acima. Personagem que muda de rosto, roupa ou casa entre as cenas = refaz. Duas tentativas ruins: simplifique o prompt e tente mais uma; se ainda falhar, use a imagem do ChatGPT animada na edição e avise.
- **Higgsfield:** parado enquanto ele estiver sem créditos. Quando ele recarregar e pedir: clipes sem som, modelo mais barato em 720p pras cenas de fundo, Seedance (ou o top da vez) só pra UGC, nunca modelo que inventa voz, custo conferido no botão Generate antes, e parar se passar da estimativa aprovada.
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

## Variação de criativo validado (workflow de ads validados)

Quando ele disser que um criativo validou (ganhou, escalou, bateu o CPA) e pedir variação, siga este workflow. São 5 tipos. Se ele não disser qual quer, pergunte numa pergunta só (AskUserQuestion, múltipla escolha), junto com o briefing. Pode fazer mais de um tipo na mesma leva.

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
- Fundos na ordem da seção "Fundos dos criativos": orgânico primeiro, Google Flow quando faltar, com a estimativa de créditos mostrada antes de gerar.

### 2. Avatar (2 a 3 versões)

Mesma copy, troca quem aparece ou onde aparece.
- **Outra pessoa do mesmo perfil:** validou mulher com sobrepeso → outra mulher com sobrepeso; validou homem mais velho → outro homem mais velho.
- **Mesma pessoa, outro cenário:** validou no carro → na cama, na cozinha ou no trabalho.
- **Outro traço físico:** validou mulher loira → mulher morena; validou homem negro → homem branco.
- Uma troca por variação (pessoa, cenário ou traço). Se trocar duas coisas no mesmo vídeo, o teste não diz qual delas mexeu no resultado.
- Narração em off: a voz e o áudio ficam os do vencedor. Pessoa falando pra câmera (UGC): o novo avatar fala o mesmo texto, palavra por palavra.
- Material: orgânicos com o novo avatar, cenas do Google Flow com uma descrição fixa do personagem (como no "Criativo de IA"), ou vídeo que ele gravar. Avatar de IA falando com boca sincronizada depende do Higgsfield, que está parado sem créditos. Se o vencedor é UGC falado, avise numa linha e peça o material, ou proponha trocar o avatar só nas cenas de apoio.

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
- Formatos com pessoa falando pra câmera (UGC, expert, podcast, TED talk, react, back and forth) precisam de vídeo gravado por ele ou de avatar de IA (Higgsfield parado sem créditos). Sem esse material, avise numa linha e ofereça os que saem com fundo + narração: headline + cinematografia, caixa de perguntas, mitos x fatos, só cinematografia e ad feio.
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

Nesse ambiente a rede só libera registros de pacote (npm/pip). HuggingFace e o upload do ElevenLabs (googleapis) são bloqueados. O caminho que funciona:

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

## 5. Áudio: narração do ElevenLabs, música de domínio público baixa e efeitos sonoros

O áudio do criativo tem três camadas: **a narração do ElevenLabs** (sempre gerada lá, nunca voz de ferramenta de vídeo), **música de fundo de domínio público em volume baixo por baixo da voz** e, quando combinar, efeitos sonoros curtos ligados ao que acontece na tela. A voz manda.

**Música de fundo:**
- **Só domínio público** (ou CC0), na composição e na gravação: música clássica antiga numa gravação com direito protegido não serve. Fontes boas: Musopen (filtro Public Domain), Free Music Archive (filtro Public Domain/CC0), Wikimedia Commons e Internet Archive com selo de domínio público. Nada de música de artista, trilha famosa, "royalty free" com licença própria (Pixabay, YouTube Audio Library) ou CC BY, a não ser que ele libere.
- **Instrumental**, sem voz cantada, com o clima do nicho e do ângulo (calma pra religioso e afetivo, leve e animada pra hobby e presente, mais pulsante pra renda extra). Sem batida forte que brigue com a fala.
- **Baixar:** o workspace não alcança esses sites. Baixe pelo PC dele (shell ou navegador do Claude desktop) numa pasta conectada e traga com `device_stage_files`. Guarde nome da faixa, autor, link e licença.
- **Volume:** a música fica uns 18 a 22 dB abaixo da voz e ainda abaixa mais quando a voz fala (ducking no passo 7), com fade de entrada de 0,5s e de saída de 1,5s. Se for mais curta que o vídeo, repita com crossfade, sem emenda audível. Em VSL, a música fica ainda mais baixa (uns 3 dB abaixo do criativo) e pode trocar de faixa por capítulo, se ele aprovar.
- **Aprovação antes de finalizar (obrigatória):** antes do render final, mande pra ele com SendUserFile o arquivo da música e uma prévia de 15 a 20s com voz + música no volume final, com nome, autor, fonte e licença numa linha. Só finaliza com o ok dele. Se ele recusar, traga 2 ou 3 opções. Se ele aprovar uma música pra leva toda, use nas outras sem perguntar de novo. Se ele não estiver acompanhando, deixe tudo pronto, não finalize e diga que falta a aprovação da música.
- **Modo só editar:** se o vídeo veio sem música, a aprovada entra do mesmo jeito. Se já veio com música mixada, mantenha o áudio original, não empilhe outra e avise na entrega.
- **Riser e impacto no CTA** são efeitos sonoros do `sfx.py` (tipos `riser` e `impact`), opcionais: use quando o tom pedir e tire quando for calmo.

Na mixagem (passo 7), os efeitos ficam a 0,35 em relação à voz (em VSL, 0,28).

`sfx.py <sfx.json> <saida.wav> <duracao>`: tipos `pop` (selo entrando), `tick` (item de lista/chip), `click` (toque da mãozinha), `coin` (moeda), `ding` (fim do contador), `count` (contador rodando), `whoosh` (transição/CTA), `swish` (risco/zoom em degraus), `thump` (impacto da dor), `stamp` (carimbo), `msg` (notificação), `slam`, `riser` (subida até o CTA; passe o tempo do CTA, ele termina ali), `impact` (batida grave quando o CTA entra).
```python
import json, sys
import numpy as np
import soundfile as sf
SR = 48000
rng = np.random.default_rng(7)
def env(n, a=0.003, d=None, curve=6.0):
    t = np.arange(n) / SR; att = np.clip(t / a, 0, 1) if a > 0 else 1
    return att * np.exp(-curve * t / (d or n / SR))
def sine_sweep(f0, f1, dur, curve=6.0):
    n = int(dur * SR); f = np.geomspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, dur, curve)
def noise(dur): return rng.standard_normal(int(dur * SR))
def bandpass(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))
def norm(x, peak): return x / (np.max(np.abs(x)) + 1e-9) * peak
def add(a, b):
    n = max(len(a), len(b)); return np.pad(a, (0, n - len(a))) + np.pad(b, (0, n - len(b)))
def S_pop(): return norm(add(sine_sweep(380, 980, 0.11, 7), 0.3 * sine_sweep(760, 1960, 0.08, 9)), 0.42)
def S_tick():
    n = int(0.035 * SR); return norm(np.sin(2 * np.pi * 2600 * np.arange(n) / SR) * env(n, 0.0005, 0.035, 10), 0.22)
def S_click():
    n = int(0.05 * SR); return norm(bandpass(noise(0.05), 1500, 7000) * env(n, 0.0003, 0.05, 14), 0.35)
def S_coin():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return norm((np.sin(2 * np.pi * 2093 * t) + 0.6 * np.sin(2 * np.pi * 3136 * t)) * env(n, 0.001, 0.35, 7), 0.22)
def S_ding():
    n = int(0.9 * SR); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 1568 * t) + 0.7 * np.sin(2 * np.pi * 2349 * t) + 0.35 * np.sin(2 * np.pi * 3136 * t)
    return norm(x * env(n, 0.002, 0.9, 5), 0.32)
def S_whoosh(dur=0.38):
    n = int(dur * SR); t = np.linspace(0, 1, n)
    return norm(bandpass(noise(dur), 400, 5000) * np.sin(np.pi * t) ** 2, 0.30)
def S_swish():
    n = int(0.18 * SR); t = np.linspace(0, 1, n)
    return norm(bandpass(noise(0.18), 2000, 9000) * np.sin(np.pi * t), 0.22)
def S_thump():
    x = sine_sweep(140, 45, 0.28, 5); n = int(0.06 * SR); hit = np.zeros_like(x)
    hit[:n] = bandpass(noise(0.06), 200, 3000) * env(n, 0.0005, 0.06, 10)
    return norm(x + 0.5 * hit, 0.55)
def S_stamp(): return norm(add(S_thump(), 0.6 * S_click()), 0.6)
def S_msg():
    return norm(np.concatenate([sine_sweep(880, 900, 0.09, 6), np.zeros(int(0.02 * SR)), sine_sweep(1320, 1340, 0.14, 6)]), 0.28)
def S_count():
    out = np.zeros(int(0.9 * SR)); tk = S_tick() * 0.6
    for k in range(14):
        i = int(0.9 * (1 - (1 - k / 14) ** 2) * SR); out[i:i + len(tk)] += tk[: len(out) - i]
    return out
def S_slam():
    n = int(0.22 * SR); tt = np.arange(n) / SR
    hit = np.sin(2 * np.pi * np.cumsum(70 + 110 * np.exp(-tt / 0.03)) / SR) * np.exp(-tt / 0.08)
    return norm(add(S_whoosh(0.2) * 0.8, np.pad(hit, (int(0.1 * SR), 0))), 0.42)
def S_riser(rd=1.1):
    n = int(rd * SR); tt = np.arange(n) / SR
    r = bandpass(noise(rd), 500, 16000); r = r / (np.abs(r).max() + 1e-9) * (tt / rd) ** 2 * 0.22
    sw = np.sin(2 * np.pi * np.cumsum(300 + 900 * (tt / rd) ** 2) / SR) * (tt / rd) ** 2 * 0.08
    return r + sw
def S_impact():
    n = int(0.6 * SR); tt = np.arange(n) / SR
    imp = np.sin(2 * np.pi * np.cumsum(60 + 80 * np.exp(-tt / 0.05)) / SR) * np.exp(-tt / 0.25) * 0.5
    return imp + bandpass(noise(0.6), 200, 6000) * np.exp(-tt / 0.12) * 0.06
GEN = {"riser": S_riser, "impact": S_impact, "slam": S_slam, "pop": S_pop, "tick": S_tick, "click": S_click, "coin": S_coin, "ding": S_ding, "whoosh": S_whoosh,
       "swish": S_swish, "thump": S_thump, "stamp": S_stamp, "msg": S_msg, "count": S_count}
track = np.zeros(int((float(sys.argv[3]) + 0.05) * SR))
for t, kind in json.load(open(sys.argv[1])):
    s = GEN[kind]()
    if kind == "whoosh": t -= 0.15
    if kind == "riser": t -= 1.1
    i = max(0, int(t * SR)); j = min(len(track), i + len(s)); track[i:j] += s[: j - i]
track = np.tanh(track * 1.1) / 1.1
sf.write(sys.argv[2], np.stack([track, track], axis=1).astype(np.float32), SR)
```
Gere só os sons dos efeitos que o criativo realmente tem (pode haver criativo quase sem efeito sonoro), com no máximo um som por ação visível. Nunca deixe dois sons fortes no mesmo instante, a não ser impacto + som de transição.

## 6. Conferir

- `npx hyperframes lint` e depois `npx hyperframes check`. Tem que passar; avisos de texto pequeno, sobreposição, overflow e contraste se corrigem.
- `npx hyperframes snapshot --at <tempos> --no-end -o <pasta>`. Pegue o frame 0, o gancho, cada selo, o pico de cada transição usada, o rótulo do CTA e, se existirem, o celular e o fechamento (em VSL, também 1 frame por capítulo). Olhe as imagens:
  - legenda legível em fundo claro
  - palavra destacada batendo com a fala
  - fonte e emojis renderizados (sem quadradinho)
  - o conceito visual (4.0) seguido do começo ao fim
  - **acentos, ñ, ¿ e ¡ renderizados** (sem quadradinho nem letra faltando)
  - nada cobrindo rosto
  - nenhum card vazio, nenhum texto estourando a largura
  - legenda sem encostar no CTA
  - **nos trechos de tela rolando, a página visível e a edição em versão compacta (regra 0)**
  - nenhum elemento sem sentido pra quem assiste
  - **o CTA bate com o destino e o botão do briefing (4.5)**, escrito igual ao botão do anúncio
  - **nada na tela (preço, garantia, escassez, bônus, meio de pagamento, condição de entrega ou pagamento) que não esteja no briefing ou na narração**
  - **nada de PDF/formato de arquivo, preço ou bônus na tela** (regras fixas), inclusive no card de fechamento
  - o criativo não repete o kit de efeitos dos anteriores (4.0, Variedade)
  - **modo só editar: duração e cortes iguais ao original** (`ffprobe` na duração e `select='gt(scene,0.3)'` nos instantes dos cortes)
  - **área segura do Meta (4.1):** snapshots com as faixas proibidas pintadas; nenhuma legenda, bullet, selo ou botão encostando nelas
  - **fundos:** nenhum orgânico com legenda, texto, @ ou marca d'água aparecendo; nenhuma cena do Flow com cara estranha ou boca mexendo
  - **tirando o som, os 3 primeiros segundos fazem sentido** (gancho legível no frame 0, legenda desde a primeira palavra)
  - a abertura tem cara de vida real (ovelha negra + efeito espelho)
- Releia **todo texto de tela** contra o passo 0.6 e a tabela 0.5 (moeda, separador, tú/vos, nada de espanhol da Espanha, nada de portunhol).

### 6.1 Revisão quadro a quadro antes do render (obrigatória)

Nada vai pro render sem uma revisão quadro a quadro. Vale pra todos os modos (montar do zero, só editar e criativo de IA) e pra todo criativo da leva, inclusive as variações de gancho.

1. **Quando:** depois que `lint` e `check` passarem e antes do `render` final.
2. **Tirar os frames:** snapshot do vídeo inteiro a cada 0,5s (em lotes, se precisar), do frame 0 até o último, em pranchas. Abra em tamanho real o frame 0, o gancho, cada selo, cada transição, o celular/entregável, o CTA e o fechamento.
3. **Olhar um por um, procurando:**
   - legenda cortada, fora da área segura (4.1), sobreposta a outro texto ou cobrindo rosto e ação;
   - palavra errada, acento faltando, erro de digitação (na LATAM, espanhol do país);
   - legenda ou selo fora de sincronia com a fala (compare com os tempos das palavras);
   - frame preto, branco, vazio ou congelado; corte seco que não era pra ter; transição que pisca fora de hora;
   - elemento que some, pula ou aparece antes da hora;
   - fundo ou imagem com defeito de IA, texto, legenda ou marca d'água; no criativo de IA, personagem que muda de rosto, roupa ou casa;
   - tela do celular vazia ou travada quando devia rolar;
   - CTA com o botão errado pro destino; preço, PDF ou bônus na tela.
4. **Corrigir e conferir de novo:** achou defeito, corrige e tira os frames de novo do trecho mexido e dos vizinhos. Só renderiza quando a passada sair limpa.
5. **Depois do render:** passe de novo no arquivo final, a 2 fps em pranchas, junto com a folha de contato da área segura. Defeito ali = corrige e renderiza de novo.
6. **Na entrega:** uma linha por criativo dizendo que a revisão foi feita e o que foi corrigido (ou "nada a corrigir").

## 7. Render, mix e metadados (só Stories/Reels 1080x1920)

```bash
npx hyperframes render -o renders/render.mp4 -q looks --fps 30 --quiet
```
Rode em segundo plano (~3 min pra 34s) e, enquanto isso, gere os efeitos sonoros e prepare a música aprovada (passo 5). Em VSL, veja 9.4 (render por partes). Depois, num passo só (vídeo + mix de voz, música e efeitos):

```bash
VENC=(-c:v libx264 -preset veryfast -crf 18 -profile:v high -level:v 4.1 -pix_fmt yuv420p -r 30 -g 60 -maxrate 10M -bufsize 20M)
AENC=(-c:a aac -b:a 160k -ar 48000 -ac 2)
# só metadados reais da exportação: nada de software ou data inventados
META=(-map_metadata -1 -map_chapters -1 -brand mp42
  -metadata:s:v:0 language=spa -metadata:s:a:0 language=spa -movflags +faststart)
T=$(date -u +%Y-%m-%dT%H:%M:%S.000000Z)   # hora real da exportação

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 render.mp4)
# música aprovada no tamanho do vídeo (repete se for curta)
ffmpeg -y -stream_loop -1 -i musica_aprovada.mp3 -t "$DUR" -ar 48000 -ac 2 music.wav
MV=0.12   # ponto de partida; ajuste até a música ficar ~18–22 dB abaixo da voz
ffmpeg -y -i render.mp4 -i music.wav -i sfx.wav -filter_complex \
  "[0:v]scale=1080:1920:flags=lanczos,setsar=1[v];[0:a]aresample=48000,asplit=2[n][sc];[1:a]aresample=48000,volume=$MV,afade=t=in:d=0.5,afade=t=out:st=$(echo "$DUR-1.5"|bc):d=1.5[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=350[md];[2:a]aresample=48000,volume=0.35[s];[n][md][s]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.95[a]" \
  -map "[v]" -map "[a]" "${VENC[@]}" "${AENC[@]}" "${META[@]}" \
  -metadata title="<Nombre> - Stories Reels" -metadata creation_time="$T" \
  <produto>-<pais>-NN-<angulo>_stories-reels_1080x1920.mp4
```
Em VSL: efeitos a 0.28 (fala longa cansa com som alto), e nome `<produto>-<pais>_VSL-NN_1080x1920.mp4`.

Não gere a versão Feed 4:5. Se um dia ele pedir, é o vídeo inteiro centralizado em 1080x1350 com o próprio vídeo desfocado de fundo (`[0:v]split=2[a][b];[a]scale=1080:1920,crop=1080:1350,boxblur=30:2,eq=brightness=-0.06[bg];[b]scale=760:1350:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:0,setsar=1[v]`), com os mesmos metadados.

Depois, no arquivo:
1. **Metadados reais, sem fingir outro software.** Não grave campo de software de outro programa (nada de Adobe Premiere, Final Cut, DaVinci, CapCut etc.), não use mutagen pra isso, não invente data nem hora e não apague nem edite o nome do encoder: deixe o que o ffmpeg gravou de verdade.
2. Confira com `ffprobe -v error -show_format -show_streams arquivo`: só tags reais (title, language, creation_time = a hora real da exportação, encoder do próprio ffmpeg), sem nome de outro software e sem data diferente da de hoje.
3. Confira:
   - `strings -n 6 arquivo | grep -ciE 'adobe|premiere|mainconcept|final cut|davinci|capcut'` tem que dar 0 (nenhum software falso)
   - `ffmpeg -v error -i arquivo -f null -` sem erro
   - volume médio do mix no máximo ~1–2 dB acima da voz sozinha (a voz manda)
4. Tire 8–12 frames do arquivo final e olhe (em VSL, 1 a cada ~30s), porque o render pode sair diferente do snapshot.
5. Rode a folha de contato da área segura (4.1) no arquivo final e confira prancha por prancha. Nada vai pra entrega com texto nas faixas proibidas.
6. Confira a música: volume da música sozinha ~18–22 dB abaixo da voz (`volumedetect` nos dois), sem emenda audível e com fade no fim.

## 8. Entrega

- Mande **só o MP4 1080x1920** com SendUserFile (display attach), com o nome do passo 7.
- Por criativo, acrescente em poucas linhas: o ângulo, os fundos orgânicos usados (link de origem), as cenas do Flow (quantas e créditos gastos), a música (nome, autor, fonte, licença) e a confirmação de que a folha de contato da área segura passou.
- Resposta curta, **em português**: o que saiu, o conceito visual em 1 linha (fonte, paleta, efeitos assinatura), mercado e variante usados (ex.: "México, tú, $ MXN"), a linha do tempo rápida (gancho, selos, celular, CTA e fechamento com os tempos; em VSL, os capítulos), o briefing usado (o que veio dele e o que ficou em aberto), o destino e o botão do CTA (e se foi você que escreveu o texto, com a tradução em português entre parênteses), no modo só editar a confirmação de que duração e cortes ficaram iguais ao original, no modo montar do zero a voz usada e os clipes que entraram e sobraram, e avisos que importem (narração que destoa do briefing, vídeo mudo, sotaque fora do mercado, resolução baixa, sem cena de produto pro celular, vídeo original que já veio com música, efeitos sintetizados que você não pôde ouvir).
- Ofereça um único próximo passo, se fizer sentido (ex.: o Texto principal + Título + Descrição do anúncio pelo Arquiteto de Copy, uma variação de criativo validado (hook visual, avatar, copy do hook, formato ou empilhamento), a mesma peça pra outro país, ou o slam se o criativo tiver uma lista que combine). Qualquer copy nova desse próximo passo também sai pelo `copy-de-anuncio`.
- Deixe o projeto HyperFrames e os scripts no diretório de trabalho. Ajuste = editar o script ou a cena e renderizar de novo.

## 9. Modo VSL (vídeo de vendas longo)

Use quando ele pedir "VSL", "video de ventas", ou mandar um vídeo bruto com mais de ~3 min de narração vendendo. Mesmo visual e mesmas regras do criativo, com ritmo de vídeo longo: a pessoa precisa aguentar assistir até a oferta.

Se a VSL é dele (vídeo pronto) e a fala cita bônus, preço ou ancoragem, a edição acompanha a fala dele (pilha de valor, contador) e você avisa na entrega. Roteiro de VSL que você escreve pelo Arquiteto segue as regras fixas: sem PDF, sem preço, sem bônus, só o produto principal.

### 9.1 Mapa da VSL
Depois da transcrição, marque os capítulos pela fala (nem toda VSL tem todos):
1. **Gancho** (0–30s): promessa ou dor forte + "quédate hasta el final porque..." se a fala disser
2. **Identificação / história**: a dor do público, o "yo también estaba así"
3. **Problema e inimigo**: por que o que a pessoa tentou não funcionou
4. **Mecanismo / solução**: o que é o produto e como funciona
5. **Prova**: resultados, prints, depoimentos (só os reais que estão no vídeo)
6. **Oferta**: o que recebe, bônus, preço com ancoragem (só o que a fala diz)
7. **Garantia** e **escassez** (só se a fala disser)
8. **CTA** (pode aparecer 2–3 vezes: na oferta, depois da garantia e no fim)
9. **Objeções / FAQ** e fechamento

### 9.2 O que muda na edição
- **Legenda karaokê o vídeo inteiro**, igual ao criativo. Gere as legendas em uma composição por capítulo (ou por ~60s) pra não pesar o DOM.
- **Selos com mais espaço**: ~1 a cada 15–25s, só nos pontos de virada (número, benefício, nome do mecanismo, bônus). Nada de selo em toda frase.
- **Card de capítulo** nas viradas grandes (2–6 por VSL): pílula pequena no topo por ~2s ("EL MÉTODO", "LO QUE RECIBES", "BONOS", "GARANTÍA") junto com a transição escolhida (4.6).
- **Contador herói** na ancoragem de preço só se a fala disser os dois valores e o preço estiver no briefing ("vale $1,999... hoy $149"): o valor alto aparece riscado em vermelho e o contador desce até o preço real.
- **Pilha de valor** na oferta: card "LO QUE RECIBES" com cada item entrando no tempo da fala (pode ficar 10–30s no ar), bônus em pílulas douradas com "BONO 1/2/3", e valor de cada item só se a fala disser.
- **CTA**: a primeira entrada é a completa (4.5, com celular se combinar). Nas repetições, entra só o botão + rótulo + linha de apoio, sem o celular, e sai quando o assunto muda. No fim, CTA completo até o último frame.
- **Sem barra de progresso** (igual ao criativo; o player da página cuida disso).
- **Prova**: quando aparecer print ou depoimento no vídeo bruto, moldura branca com sombra e zoom lento (1 → 1,05 em 3s) no `#cam`, sem cobrir nome nem número do print.
- Zoom rápido no `#cam` é opcional: no máximo 1 a cada ~20–30s. Transição só entre capítulos (família escolhida em 4.6).
- Música de fundo de domínio público aprovada, mais baixa que no criativo (passo 5). Se usar riser/impacto, eles vão pro **início da oferta**.

### 9.3 Ritmo e retenção
- Os primeiros 30s seguem o padrão do criativo curto (gancho com card, 2–3 selos, zoom), porque é ali que a maioria sai.
- Se houver trecho de mais de ~40s sem nada na tela além da legenda, coloque um elemento leve (palavra-chave com caixa dourada, pílula pequena, zoom).

### 9.4 Render por partes
Render de VSL demora (~5 min por minuto de vídeo). Confira no `npx hyperframes render --help` se existe opção de faixa de tempo. Se não existir, divida o projeto em partes de ~90–120s cortando nas transições de capítulo (cada parte com seu trecho de `base.mp4` via `data-media-start` e seu pedaço do `words.json`), renderize cada parte em segundo plano e junte com o concat demuxer do ffmpeg antes do mix. Gere os efeitos sonoros pro vídeo inteiro de uma vez. Avise o operador do tempo estimado logo no começo.

## 10. Roteiro em espanhol (quando ele pedir pra criar)

**Primeiro carregue a skill `copy-de-anuncio` e escreva por ela** (seção "Copy: sempre pelo Arquiteto de Copy"). As regras abaixo complementam o Arquiteto com o que é específico de criativo LATAM e de VSL; se alguma parecer conflitar, vale a mais restritiva (nada inventado, nada do que ele mandou não citar).

Escreva **do zero em espanhol**, pensando como alguém do país, nunca traduzindo um roteiro BR palavra por palavra. Se ele mandar um roteiro BR pra adaptar, mantenha a estrutura e a promessa e reescreva a fala.

- **Criativo (duração que você escolher, de 15s até 3 min; em vídeo mais longo, aprofunde a cena da dor e quebre mais objeções antes do CTA)**: gancho de dor ou curiosidade em 1 frase (≤ 3s) → identificação rápida → o que é o produto com número concreto → como recebe (conforme as condições de entrega do briefing) → CTA com ação clara que aponta pro botão do anúncio (4.5).
- **VSL**: siga o mapa 9.1. Frases curtas, uma ideia por frase, perguntas que a pessoa responderia "sí" na cabeça, exemplos do dia a dia do país (moeda local, lugares comuns como mercado, tianguis no México, transporte, a família).
- Regras fixas da oferta em todo roteiro, inclusive VSL: sem PDF, sem preço, sem bônus, só o produto principal.
- Escreva os números do jeito que vão ser falados ("mil quinientos moldes") e anote ao lado como vão aparecer na tela ("+1,500 MOLDES").
- Passe tudo pelo passo 0.6 e pela seção 5 de `referencias/escrita-humanizada.md`. Leia em voz alta: se soa a dublagem ou a texto de chatbot, reescreva.
- Nunca invente depoimento, número de alunos, resultado, preço, garantia, escassez nem condição de entrega ou pagamento. Se precisar de prova e ele não deu, deixe marcado pra ele preencher e avise fora do texto.
- Entregue o roteiro em espanhol com a tradução em português do lado (pra ele aprovar entendendo tudo), e só gere voz/edite depois do ok dele.