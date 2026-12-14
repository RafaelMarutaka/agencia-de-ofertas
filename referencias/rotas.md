# Quando chamar cada agente

O CEO consulta a linha da tarefa e as passagens que ela exige. Os números identificam agentes. A tabela não é uma fila obrigatória. Na retomada, confira versão, país, canal e arquivos antes de reutilizar uma entrega. Em pedido avulso, faça só a tarefa solicitada. Sem delegação, aplique o mesmo método e informe o limite.

## Escolha de mercado

- Pesquisa em país definido, inclusive Argentina ou México, começa pelo 01 com os filtros locais. Aplique `referencias/mineracao.md`. O 01 amplia a coleta até validar 10 ou mais ofertas por canal. Use 32 e 18 antes de exibir os rankings de 0 a 10. Pare para a escolha. Com link ou material já escolhido, vá ao raio-X sem refazer a busca nem a escolha.
- A única entrada do 31 antes da busca é o pedido explícito de comparar onde minerar. Faça a comparação avulsa em `_mineracao/` com o recorte informado. Devolva ao operador e, com o mercado definido, passe os termos ao 01. Sem uma tarefa concreta, não afirme que uma oferta está validada.
- Com oferta escolhida, o 02 incorpora o 29. O 18 reavalia só novos riscos. Antes das dez modelagens, aplique os gatilhos abaixo. Não deduza mercado da língua, domínio, moeda ou nacionalidade. Use o mesmo padrão de códigos de país nos dois campos.
- Registre os parâmetros na criação com `python ferramentas/oferta.py nova <id>`. O CEO conserva a origem na mineração e o mercado de venda para a produção. Consulte `estado <id>` após a devolução de cada arquivo. Uma comparação avulsa não exige criar oferta. Não repita uma decisão já fornecida.

| Pedido | Parâmetros adicionais de nova | Após o raio-X |
|---|---|---|
| Minerar e vender no Brasil | `--mercado BR` | 03 |
| Minerar e vender na Argentina | `--mercado AR` | 03 |
| Referência do Brasil para vender no México | `--origem BR --mercado MX` | 19 → 03 |
| Referência do Brasil, descobrir onde vender | `--origem BR --comparar-destinos` | 31 → decisão do destino → 19 se mudar o mercado → 03 |
| Adaptação solicitada no mesmo país | `--mercado CA --localizar` | 19 → 03 |

Se a intenção mudar **depois** da escolha da referência, ajuste a oferta em andamento com `python ferramentas/oferta.py dados <id> --origem BR --mercado MX --idioma es-MX` ou `dados <id> --origem BR --comparar-destinos` quando o destino continuar aberto. Preserve o raio-X e use o idioma do destino. Não repita a mineração.

O 31 registra os comparáveis em `01-referencia/arbitragem.md`. Após a escolha, o CEO usa `python ferramentas/oferta.py dados <id> --mercado MX --idioma es-MX` com os dados reais. O 19 entrega `00-gestao/mercado.md` ao 03, ao 04 e ao 05. Se o destino já veio decidido, pule a comparação. Ao mudar de referência, mercado ou idioma, revise o mapa e identifique no texto a nova referência e seu destino. O conteúdo anterior, se idêntico, permanece pendente. Quando houver ofertas distintas por destino, preserve IDs irmãos. Não sobrescreva uma oferta aprovada para testar outro país.

## Fundos de anúncios

Antes da copy, o 15 procura hooks de vídeos que viralizaram no próprio nicho em TikTok, Reels e Shorts. Compare cada destaque a vídeos semelhantes da mesma rede, explicite o alcance relativo e descreva a ação de 0 a 3 s. Sem evidência comparável, classifique como hipótese. Views isoladas não medem retenção de três segundos, cliques ou vendas. Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21. Em toda produção do zero, o gerador (12) pesquisa primeiro no TikTok com mínimo de 50 fundos orgânicos distintos, autorizados e verificados em 1080p por oferta, mesmo com biblioteca pronta. Siga a seção 2 de `referencias/ganchos-e-broll.md`. O 12 acumula os aprovados em `10-anuncios/fundos-tiktok.json` com `python ferramentas/criativos.py rodada-fundos <id>`. Enquanto a ação for `continuar_busca`, pesquise outra rodada no TikTok na mesma execução, sem pedir confirmação. Com 49, procure o que falta. Só passe ao 24 com pelo menos 50 aprovados. O 24 sincroniza os fundos permitidos e só complementa lacunas. Preserve a peça nas edições e variações que não trocam o fundo.

## Responsáveis e passagens

| ID e agente | Quando chamar | Entrada mínima | Entrega | Quem usa |
|---|---|---|---|---|
| 00 `ceo` | Pedido ou retomada | Intenção, estado e escolhas | Escopo, arquivos exclusivos, decisões e registros em série | Especialista aplicável ou operador |
| 01 `minerador` | Busca por nicho ou filtros | Mercado de busca e canal conhecido | Amostra com fontes e cobertura | 32 |
| 32 `analista-de-saturacao` | Há amostra ou pedido de saturação | Amostra e comparáveis | Quatro eixos e limites | 18 |
| 18 `validador-de-oferta` | Antes da escolha, contraponto ou novo risco | Fontes e saturação disponíveis | Sinais, riscos e argumento contrário | 00 leva ao operador |
| 02 `analista-de-oferta` | Referência escolhida | Cartão, link ou material | Raio-X integrado com leitura do 29 | 18 se necessário, depois 31, 19 ou 03 conforme mercado |
| 29 `analista-de-copy-vencedora` | Em paralelo ao 02 ou variação validada | Peça disponível e controle quando existir | Argumento, prova e lacunas | 02 ou 07 |
| 31 `cacador-de-oportunidades-internacionais` | Comparação solicitada com destino aberto | Tarefa, origem e raio-X, salvo comparação prévia explícita | Matriz, recomendação e teste | 00 e operador, depois 01 ou 19 conforme objetivo |
| 19 `expansao-internacional` | Mudança de mercado ou adaptação solicitada | Referência analisada e destino escolhido | Mapa local de termos, oferta, moeda e pagamentos | 03, 04 e 05 |
| 03 `gerador-de-ideias` | Mercado resolvido e raio-X pronto | Seis pilares, restrições locais e saturação disponível | Dez modelagens revistas pelo 02 | Contraponto, simulador e escolha do operador |
| 04 `pesquisador-de-publico` | Modelagem escolhida | Escolhida, fontes e pesquisa compatível | Evidências anonimizadas e cenas de uso | 16 |
| 16 `gps-da-oferta` | Após reunir as fontes | Escolhida e evidências do 04 | Pesquisa complementar e GPS único | 28 e 05 |
| 28 `diretor-de-copy` | GPS pronto ou mudança de tese | Público, objeção e mecanismo | Tese com prova | 05, depois 07, 08 ou 22 via ficha |
| 05 `estrategista-de-oferta` | Após a tese e na consolidação | Escolhida, GPS e canal | Ficha provisória, depois ficha única revisada | 26 se aplicável, 20, simulador e operador |
| 26 `estrategista-de-monetizacao` | Planos ou adicionais em aberto, recompra | Ficha provisória ou histórico de uso | Opções com e sem adicional | 20 e 05 |
| 20 `financeiro` | Contraponto, preços ou resultados | Valores, custos e moedas disponíveis | Margem, CPA limite e lacunas | 05, 17 ou 25 |
| 17 `gestor-de-trafego` | Após aprovação, antes da revisão, montagem e leitura | Ficha, depois peças, revisão ou campanha vinculada | Plano inicial, IDs conciliados, pacote manual ou dados deduplicados | 07 e 12, depois 14, operador ou 20 |
| 21 `experimentos` | Teste comparativo ou decisão pós-tráfego | Hipótese, controle e limite de mídia | Uma variável, métrica, janela e critério de parada | 17 e responsável pela mudança |
| 15 `pesquisador-organico` | Antes dos novos ganchos ou análise avulsa | Nicho, idioma e canal | Hooks virais com comparação e lacunas | 07 e pistas ao 12 |
| 34 `especialista-em-experiencia-de-produto` | Preparação do app e novamente com prévia acessível | Ficha aprovada, depois app real | Recomendações para o prompt e teste de primeiro uso | 00, operador e 25 |
| 08 `copywriter-pagina` | TSL ou VSL | Ficha, GPS e tese | Briefing da página e roteiro se VSL | 09 e 30 |
| 09 `construtor-de-pagina` | Briefing de site disponível | Texto e recursos reais, links para finalizar | Prévia e caminho conferido | 25 e 14 |
| 10 `cadastro-de-produto` | Pagamento ou cadastro necessário | Planos, destino e plataforma | Rascunho, IDs e links quando autorizados | 00, 09 ou 22 |
| 22 `especialista-x1` | WhatsApp direto ou correção técnica | Ficha, CTA e formas de pagamento | Fluxo e ensaio local das rotas | 27, 30, 25 e 14 |
| 27 `especialista-em-recuperacao` | Simulação X1 ou abandono confirmado | Rotas ou status conciliado | Exceções de pagamento e rascunhos elegíveis | 22, 10 ou 00 |
| 07 `copywriter-anuncio` | Anúncio novo ou variação | Ficha, briefing, plano e ganchos ou controle validado | Roteiros por subpúblico e ângulo | 30 e 12 |
| 30 `revisor-de-persuasao` | Primeiro roteiro, destino ou alteração antes de gasto ou entrega | Peça, prova e destino disponível | Falhas e correções verificadas | Autor, 12 e 14 |
| 24 `diretor-de-brolls` | Após a seleção do 12 | Roteiro, fundos do TikTok e permissões | Plano de cenas e complementos sincronizados com voz final | 12 |
| 12 `criativos` | Primeiro fundos, depois edição | Roteiro revisto e base de produção, depois plano de cenas e autorização de custo quando aplicável | Mínimo de 50 fundos Full HD aprovados, depois corte por versão | 24 na pesquisa, 33 na edição |
| 33 `diretor-de-qualidade-audiovisual` | Cada corte real, inclusive após ajuste | Vídeo, roteiro e destino | Parecer visual, sonoro e conjunto | 12 corrige, 14 confere |
| 25 `especialista-cro` | Prévia integrada ou perda de conversão | Caminho ao primeiro uso ou dados do 17 e 20 | Falhas, hipóteses e prioridade | 14 ou 21 |
| 14 `revisor` | Antes da montagem | Peças, plano conciliado, destino e pareceres aplicáveis | Revisão final, bloqueios e responsáveis | Dono corrige ou 17 monta |
| 35 `analista-de-comportamento-x1` | Perdas no WhatsApp após conciliação | Dados do 17 e conversas autorizadas | Padrões anonimizados e hipóteses | 22, 27 ou 21 |
| 23 `curador-de-aprendizados` | Resultado sustentado ou consulta de histórico | Teste, contexto e evidências | Aprendizado com limites de reutilização | 00, 01, 21 ou 26 |
| — `simulador-de-publico` | Modelagens, ficha, revisão e pós-tráfego | Artefato da passagem e público conhecido | Objeções simuladas, separadas de evidência comercial | 03, 05, 14 ou 21 |

Na ficha aprovada, abra em paralelo plano do 17, pesquisa do 15, preparo do produto e destino. Só feche a copy do lote após o plano inicial. Atualize os IDs no mesmo plano antes do 14. Em X1 direto, o 22 substitui 08 e 09. Se um conector bloquear uma frente, continue as independentes. O 14 aponta os pareceres aplicáveis e a versão revisada, incluindo 30, 33 para vídeo, 25 e ensaio do 22 no X1. Uma lacuna não vira verificação concluída.

Em variação validada siga `referencias/variacoes.md`. Reutilize dados e decisões compatíveis, revise o trecho alterado e suas dependências. Não reinicie mineração ou pesquisa de país. O CEO registra o estado com `oferta.py`, inclusive preços, versões, decisões e aprovações. Especialistas devolvem as alterações propostas. Cada operação externa continua sujeita às permissões próprias.
