## Fundos dos criativos

Em toda produção do zero, o gerador (12) pesquisa primeiro no TikTok com mínimo de 50 fundos orgânicos distintos, autorizados e verificados em 1080p por oferta, mesmo com biblioteca pronta. Siga a seção 2 de `referencias/ganchos-e-broll.md`. O 12 acumula os aprovados em `10-anuncios/fundos-tiktok.json` com `python ferramentas/criativos.py rodada-fundos <id>`. Enquanto a ação for `continuar_busca`, pesquise outra rodada no TikTok na mesma execução, sem pedir confirmação. Com 49, procure o que falta. Só passe ao 24 com pelo menos 50 aprovados. O 24 sincroniza os fundos permitidos e só complementa lacunas. Preserve a peça nas edições e variações que não trocam o fundo. Comece com 60 a 80 candidatos na primeira rodada, variando termos de ação no idioma local e em outros países. Confira os vídeos e priorize cenas naturais, verticais e limpas. Informe quantos são utilizáveis. O plano do 24 vem depois da pesquisa.

Abra cada peça em vídeo com ação visível desde 0 s, inclusive nas variações e em cada hook. Mantenha vídeo como base do corpo até o CTA. Imagens apenas de apoio depois do gancho. Uma foto com zoom ou um vídeo curto seguido de slides não atende.

O `diretor-de-brolls` entrega `10-anuncios/broll/plano.md`. Use `referencias/ganchos-e-broll.md`. Em uso avulso, aplique o mesmo método. Para qualquer lacuna de vídeo, pesquise na internet primeiro no TikTok, com ações e termos do nicho. Confira alcance, curtidas e a abertura. Use o clipe apenas com autorização comercial documentada. Sem permissão, procure uma cena equivalente autorizada. Se necessário, siga para Reels, Shorts, Pexels, Pixabay e Mixkit. Confira o trecho completo e os créditos. Para demonstrações use o produto real.

Em edição ou variação, preserve o original e ajuste aberturas paradas. Sem clipes suficientes após a busca, deixe a peça pendente e liste as ações a gravar. A geração com créditos depende de estimativa e aceite, em 720p, com até 15 s por cena e modelo caro só para UGC.

### Cenas do Google Flow quando faltar cobertura autorizada


- **Quando:** a busca online não cobriu uma fala e o operador aprovou os custos. Gere cenas gerais (ambiente, mãos fazendo, objetos, produto em uso sem marca) e, se combinar, **UGC de fundo** (pessoa fazendo algo, reagindo, mostrando), desde que saia bom e natural.
- **UGC só visual:** o Gemini/Flow não é bom com fala. Nada de pessoa falando pra câmera, boca mexendo ou lip sync. Peça no prompt a pessoa em silêncio, de boca fechada, fazendo a ação. A voz é sempre a narração do ElevenLabs e a legenda vai por cima.
- **Prompt:** vertical 9:16, cara de vídeo de celular de gente comum, luz natural, câmera parada ou lenta, sem texto, sem logotipo, sem marca, sem pessoa real ou famosa, sem antes e depois de corpo ou saúde. Ambiente e gente do país do mercado. O entregável nunca é gerado: entra a tela ou o material real.
- **Estimativa de créditos antes de gerar (obrigatória):** mostre quantas cenas, o modelo, o custo por clipe (conferido na tela do Flow; se não der, o último valor conhecido marcado como estimativa), o total, o total com folga de refação (~1,5x) e quanto come do saldo dele, se der pra ver. Use o modelo mais barato que entregue bem, 720p quando gastar créditos e no mínimo 1080p nos demais casos, sem áudio se houver a opção, e a duração mínima que cobre a cena (até 15s). Só gera com o ok dele; se ele não estiver acompanhando, deixe a lista pronta e siga com o que já tem.
- **Gerar:** leia a skill `built-in-browser`, use o navegador do Claude desktop e abra labs.google/fx/tools/flow numa aba nova. Login é com ele, não digite senha. Não mexa em plano nem configuração. Gere cena por cena e baixe sem criar link público; os arquivos caem em Downloads (pegue os mais novos pelo horário e faça o stage).
- **Ficou estranho, descarta.** Mão ou dedo deformado, rosto mudando, pele de plástico, movimento robótico, olhar vazio, objeto derretendo, texto inventado, boca mexendo como se falasse. Duas tentativas ruins: simplifique o prompt e tente mais uma; se ainda falhar, busque outro clipe autorizado, e avise.
Confira saldo e custo atual da ferramenta selecionada. Preserve música aprovada, área segura e ângulos por público. Apenas para geração que consome créditos, 720p, até 15 segundos por cena, modelo caro só para UGC, estimativa e aceite prévios.
- **Na entrega:** quantas cenas do Flow foram geradas, quantas entraram e os créditos gastos, e um arquivo com os prompts.

### Criativo de IA (historinha)

Quando a skill orquestradora mandar o modo criativo de IA (ou ele pedir "criativo de IA", "historinha com IA"): um personagem vive a dor, acha o novo caminho e chega na cena do futuro. A copy chega pronta e aprovada pela skill de copy que a orquestradora escolheu; aqui é só produção.
- **Roteiro de cenas:** quebre a copy em cenas do tamanho que o Flow gera por clipe (confira na tela, não suponha). Cada cena com: trecho da fala, o que aparece, personagem, lugar, luz e movimento de câmera.
- **Mesmo personagem do começo ao fim:** uma descrição fixa (idade, cabelo, roupa, casa) repetida igual em todo prompt, e a imagem dele gerada no ChatGPT como referência de produção. No corte final, comece com a ação já em andamento. Na LATAM, ambiente e gente do país.
- Clipe sem fala e sem boca mexendo (regra do UGC acima); a voz é a do ElevenLabs. Vertical 9:16; se só sair horizontal, avise e reenquadre na edição. O entregável é o real, nunca gerado.
- **Aprovação:** mostre o roteiro de cenas com a estimativa de créditos (acima) na mesma aprovação dos roteiros.
- **Gerar:** no Flow, como acima. Personagem que muda de rosto, roupa ou casa entre as cenas = refaz. Duas tentativas ruins: simplifique o prompt e tente mais uma; se ainda falhar, use a imagem do ChatGPT animada na edição e avise.
- Higgsfield exige custo verificado e autorização prévia do lote.
- **Montar:** pelo fluxo normal desta base (voz, tempos, cenas cortadas na fala, imagens, legenda, CTA, música aprovada, área segura, revisão quadro a quadro, render).
- **Entrega extra:** destino, quantos clipes foram gerados e quantos entraram, créditos gastos, e um arquivo de texto com os prompts de cada cena e a descrição fixa do personagem, pra ele refazer ou variar depois.

## Imagens complementares (Codex CLI ou ChatGPT no navegador do Claude desktop)

Imagens complementares ajudam a explicar detalhes depois do gancho, sobre vídeo. Nunca use uma imagem para abrir ou cobrir uma lacuna de vídeo. No modo só editar, gere imagens apenas quando solicitadas.

**Quando:** depois de confirmar a cobertura em vídeo, liste apenas as imagens de apoio necessárias, a fala e o detalhe que cada uma esclarece.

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

**Na edição:** imagem aparece apenas depois do gancho, sobre vídeo, com movimento suave, no máximo ~3 a 4s por imagem. Se a fala pedir, dê um segundo enquadramento com zoom num detalhe, ou quebre com um clipe. Registre a imagem no dicionário de imagens do gerador antes de usar. Na entrega, diga quais imagens geradas entraram em cada criativo.
