## 6. Conferir

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior. Confira `criativos.py conferir <id>` e `criativos.py entregas <id>` antes do aceite.


Depois do render, antes da entrega, aplique a Revisão audiovisual de `referencias/ganchos-e-broll.md` com o `diretor-de-qualidade-audiovisual`. Confira o corte inteiro mudo, o som isolado e o conjunto por ID e versão. Snapshots isolados não substituem a reprodução.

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
  - **fundos:** nenhum clipe com legenda, texto, @ ou marca d'água aparecendo; nenhuma cena do Flow com cara estranha ou boca mexendo
  - **tirando o som, os 3 primeiros segundos fazem sentido** (gancho legível no frame 0, legenda desde a primeira palavra)
  - confira cada exportação no mudo desde 0 s. A primeira cena já mostra ação em vídeo. Rejeite foto, zoom sobre imagem, cartela ou pausa inicial
  - confira o corpo até o CTA. Imagens são apoio depois do gancho. Se faltou vídeo, volte à busca online começando pelo TikTok. Não entregue slides como criativo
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
- Por criativo, acrescente em poucas linhas: o ângulo, os B-rolls usados (origem, licença, crédito e trecho), as cenas do Flow (quantas e créditos gastos), a música (nome, autor, fonte, licença) e a confirmação de que a folha de contato da área segura passou.
- Resposta curta, **em português**: o que saiu, o conceito visual em 1 linha (fonte, paleta, efeitos assinatura), mercado e variante usados (ex.: "México, tú, $ MXN"), a linha do tempo rápida (gancho, selos, celular, CTA e fechamento com os tempos; em VSL, os capítulos), o briefing usado (o que veio dele e o que ficou em aberto), o destino e o botão do CTA (e se foi você que escreveu o texto, com a tradução em português entre parênteses), no modo só editar a confirmação de que duração e cortes ficaram iguais ao original, no modo montar do zero a voz usada e os clipes que entraram e sobraram, e avisos que importem (narração que destoa do briefing, vídeo mudo, sotaque fora do mercado, resolução baixa, sem cena de produto pro celular, vídeo original que já veio com música, efeitos sintetizados que você não pôde ouvir).
- Ofereça um único próximo passo, se fizer sentido (ex.: o Texto principal + Título + Descrição do anúncio pelo Arquiteto de Copy, uma variação de criativo validado (hook visual, avatar, copy do hook, formato ou empilhamento), a mesma peça pra outro país, ou o slam se o criativo tiver uma lista que combine). Qualquer copy nova desse próximo passo também sai pelo `copy-de-anuncio`.
- Deixe o projeto HyperFrames e os scripts no diretório de trabalho. Ajuste = editar o script ou a cena e renderizar de novo.
