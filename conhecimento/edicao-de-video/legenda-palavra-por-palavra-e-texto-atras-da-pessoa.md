---
tarefas: legenda sincronizada palavra por palavra; destacar palavra falada; texto atrás da pessoa; recortar a pessoa do fundo; som em cada movimento; gancho visual com legenda grande
tema: legendas, recorte, sincronia de narração e texto
ferramenta: HyperFrames (remove-background, componentes de legenda) com Claude Code; Remotion (@remotion/captions)
verificacao: metodo-explicado-pelo-autor
fonte: https://static.heygen.ai/hyperframes-oss/homepage/showcase/card/captions-v1.mp4
publicado: a confirmar (vídeo da vitrine sem data; documentação lida na versão de 03/12/2026, com atualização semanal de 23/11/2026)
criado: 2026-12-03
atualizado: 2026-12-03
resumo: Vitrine do HyperFrames com a legenda aparecendo palavra a palavra, título passando atrás da pessoa recortada e um som pra cada movimento; o método está na documentação, mas a agência ainda não reproduziu.
---
# Legenda palavra por palavra e texto atrás da pessoa

## Efeito observado
Vídeo da vitrine do HyperFrames, `captions-v1.mp4` (25,5 s, 720x900), olhado quadro a quadro a 1 quadro por segundo:
- **0 s:** número gigante "$2,000" com brilho vermelho, como gancho.
- **5 a 6 s:** a legenda entra palavra por palavra, primeiro "make" e depois "make it look expensive.", inclinada e ao lado do rosto. Embaixo aparece o pedido digitado no chat ("Make it look expensive. Put text behind me, cut me out, a sound on e...").
- **9 s:** "BEHIND" em vermelho passa atrás da cabeça da pessoa.
- **10 s:** pessoa recortada, com contorno branco e legenda "cuts me out" na frente.
- **12 s:** contorno desenhado à mão acompanhando a pessoa ("DRAWS ON ME WHILE I MOVE").
- **18 a 19 s:** "Every single move gets one." mostra um som pra cada movimento.

O corpo da legenda fica sempre fora do rosto, em blocos de 1 a 4 palavras.

## Problema que resolve
- Legenda sincronizada com destaque da palavra falada e ritmo de leitura curto.
- Título grande no gancho sem cobrir o rosto de quem fala, porque o texto passa por trás.
- Dar intenção ao som (SFX) em cada entrada de texto.

## Ferramenta e método
O método está explicado pelo autor na documentação do HyperFrames:
- **Recorte:** `npx hyperframes remove-background sujeito.mp4 -o sujeito.webm --background-output fundo.webm` gera a pessoa recortada e um fundo com o buraco no formato dela. Pra pôr texto atrás, empilha fundo, texto e pessoa recortada (https://hyperframes.heygen.com/guides/remove-background).
- **Legendas:** componentes prontos escolhidos pelo tom (https://hyperframes.heygen.com/prompting/captions-catalog). Pra anúncio de resposta direta os mais próximos são:
  - `caption-highlight`: fundo que varre a palavra ativa, estilo TikTok;
  - `caption-pill-karaoke`;
  - `caption-kinetic-slam`: uma palavra por vez, tela cheia, bom pro gancho;
  - `caption-parallax-layers`: texto atrás da pessoa.
- **Talking head pronto:** o guia "captions and recuts" aplica a legenda e também corta pausas longas (https://hyperframes.heygen.com/guides/captions-and-recuts.md).
- **No Remotion:** legenda como JSON do tipo `Caption` (`@remotion/captions`), com texto e tempo em ms por trecho, e transcrição local com `@remotion/install-whisper-cpp`.

## Insumos necessários
- Vídeo com a pessoa num fundo com algum contraste.
- Transcrição com tempo por palavra (ElevenLabs ou Whisper).
- FFmpeg.
- No HyperFrames, o recorte local é grátis; o recorte em nuvem é Pro ou paga pela API da HeyGen.

## Grau de verificação
Método explicado pelo autor (documentação oficial) e referência visual examinada quadro a quadro. **Ainda não reproduzido pela agência.** É o próximo teste quando a base de criativos tiver um vídeo de pessoa falando.

## Aplicação na agência
- Base de criativos (BR e LATAM), na etapa de legenda e edição de vídeo pronto: usar o gancho com uma palavra por vez (`kinetic-slam`) nos 2 primeiros segundos, depois `highlight` no corpo.
- Texto atrás da pessoa só no gancho, onde vale o custo do recorte.

## Limitações
Segundo a documentação, o recorte grátis falha com:
- objeto segurado (microfone ou celular escuro somem);
- cabelo fino sobre fundo cheio;
- movimento rápido.

No vídeo da vitrine as legendas estão em inglês. Em português, as palavras são mais longas, então é preciso conferir a quebra em blocos de 1 a 3 palavras e o tamanho em 9:16.

## Fonte
- Vídeo: https://static.heygen.ai/hyperframes-oss/homepage/showcase/card/captions-v1.mp4 (segundos 0, 5-6, 9, 10, 12, 18-19), na vitrine de https://hyperframes.heygen.com
- Recorte: https://hyperframes.heygen.com/guides/remove-background
- Catálogo de legendas: https://hyperframes.heygen.com/prompting/captions-catalog
- Remotion, agentes: https://www.remotion.dev/docs/agents
