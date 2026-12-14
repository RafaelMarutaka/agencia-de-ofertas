## Etapa 0: preparação (silenciosa, antes da busca)

1. Ler o `CLAUDE.md` do repositório e `python ferramentas/oferta.py lista` + `ofertas/_mineracao/`, pra saber o que já foi minerado, que ofertas já rodam e o que foi descartado. Rode `python ferramentas/mineracao.py vistas` e ponha a lista em `ja_vistas` no JSON: o que já foi apresentado não volta, salvo pedido do operador (aí marcado "já minerado em <data>" com o que mudou).
2. Oferta da agência: se veio de `/nova-oferta`, já existe `ofertas/<id>/` (o id vem no pedido). Se a skill foi chamada sozinha e o operador escolher uma referência, criar a oferta na hora da escolha: `python ferramentas/oferta.py nova <slug> --entrada nicho "<nicho>" --mercado <BR|MX|...>`.
3. Ferramentas:
   - Biblioteca de Anúncios: `ads_library_search` do conector Meta Ads. Sem ela, navegador.
   - Navegador: o próprio do Claude desktop (`Claude_Browser__*`); o navegador logado do operador (`privado/config.json > operador.navegador_logado`) só quando precisar de login ou quando o navegador do Claude for bloqueado; nunca o Chrome. Página sem login e nenhum navegador do Claude: `playwright-cli`.
   - Download de vídeo: `yt-dlp` no PC do operador. Na nuvem costuma não ter.
   - A nuvem não abre `*.netlify.app` e às vezes bloqueia TikTok: abrir pelo PC dele. O que não der vira "não consegui ver". Nunca travar a mineração por uma fonte.
4. Registro: com oferta, registre uma vez após o briefing com `python ferramentas/oferta.py fase <id> referencia em_andamento --agente minerador --canais-mineracao x1 tsl vsl` usando apenas os canais pedidos; sem oferta, só salve em `ofertas/_mineracao/`.

## Etapa 2: plano de busca

Ler `references/palavras-chave.md`. Resumo do que importa:

- Combinar **um termo de formato + um nicho + (às vezes) um termo de oferta ou domínio de página**.
- Em low ticket, incluir algumas buscas só pelo termo de formato, sem nicho ("guia visual", "fichas de consulta", "fórmulas prontas", "configurações prontas", "resumos ilustrados"), pra achar concepção nova em qualquer nicho (filtro de concepção).
- A lista é só partida. No máximo 1/3 do ranking vem de busca de cabeça; o resto da busca funda de `referencias/mineracao.md` (cauda longa, bola de neve por anunciante e domínio, construtores sem nicho, exterior, orgânico). Registre `origem` em cada oferta.
- Use a matriz da agência conforme `referencias/mineracao.md`. Execute rodadas, pagine e explore novos anunciantes enquanto faltar oferta. Uma busca de páginas pode abastecer TSL e VSL após verificar cada destino. Pesquise X1 em separado. Reutilize a aba de inspeção e salve o progresso.
- Busca sempre no idioma do país. Localize os termos no idioma do público; tudo que volta pro operador é traduzido.
- Mid e high ticket: trocar boa parte dos termos de formato e oferta pelos da seção 5.10 do arquivo.
- Data no radar: somar o termo da data às buscas.
- Registrar cada busca (termo exato, tradução, país, idioma, data, nº de resultados, inclusive "0 resultados").

## Etapa 3: mineração na Biblioteca de Anúncios

Ler `references/sinais-e-pontuacao.md` e `references/links-biblioteca.md`.

Pra cada busca: país do mercado, só anúncios ativos.

**Uma oferta por linha.** Quando uma página anuncia vários produtos, separar cada oferta (produto + destino) ANTES de contar anúncios, duplicação ou dias no ar e antes de dar nota. Anúncios de produtos irmãos nunca somam pro mesmo achado; o irmão vira outra linha (ou "produto irmão" no cartão). Abrir os anunciantes que parecem da faixa pedida e consultar todos os anúncios ativos da página (`view_all_page_id`) pra contar de verdade. Anotar por anunciante os campos listados em `sinais-e-pontuacao.md` (produto separado dos irmãos, ativos, duplicação, dias no ar mínimos, variações, páginas espelho, países e moedas, botão e destino, preço, formato, nicho, público, alcance quando houver, links).

Nenhum anunciante aparece em tabela, ranking, raio-x, comparável ou base sem o link da página na Biblioteca. Sem page_id: escrever "não consegui ver o page_id" e dar o link da busca que achou o anúncio.

Abra o destino de cada oferta. Registre o percurso e a liberação da compra conforme `referencias/mineracao.md`. Use os anúncios ativos distintos desse produto, país e canal. Acompanhe os déficits com `python ferramentas/mineracao.py conferir <arquivo.json>`. Aplicar os descartes imediatos da faixa de ticket (estão em `sinais-e-pontuacao.md`).

Em cada busca, olhar também a lista ordenada pelos mais recentes: anunciante com poucos dias e o selo "baixo volume de impressões" é indício de oferta começando a rodar. Abaixo dos mínimos, fica fora da classificação e das cotas. Entra como **Observado** (o selo e a data) e nunca como prova de que vende.

## Etapa 4: sinais fora da Biblioteca

Pular se o operador marcou "só a Biblioteca". A Biblioteca mostra quem anuncia; o orgânico mostra se o público procura sozinho. Os dois juntos pesam muito mais que um.

- TikTok, Shorts, Reels: 6 a 12 buscas no idioma do mercado; vídeos dos últimos 60 dias com views pelo menos 10x os seguidores do perfil (régua da agência). Vários perfis estourando no mesmo tema = demanda.
- Comentários pedindo o material ("vende o PDF?", "¿cómo puedo adquirir?"): contar nos 3 a 6 vídeos mais vistos, guardar até 10 frases com link, traduzidas com "(tradução)".
- Google Trends (12 meses e 5 anos), autocomplete do Google, YouTube e TikTok, marketplaces de digital.
- Download com `yt-dlp` só se o operador pediu ou se a profundidade vai até a ficha, e só como referência interna.

Detalhes, campos a anotar e a tabela de sinais (fraco, bom, forte, e a régua de médio e high ticket) estão em `references/sinais-e-pontuacao.md`. A régua é heurística da agência, não fato do mercado: escrever assim no relatório.
