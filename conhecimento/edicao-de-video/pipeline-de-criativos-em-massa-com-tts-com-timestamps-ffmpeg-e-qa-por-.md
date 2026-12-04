---
tarefas: legenda palavra por palavra sem editar; conferir video renderizado automaticamente; gerar muitos criativos
tema: produção em lote e conferência de render
ferramenta: ffmpeg, TTS com timestamps, Whisper
verificacao: metodo-explicado-pelo-autor
fonte: https://x.com/franklimgui/status/2127160776670564579
publicado: 2026-11-29
criado: 2026-12-03
atualizado: 2026-12-03
resumo: voz com timestamp gera a legenda sozinha; Whisper compara o vídeo final com o roteiro
---
# Pipeline de criativos em massa com TTS com timestamps, ffmpeg e QA por Whisper (Franklim Gui)

## Efeito observado
Não examinei os vídeos. O autor descreve: corte nas frases, push-in, grão, gancho grande, SFX, áudio em -14 LUFS, 25 a 45 s.

## Problema que resolve
Legenda palavra por palavra sem editar à mão e conferência do arquivo final sem assistir um por um.

## Ferramenta e método
Voz com timestamps gera a legenda. Render em ffmpeg puro. Depois, Whisper transcreve cada vídeo e compara com o roteiro; um script checa duração, 9:16, áudio e md5. Tela do app é sempre gravação real.

## Insumos necessários
Roteiros, voz com tempo por palavra, b-roll vertical, gravação real do produto.

## Grau de verificação
Método explicado pelo autor. Nada reproduzido pela agência.

## Aplicação na agência
A conferência por Whisper e a checagem de duração e formato servem pras nossas bases de edição.

## Limitações
Resultado em vendas não mostrado. Repositório da voz aparece cortado no post lido.

## Fonte
- https://x.com/franklimgui/status/2127160776670564579
