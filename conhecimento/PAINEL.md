# Painel do pesquisador de mercado

Gerado por `python ferramentas/pesquisa.py painel`. Não edite à mão.

- Janela da pesquisa: últimos 6 meses (desde 2026-06-05); mais antigo que isso está desatualizado
- VTurb na janela: 26 vídeos; 0 desatualizados e 157 sem data confirmada
- VTurb: 10.0 h de 90.1 h estudadas (11.1%), 0.0 h inacessíveis registradas, status {'concluido': 2, 'em_andamento': 1, 'pendente': 23}
- Fontes: 16 no total; novas na semana: HyperFrames (HeyGen), Jonny Burger (criador do Remotion), Sapo (perfil no X, nome pela legenda automática), Manny Barbas (grafia soletrada no episódio), Andrei Lunevi (grafia pela legenda automática), Alanzord (grafia pela legenda automática)
- Notas: 12 de marketing, 3 de edição de vídeo
- Referências de edição: 30 (29 a examinar)
- Pendências: 15
  - Ler os posts recentes do Franklim Gui no X pelo navegador integrado e dizer se a thread abre no contexto completo
  - Localizar o podcast e os canais oficiais da Cartpanda e confirmar
  - Confirmar os perfis oficiais da Bia Feldman e participações verificáveis
  - Confirmar os 6 canais do YouTube (Luana Carolina, Kamily Rebs, Lona, Luiis, Arthur, Fael): quem é, nicho e o que vale estudar
  - Listar o conteúdo das 4 playlists da VTurb e marcar os cortes de entrevistas já registradas
  - Ler o repositório remotion-dev/skills (skill remotion-captions) no GitHub: github.com bloqueado na sessão na nuvem
  - VTurb: confirmar a data de publicação dos vídeos (aba Vídeos, mais recentes primeiro) até passar de 6 meses; só os da janela entram na fila
  - VTurb: estudar inteiro o episódio mais recente da janela e publicar o primeiro aprendizado com minuto
  - Edição: confirmar a data de publicação das 20 referências 'a confirmar' (as com mais de 6 meses saem das buscas) e examinar as mais úteis
  - Novidades: ler as outras fontes continuas (canais do YouTube, HyperFrames, Remotion) e o resto dos posts e respostas do Franklim Gui
  - Descoberta: avaliar Jason Fladlien (citado no VTurb #184, 46:02) e Lucas Leite (video de edicao com Claude Code) antes de registrar como fonte
  - Novidades: estudar o resto dos vídeos da janela de 6 meses do Luiis (12 desde 06/11, ex.: 47k em 1 mês, UGC em 2 min, produtos fora da Biblioteca, oferta sazonal), do Arthur Lui (ex.: 01/12 previsão 2027, 18/09 clonei oferta 42k, 10/09 criativos 530k, 25/08 lucro ao vivo), do Fael (03/11 nicho low ticket, 28/10 240k com um criativo) e do Lona; feeds RSS em youtube.com/feeds/videos.xml?channel_id=
  - Avaliar se Luana Carolina e Kamily Rebs continuam como 'continua': os vídeos da janela são de livros e desenvolvimento pessoal, sem operação de oferta
  - Novidades: Fael 'Lucrei 240 mil com um criativo' (ZmtBN65TmlM, 1:31) não tem transcrição; ver com legenda automática na tela ou desistir. Luiis 'produtos validados fora da Biblioteca' (mYpN8JI27qY, 19:38) não carregou o painel de transcrição; tentar de novo
  - VTurb #182: notas dos blocos 1:25-1:48 saíram com valores em reais corrompidos pelo shell (aparece R.000 / R00.000 no lugar de R$ X.000); conferir na transcrição local e corrigir os números na passada final
- Última execução ok: 2026-12-05T20:15:22-03:00 | próxima: 2026-12-05T21:07-03:00

## Rotinas

- **Acervo VTurb** (fila contínua em lotes (a cada hora das 14h às 23h, um lote de até 50 min de episódio)): operacional; última ok 2026-12-05T20:15:22-03:00 (agendador); próxima 2026-12-05T21:07-03:00
- **Novidades das fontes acompanhadas** (2x por dia (15h e 21h)): operacional; última ok 2026-12-05T19:39:44-03:00 (agendador); próxima 2026-12-05T21:23-03:00
- **Inteligência de edição de vídeo** (2x por semana (terça e sexta)): agendada, esperando a primeira execução disparada pelo agendador; última ok 2026-12-03T22:50:42-03:00 (manual); próxima 2026-12-08T15:37-03:00
- **Descoberta de novos players e fontes** (semanal (segunda) e durante os estudos): agendada, esperando a primeira execução disparada pelo agendador; última ok 2026-12-03T13:10:01-03:00 (manual); próxima 2026-12-07T16:43-03:00
