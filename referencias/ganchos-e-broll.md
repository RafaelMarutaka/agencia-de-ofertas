# Da pesquisa viral à edição

Para cada abertura selecionada em `organico.md`, registre o princípio dominante da seção C de `referencias/cinco-classicos.md` e a hipótese de atenção. Preserve o link, a abertura e as métricas originais. Na coleta bruta em `organico.json` a classificação é opcional. Ao usar `principio_hook` inclua `hipotese_hook`. Viralização não prova conversão.

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior.


O chat principal coordena. Na criação nova, a pesquisa começa com a ficha aprovada e corre em paralelo com o briefing e o plano de mídia. O copywriter lê o resultado antes de fechar os hooks. Na edição avulsa preserve os originais e aplique a regra de vídeo à nova versão. Na variação de peça validada prevalece `referencias/variacoes.md`. Só pesquise outra abertura ou outro fundo se essa for a variável em teste.

## Regra de vídeo para toda peça

Vale para criação, edição, variações, cada hook de VSL, White, Black e todos os mercados. Dê prioridade a esta regra sobre sugestões de cenas ou imagens nas referências de produção.

- **Abertura em movimento desde 0 s.** Escolha um trecho que já comece com ação visível do nicho. Exemplo para costura pet, uma tesoura já cortando o tecido na curva do molde. Corte qualquer pausa inicial. Não abra com capa, foto, cartela, tela parada, mockup, fade do preto, montagem de imagens ou animação de foto. Legendas sobre a ação são permitidas.
- **Vídeo é a base da peça inteira.** Use ação também no corpo e mantenha a demonstração ou o contexto visual até o CTA. Um clipe curto seguido de slides não atende. Imagens servem só de apoio após o gancho, como uma prévia do produto sobre vídeo. Zoom, transição, música, legenda ou exportar fotos em MP4 não criam ação. Não gere anúncio só de imagens nem entregue um anúncio estático para completar o lote.
- **Se faltarem vídeos, faça a busca online da seção 2 antes de propor IA.** Se não houver material, avance no roteiro e na seleção, registre as falas descobertas e deixe a peça pendente. Não feche o vídeo com imagens substitutas. Sem mudar o original, ajuste aberturas paradas nas variações e anote a mudança para preservar a interpretação do teste.
- **Revisão por ID.** Antes da entrega, aplique a Revisão audiovisual abaixo, inclusive a abertura no mudo desde 0 s. Em `criativos.md`, registre a ação de abertura e os clipes usados no corpo com seus tempos. O revisor devolve qualquer peça fora da regra ao diretor e ao editor. Sem reprodução ou evidência de movimento, marque a conferência como pendente.

## 1. O que prende a atenção

Antes da copy, o 15 procura hooks de vídeos que viralizaram no próprio nicho em TikTok, Reels e Shorts. Compare cada destaque a vídeos semelhantes da mesma rede, explicite o alcance relativo e descreva a ação de 0 a 3 s. Sem evidência comparável, classifique como hipótese. Views isoladas não medem retenção de três segundos, cliques ou vendas. Para cada rede mostre o vídeo, a mediana das visualizações dos comparáveis e o múltiplo, com links dos controles, perfil, nicho e janela. Priorize destaques claros e repetição do padrão em perfis independentes. Assista ao começo no mudo e com áudio. Identifique a primeira imagem, a primeira fala, o motivo provável de parar a rolagem e o que adaptar. Não limite o alcance dos hooks a 300 mil. A lista `aberturas_acima_da_mediana` ordena pistas e exige verificação humana. Acima da mediana, por si só, não significa viral.

O pesquisador salva a amostra em `10-anuncios/organico.json` na pasta privada da oferta. Use uma lista de objetos como o esquema abaixo. Preencha o link com a página real do vídeo e os campos com o que conseguiu verificar.

```json
[{
  "plataforma": "TikTok", "url": "<link direto>", "autor": "<perfil>",
  "mercado": "<mercado>", "publicado": null, "consultado": "<data ISO>",
  "views": null, "mediana_views_comparaveis": null, "likes": null, "comentarios": null, "compartilhamentos": null,
  "seguidores": null, "retencao": null, "duracao_s": null,
  "abertura": "<ação vista nos primeiros três segundos>"
}]
```

Use contagens inteiras sem separadores, null para números ocultos e um campo de observações para estimativas. Execute `python ferramentas/criativos.py ranking <id>`. O comando lê o arquivo local e separa as plataformas, com até dez líderes por visualizações e dez por curtidas. Remove links repetidos, calcula curtidas por visualização, visualizações por seguidor e interação observável quando há dados completos. Um vídeo sem métricas suficientes fica fora do respectivo ranking. Não misture percentuais calculados com conjuntos diferentes de métricas.

Para o relatório final `10-anuncios/organico.md`, compare as duas listas. Priorize coincidências, exemplos pertinentes à oferta e padrões recorrentes em perfis distintos. Mostre também um destaque relativo ao tamanho do perfil sempre que relevante. Informe o tamanho da amostra e as fontes inacessíveis. Um top da amostra não representa toda a plataforma.

### Engenharia reversa dos vídeos de destaque

Para os destaques reproduzíveis, compare com pelo menos uma peça comum do mesmo perfil, tema e época quando disponível. Separe alcance absoluto, interação e desempenho frente aos pares. Não compare contagens brutas de plataformas distintas como se fossem a mesma métrica. Sem comparação suficiente classifique como referência isolada.

No relatório `10-anuncios/organico.md`, marque tempos reais do que assistiu, até o fim quando disponível. Use estas janelas como guia, encurtando ou adaptando ao corte. Não preencha intervalos ausentes.

| Tempo | Observar | O que levar ao roteiro original |
|---|---|---|
| 0 a 1 s | Primeiro movimento e contraste com o feed | Ação filmável do próprio nicho |
| 1 a 3 s | Reconhecimento, fala e pergunta | Quem se identifica e por que continuaria |
| 3 a 7 s | Ponte, progressão e mudança de plano | Frase que liga a curiosidade à tarefa |
| 7 a 15 s | Demonstração, recompensa ou adiamento | O que mostrar e quando entregar a resposta |
| Restante | Ritmo, cortes, som, desfecho e CTA | O que retirar, adaptar e testar no destino |

Compare o que aparece também nas peças comuns. Não atribua sucesso a um elemento compartilhado sem contraste. Entregue ao 07 uma hipótese de atenção, explicação rival e versão própria com ação, fala, demonstração e CTA. O 24 trata os direitos separadamente. Não copie roteiro, identidade, áudio ou vídeo.

Para cada referência selecionada, descreva o primeiro quadro, o movimento, o sentido da primeira frase, o texto em tela, a virada até 3 s, a curiosidade aberta e como ela é resolvida. Separe observação de interpretação. O copywriter transforma a hipótese em abertura própria para o idioma, o canal e o ângulo escolhidos. Registre no ID do anúncio o link de inspiração e o que foi adaptado. Preserve um hook por ângulo no primeiro teste, salvo formato solicitado. Para decidir escala, confronte retenção, custo e compras conciliadas conforme `referencias/analise-integral.md`.

Exemplo de adaptação para moldes de roupa pet. Se a referência começa comparando dois tamanhos, abra com uma mão puxando a fita métrica sobre dois moldes próprios. Pergunte “Qual medida muda o tamanho da roupa do seu cachorro?”. Mostre a resposta usando o produto real. A narração, o texto e o vídeo de terceiros ficam fora do anúncio.

## 2. Pesquisa de fundos pelo gerador de criativos

1. Após revisar o roteiro, o chat principal chama o 12 com a voz escolhida e a base BR ou LATAM. Em toda criação nova, pesquise **primeiro no TikTok**, mesmo com banco próprio completo. O 15 entrega pistas. Só conte vídeos cuja cena foi reproduzida e conferida. Na mesma oferta, compartilhe o banco entre ângulos, White e Black. Não faça uma coleta por anúncio nem troque o fundo de um controle validado.
2. Mínimo de **50 vídeos orgânicos distintos do TikTok por oferta**, todos utilizáveis. Comece com 60 a 80 candidatos e amplie até completar 50 aprovados. Descarte duplicatas visuais, mesmo com arquivos diferentes. Busque ações, problemas e resultados em linguagem local e internacional. Use `python ferramentas/criativos.py buscar "<ação>"` para gerar links, abra o TikTok no navegador e inspecione cada trecho. A geração de URLs sozinha não constitui pesquisa. Reaproveite links pertinentes sem duplicar IDs. Varie criadores, enquadramentos e etapas da tarefa.
3. Prefira cenas de pessoas reais em ação, verticais 9:16, sem texto, marcas ou logos. **Nunca use fundo do TikTok do mesmo país onde o anúncio vai rodar.** Campanha no México usa vídeo do Brasil e de outros países; campanha no Brasil usa vídeo de fora do Brasil. É assim que o público não reconhece a cena. Para fundos, prefira material de até 300 mil views quando compatível com o mercado. Não descarte cena melhor por um limite automático. Uma boa cena para Reels é hipótese de atenção. Popularidade não garante desempenho pago.
4. Para cada candidato, baixe a melhor versão disponível em pelo menos 1080p e inspecione uma prancha a um quadro por segundo e os quadros do trecho em tamanho real. Verifique foco, luz, estabilidade, ação e ausência de textos, legendas, logos e marcas. Corte trechos limpos e coerentes. Faça uma prévia do banco, separando descartes e motivos. Marque `limpo` e `qualidade_aprovada` somente após assistir. O chat principal abre a fase com `python ferramentas/oferta.py fase <id> fundos-tiktok em_andamento`. Ao retomar, confira o saldo com `python ferramentas/criativos.py fundos <id>` se já existir `10-anuncios/fundos-tiktok.json`. Preserve esse banco acumulado. O 12 grava somente os resultados da rodada atual em `10-anuncios/rodada-fundos.json`, inclusive se a lista de vídeos vier vazia. Registre as buscas efetuadas e a seleção visual separadamente. Marque `uso_comercial` como verdadeiro quando o vídeo vier de outro país, não for de concorrente e a cena estiver limpa; falso quando for do país da campanha, de concorrente ou com marca em cena. Exemplo de estrutura com campos a substituir:

```json
{
  "buscas": [{"termo":"<consulta real>", "data":"<AAAA-MM-DD>", "resultado":"<cobertura ou bloqueio observado>"}],
  "videos": [{"url":"https://www.tiktok.com/@perfil/video/123", "acao":"<cena assistida>", "angulo":"A1", "views":null, "conferido":true, "uso_comercial":true, "pais_origem":"<país do vídeo, diferente do país da campanha>", "arquivo":"biblioteca-cenas/nicho/fundo.mp4", "inicio_s":0.5, "fim_s":3, "limpo":true, "qualidade_aprovada":true}]
}
```

5. O 12 executa `python ferramentas/criativos.py rodada-fundos <id>` após cada busca. O comando mescla os resultados por ID, salva o progresso e mede os arquivos. Só contam vídeos distintos de outro país, com trecho útil, revisão visual e resolução suficiente. Confira a ação devolvida e execute-a na mesma sessão.

   - `continuar_busca` → mantenha `em_andamento`. Use `faltam`, `pendencias` e `proxima_busca` para abrir novas buscas reais no TikTok. Troque termos, criadores, idioma e enquadramento conforme o nicho. Substitua só o arquivo da rodada, rode o comando e repita até alcançar 50. Não há limite de rodadas. Com 49 aprovados, conserve os 49 e busque o último. Uma rodada vazia, repetida ou só com rejeições pede outra busca. Não pare para perguntar ao operador.
   - Se o 12 devolver um resultado parcial, o chat principal retoma com o 12 a partir do banco salvo. Não encerre por saldo insuficiente. Diante de indisponibilidade temporária, respeite a espera indicada pela plataforma. Só pause por impedimento real que impossibilite novas buscas permitidas, como acesso exigido ou indisponibilidade persistente. Registre o motivo e o saldo e retome do mesmo banco assim que o acesso voltar. Não repita em ciclo uma consulta que exige intervenção.
   - `concluir` → com 50 ou mais aprovados, o chat principal registra `python ferramentas/oferta.py fase <id> fundos-tiktok concluida`. Se a revalidação voltar a indicar `em_andamento`, retome a coleta. Banco genérico e cenas geradas não substituem os 50.

6. Só então o 24 monta o plano, priorizando os trechos da seleção. Para cada fala sem cobertura, anote o motivo, tente nova busca no TikTok e recorra às alternativas abaixo. Diferencie fundo orgânico, material próprio, demonstração real e B-roll complementar. Fontes alternativas não entram na contagem dos 50. Consulte o índice do nicho com `python ferramentas/dados.py cenas`. Demonstre o produto com arquivos reais do operador.

- Para cada lacuna, pesquise na internet. **TikTok primeiro**. Use a ação, o objeto e o contexto do nicho no idioma do mercado. Exemplo de consulta para a Argentina, `cortando molde ropa para perro`. `python ferramentas/criativos.py buscar "cortando molde ropa para perro"` gera os links em ordem de busca, sem chave. Abra os resultados no navegador. Aproveite a pesquisa do agente 15 quando já cobrir a cena.
- Prefira vídeos relevantes com bom desempenho observável na amostra da seção 1. Confira a ação no vídeo e anote link, métricas visíveis, data, trecho e país de origem. Um viral é pista de atenção, não comprova vendas. Material de concorrente fica fora. Vídeo do TikTok do país onde a campanha vai rodar fica fora.
- Se o TikTok bloquear o acesso ou a ação não aparecer, registre a lacuna e siga com Reels, Shorts, Pexels, Pixabay e Mixkit. A regra de país vale só para o TikTok; Reels, Shorts e bancos grátis podem ser de qualquer país. Não dependa de login para avançar nas outras fontes. Pesquise por ação, objeto e enquadramento em inglês e no idioma do mercado. Se a página mudar, use a busca do próprio site. Confira a página individual, o crédito exigido, a licença aplicável ao ativo e o uso comercial pretendido antes de baixar. Não presuma que todo item de um banco é livre. Descarte itens editoriais, patrocínios, marcas destacadas, falsa recomendação pessoal ou restrições incompatíveis. Registre dúvidas como pendências.
- Exemplo de busca para “costure a primeira peça” com `sewing machine needle close up`. Para “veja o caimento”, use `dog wearing sweater walking`. Uma foto genérica de um cachorro não demonstra o caimento do molde vendido.
- Para uma peça, cubra as falas e evite baixar material sem uso. Prefira vertical 9:16, nítido, iluminado e com espaço para legenda. Confira o trecho inteiro e os cortes. Rejeite texto, marca d’água, logos, baixa resolução e duplicatas visuais. Use uma prancha a 1 quadro/s para triagem. Retire o áudio original e use trechos de 1,5 a 3,5 s conforme a fala. Em horizontal, preserve a ação e use fundo desfocado quando necessário.
- Se ainda faltar um clipe, proponha uma gravação própria ou vídeo gerado com ação visível. Só gere mídia paga após estimativa por lote e aceite, conforme `referencias/video-ia-economia.md`. Apenas com créditos use 720p, até 15 s por cena e modelo caro só para UGC.

## 3. Entrega e conferência

Mantenha os arquivos na biblioteca privada por nicho ou na oferta. Atualize o `indice.md` do nicho com descrição, origem, país, hash, duração e usos. Em `10-anuncios/broll/plano.md` associe ID, frase, tempo na narração, ação, fonte, corte, qualidade, aprovação e eventuais lacunas. Pré-seleção, descarte e mídia gerada ficam separados dos clipes de banco ou próprios aprovados.

Em `10-anuncios/broll/manifesto.json` salve uma lista dos clipes próprios, de banco ou de redes sociais. Em `pais_origem` registre o país do vídeo do TikTok (diferente do país da campanha) ou, para outra fonte, o nome do banco ou da rede. Use caminhos relativos à raiz de dados privados. Exemplo de estrutura para substituir pelos metadados reais:

```json
[{
  "peca": "A1-G1", "fala": "Costure a primeira peça",
  "arquivo": "biblioteca-cenas/costura/agulha.mp4",
  "origem": "<página individual ou material próprio>",
  "autor": "<autor>", "pais_origem": "<país do vídeo, diferente do país da campanha>",
  "conferido_em": "<AAAA-MM-DD>", "uso_comercial": true,
  "inicio_s": 1.5, "fim_s": 4.0
}]
```

Rode `python ferramentas/criativos.py conferir <id>` antes de editar. O comando usa ffprobe para conferir vídeo, dimensões e intervalos. O SHA-256 identifica arquivos idênticos. Reuso entre peças é permitido e deve aparecer no plano. A correspondência visual e a origem fora do país da campanha são verificadas pelo diretor e pelo revisor. Sem ffprobe, deixe a aprovação técnica pendente. Não inclua mídia duvidosa.

O chat principal registra com `python ferramentas/oferta.py fase <id> organico concluida` após conferir o relatório, inclusive se parcial com lacunas descritas. Para B-roll, use `fase <id> broll em_andamento` e depois `concluida` quando o plano cobrir as cenas. Em edição com vídeo suficiente e sem novos fundos ou quando a etapa for dispensada, use `nao_se_aplica --nota "motivo"` na etapa correspondente. Para entregas incompletas registre o que falta. Nenhum bloqueio de rede autoriza inventar dados ou gastar créditos.

## Revisão audiovisual

Reaproveite a inspeção no revisor final. Use reprodução nativa por faixa ou, com FFmpeg e ffprobe locais, rode `python ferramentas/revisao_av.py CORTE PASTA_NOVA`. A pasta privada recebe mudo.mp4 e som.wav. O original é a terceira versão. O utilitário extrai a primeira faixa de cada tipo e não avalia qualidade. Se houver mais de uma faixa de áudio, confira a faixa usada na publicação. Sem reprodução, com formato incompatível ou sem capacidade de ouvir, indique exatamente o que ficou pendente.

1. **Vídeo inteiro no mudo.** Comece em 0 s. Registre a ação inicial, a tarefa que se entende, o resultado visível e o destino. Em celular, simule a sobreposição dos controles de cada posicionamento. Examine cortes, leitura da legenda, tamanho da amostra, B-roll genérico, identidade, mãos, continuidade e efeitos que encobrem a prova.
2. **Som isolado.** Sem olhar o vídeo, transcreva a promessa percebida, a ação e o CTA. Confira pronúncia e moeda locais, pausas, respiração, monotonia, cortes de palavras, ruído e música competindo com a voz. Em peça muda intencional e aprovada, justifique a dispensa. Se a voz esperada faltou, sinalize falha.
3. **Corte completo.** Confirme sincronia de fala e legenda, troca de cenas, coerência entre voz, imagem, oferta e destino, e uso da versão correta. Compare o que cada canal comunicou. Faça a conferência para cada variante entregue, inclusive no reaproveitamento de corpo.

Por ID e versão entregue **intervalo mm:ss.s | modo | observação verificável | impacto | menor ajuste | reteste**. Falta de vídeo real, fundo do país da campanha, demonstração falsa, preço divergente ou mensagem essencial ilegível impedem liberar o trecho. Diferencie defeitos de preferências. Se trocar a narração ou a fonte do corte, refaça os modos afetados. Não gere novas mídias pagas sem estimativa e autorização.

### Arquivos e famílias visuais

O 12 registra `familia_visual` com a situação mostrada, por exemplo “dividir o custo entre potes”. O 24 anota também quem aparece, a ação inicial e o argumento de áudio. Cinco tomadas da mesma receita podem ser cinco arquivos distintos e uma família. O resumo dos aprovados separa `aprovados`, `familias_visuais` e `sem_familia`. Classifique pendências antes de falar em diversidade. A meta continua sendo 50 arquivos aptos do TikTok por oferta nova. Com 49, continue a busca.
