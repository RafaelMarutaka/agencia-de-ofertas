# Vídeo e imagem com IA (Higgsfield e Google Flow) gastando pouco

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior.


Usado por: criativos e diretor-de-brolls.
Só usar se o operador tiver assinatura ativa. Se não tiver crédito, use material próprio, a biblioteca privada ou bancos de vídeos com uso verificado conforme `referencias/ganchos-e-broll.md`.

## Ferramentas
- **Higgsfield**: conector `Higgsfield` (generate_video, generate_image, estimate_video_cost, balance, upscale_video). Ver saldo com `balance` no começo da oferta.
- **Google Flow**: pelo navegador logado do operador (`privado/config.json > operador.navegador_logado`), na conta dele (labs.google/flow). Sem conector: operar no navegador e baixar os arquivos.

## REGRA Nº 1: estimativa de créditos ANTES de gerar, SEMPRE
Antes de gerar qualquer cena, imagem de IA paga ou UGC, o agente monta a lista do lote e PARA:
| Cena | Ferramenta/modelo | Resolução | Duração | Créditos estimados |
|---|---|---|---|---|
Total do lote: X créditos. Saldo atual: Y. Teto da oferta: Z.
Mostra isso pro operador e espera o "pode gerar". Sem resposta, não gera. Vale pra Higgsfield (usar `estimate_video_cost` e `balance`) e pro Google Flow (calcular pelo preço de créditos da tela do Flow antes de clicar). Depois de gerar, anota o gasto real no `status.md` ao lado do estimado.

## Regras de economia (valem sempre)
1. **720p apenas na geração com créditos.** Se a geração não consumir créditos, exija pelo menos 1080p. Não conte cenas geradas como fundos orgânicos.
2. **Duração por cena: até 15 s.** Escolher a duração que a cena precisa (b-roll e fundo costumam pedir 5 a 10 s; cena com ação contínua ou UGC até 15 s). Nunca passar de 15 s por cena. Um criativo longo é montado juntando cenas.
3. **Estimar antes de gerar** (ver regra nº 1). Se passar do teto da oferta, propor cortes antes de pedir o ok.
4. **Rascunho barato, final caro.** Testar prompt e enquadramento em imagem (ChatGPT ou modelo de imagem barato) ou no modelo de vídeo mais barato/rápido. Só depois que o enquadramento estiver certo, gerar a versão final.
5. **1 variação por vez.** Nada de gerar 4 variações "pra ver". Ajusta o prompt e gera de novo.
6. Em anúncios, use a imagem apenas como referência para gerar uma ação. Corte a pausa da geração e confira se a ação começa no primeiro quadro. Zoom sobre foto não atende. **Image-to-video em vez de text-to-video** sempre que der: gera a imagem certa primeiro (ChatGPT) e anima. Erra menos, gasta menos.
7. **Nunca repetir uma geração pra "tentar de novo"** sem mudar o prompt.
8. **Teto por oferta:** definido na ficha (campo "Orçamento de IA"). Se não tiver, perguntar antes do primeiro lote.

## Quando usar modelo potente (ex.: Seedance 2.5)
Só pra **UGC**: pessoa falando pra câmera, segurando/mostrando o material, reação, depoimento encenado. É onde modelo fraco entrega rosto e mão estranhos e o anúncio perde.
Mesmo assim: 720p, até 15 s por fala, uma pessoa por clipe, prompt testado antes em imagem, e no máximo 2 UGCs por ângulo no teste. Só gera mais UGC depois que o criativo provar CPA.
Todo o resto (fundo, ambiente, objeto, mãos, b-roll) vai em modelo barato.

Nunca gerar pessoa real conhecida nem imitar criador específico. UGC encenado não pode ser apresentado como depoimento real de cliente.

## Cenas coringa (gerar uma vez, reaproveitar sempre)
A ideia: um banco de clipes curtos por nicho que serve pra vários criativos e várias ofertas do mesmo nicho. Gera uma vez, usa dezenas de vezes.

Guardar na pasta `<nicho>/` da biblioteca privada indicada por `python ferramentas/dados.py cenas` (fora da pasta da oferta, pra reaproveitar) com um `indice.md`: arquivo, descrição, duração, formato, prompt usado, onde já foi usado.

Lista base por nicho (9:16, 720p, 5 a 15 s, sem texto na cena):
- mãos folheando/abrindo o material impresso na mesa
- celular ou tablet com o material na tela, rolando
- ambiente do nicho vazio (consultório, sala de aula, ateliê, cozinha, igreja, oficina)
- pessoa do público de costas ou só mãos trabalhando (sem rosto = barato e sem problema)
- detalhe de ferramenta do nicho (fita métrica, tesoura e tecido, estetoscópio, lápis e caderno, bíblia aberta)
- impressora soltando folhas / pilha de folhas impressas
- fundo neutro em loop pra colocar texto por cima
- transição/zoom em textura do nicho

Antes de gerar cena nova, o agente de criativos procura na biblioteca privada (`python ferramentas/dados.py cenas`) se já tem uma que serve.
Recrie padrões visuais de `organico.md` com cenas originais ou de banco. Preserve os vídeos da pesquisa apenas como referência.
