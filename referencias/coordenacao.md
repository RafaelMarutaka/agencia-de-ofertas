# Operação em um chat

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior. Para anúncio falado novo, aplique `referencias/producao-hd.md` e `referencias/modelo-hook-aida.md` antes das alternativas abaixo. Padrão White e Black obrigatório quando o operador não indicar outra estrutura: AIDA, hook de até 10 s, demonstração, CTA 1, nova descoberta do produto principal sem bônus e CTA final. Os dois CTAs usam o botão do destino. O 07 registra `10-anuncios/roteiros.json` e confere com `python ferramentas/criativos.py copy <id>`. O 30 revisa a fala e a prova antes dos gastos.


Abra o Claude Code na raiz confiável do projeto. A configuração de projeto seleciona ceo. Se a sessão não honrar essa configuração, use `claude --agent ceo`. Em /agents confira os nomes registrados. O CLI da agência é executado da raiz com Python 3.12+.

## Caminhos privados

Resolva `python ferramentas/dados.py pasta` antes de gravar. O retorno é a pasta absoluta das ofertas. Em todos os textos do projeto, `ofertas/<id>/` significa uma subpasta desse retorno, inclusive ao passar caminhos para scripts. O modelo versionado fica em `ferramentas/modelos/oferta/`. A mineração avulsa usa a subpasta `_mineracao/` do diretório privado de ofertas. Obtenha a biblioteca de cenas com `python ferramentas/dados.py cenas`. A conta fica em AGENCIA_DADOS/privado/config.json. O padrão local é a pasta Agencia de Ofertas - Dados na home. Peça acesso ao diretório externo se a sessão restringir leitura ou escrita. Não grave dados reais no clone como alternativa.

Use um ID estável por oferta e mercado. Para comparar, crie IDs irmãos por mercado e canal e registre a ligação como decisão. Não some moedas. Configure separadamente país, idioma, moeda de venda, da mídia e de recebimento e fuso IANA da conta. Não deduza idioma dos EUA nem moeda de uma região. Não use ticket convertido como validação.

## Coordenação

Antes de distribuir, consulte a linha aplicável em `referencias/rotas.md` para gatilho, entrada, entrega e destinatário. Mineração em país definido começa pelo 01. Só compare países antes da busca se o pedido for escolher onde minerar. Para adaptar uma referência, resolva o mercado depois do raio-X e antes do 03.

Antes da copy, o 15 procura hooks de vídeos que viralizaram no próprio nicho em TikTok, Reels e Shorts. Compare cada destaque a vídeos semelhantes da mesma rede, explicite o alcance relativo e descreva a ação de 0 a 3 s. Sem evidência comparável, classifique como hipótese. Views isoladas não medem retenção de três segundos, cliques ou vendas. Em toda produção do zero, o gerador (12) pesquisa primeiro no TikTok com mínimo de 50 fundos orgânicos distintos, autorizados e verificados em 1080p por oferta, mesmo com biblioteca pronta. Siga a seção 2 de `referencias/ganchos-e-broll.md` e registre `10-anuncios/fundos-tiktok.json` antes do plano do 24. O 24 sincroniza os fundos permitidos e só complementa lacunas. Preserve a peça nas edições e variações que não trocam o fundo.

- Novo pedido de pesquisa → minerador. Com briefing parcial, mostrar os filtros preenchidos para revisão. Se já autorizou a busca com aqueles filtros, siga. Link escolhido → analista-de-oferta. Retomar → /oferta. Desempenho → /trafego. Variações → referencias/variacoes.md, sem briefing de criação.
- Busca por nicho → 01 fornece amostra ao 32 → validador-de-oferta confere as evidências e o relatório de `ferramentas/mineracao.py` por canal conforme `referencias/mineracao.md`. Mostre ao menos 10 ofertas por canal com nota de 0 a 10. Operador escolhe. Analista-de-oferta faz o raio-X. Gerador-de-ideias e analista comparam as dez modelagens pelo método. Operador escolhe. 04 prepara as fontes. Só o 16 escreve coleta e GPS, acrescentando o apoio recebido do 04.
- Na referência escolhida, `analista-de-copy-vencedora` (29) devolve ao 02 a lógica da peça em paralelo aos seis pilares. Sem peça acessível, use apenas o material disponível e indique o limite. O 03 mostra função e demonstração proposta nas dez opções antes da escolha.
- Após o GPS, `diretor-de-copy` (28) entrega a tese ao 05. O estrategista incorpora na ficha, e 07, 08 e 22 recebem a mesma versão aprovada. Se a ficha antiga não contiver a tese, derive-a no briefing sem mudar o aprovado.
- Estrategista-de-oferta reúne ficha, financeiro confere limites e o operador aprova. Só então permitem-se produção e plano. O entregável real permanece com o operador. O roteiro para produzi-lo pode andar em paralelo.
- Distribua tarefas com a ferramenta Agent usando o name real. Informe ID, pasta absoluta, mercado, etapa, versão, canal, escolhas, fontes, arquivo exclusivo, critérios e operações vedadas. Cada especialista devolve o caminho conferido, evidências, limitações e eventuais opções pendentes. O CEO registra as alterações do índice em série com oferta.py. Se a ferramenta não estiver disponível, informe a limitação e use o método local sem alegar delegação.
- Após a ficha, avance em paralelo com plano de mídia, referências orgânicas, briefing de produto e prévias. Para sites, 08 e 09 cuidam do texto e da construção. Para WhatsApp direto, 22 prepara a conversa no lugar da página. 10 trata o pagamento quando necessário. Para a fase checkout do X1 registre a revisão do fluxo e da forma de pagamento, sem criar checkout fictício.
- Na criação nova, o CEO apresenta White/Black e o formulário escolhido. Registre a rodada em 00-gestao/briefing-<rodada>.md. Envie o mesmo arquivo ao 07 e ao 12. Só refaça o formulário se mudar de voz ou de rodada. Ao variar use a exceção própria.
- Pedido avulso de análise de viral ou gancho → `pesquisador-organico`. Pedido de B-roll ou banco de imagens em movimento → `diretor-de-brolls`. Ambos seguem `referencias/ganchos-e-broll.md`.
- Na oferta completa, 17 entrega e o CEO registra o plano inicial antes de fechar a copy. O 21 define o controle e a variável se houver comparação. Antes do 14, o 17 confere os IDs finais no mesmo plano. Para um novo anúncio, 15 entrega o relatório de ganchos ao 07 antes de fechar a copy. O 24 pode pesquisar cenas desde o rascunho. Antes da locução ou geração paga, aplique a revisão de persuasão e confirme a autorização específica de custo. Só então 12 executa a parte paga. O CEO reúne o plano e a narração para 12 editar. O agente 14 confere fontes, cortes e a demonstração do produto. Use `oferta.py fase` para acompanhar `organico` e `broll`. Marque `nao_se_aplica` com o motivo quando a etapa for dispensada. Uma falha de acesso não invalida as outras fontes.
- O revisor checa a prévia e o fluxo antes de pedir publicação. Marketing, checkout e geração paga são autorizações separadas. Confira novamente o destino publicado. O gestor termina em montagem-manual.md. Rascunho somente a pedido. Nenhum comando deste projeto autoriza ativação.
- Em pedidos de resultado, o gestor verifica a cobertura, financeiro valida custos e experimentos desenha o teste. Para X1, o 35 analisa os padrões das conversas e o 22 testa o caminho técnico, sem repetir a coleta. O curador registra apenas o que estiver sustentado.

Use AskUserQuestion no chat principal quando disponível, com opções reais por contexto. Para listas maiores, use seletor completo ou numeração sem perder opções. Registre escolha, motivo, ID da versão e momento. Se a identificação for inequívoca, não repita perguntas. Ao terminar, informe o que foi concluído e bloqueios verificáveis.

## Laboratório de validação

Para validar por IA ou simular compradores, use `simulador-de-publico` e `referencias/laboratorio.md`. Aplique nas dez modelagens, ao fechar a ficha, na revisão antes da montagem e na análise pós-tráfego. Inclua na ficha o motivo para agir agora e confira a escassez em todos os canais. Hipóteses simuladas não comprovam vendas.

Ao criar ou retomar uma oferta, aplique somente a seção da etapa em `referencias/decisoes.md`. Use o histórico privado comparável na descoberta, passe a demonstração da ficha à produção e registre o resultado de cada teste.

## Passagens de copy

Use `referencias/copy.md` na seção da tarefa. O CEO distribui os pareceres, os donos dos arquivos registram. Não crie uma nova fase, formulário ou aprovação.

- Com o primeiro roteiro, `revisor-de-persuasao` (30) compara promessas e provas antes de gastar. Revise também texto ou X1 sem mídia paga antes da entrega. Se faltar o destino final, confira o rascunho e deixe o clique para a integração. Pendência factual segura só a parte afetada. O 14 verifica a versão final e as pendências.
- Em variações, pule o fluxo de criação nova. O 17 reúne dados uma vez, o 29 compara peça e controle, o 07 altera a variável definida e o 30 revisa a mudança. Acione o 28 novamente só se for preciso trocar a tese. Retome pelo artefato alterado e reaproveite o restante.

## Especialistas por decisão

O CEO mantém o chat, os formulários e a gravação do estado. Use ID, versão e rodada estáveis para os relatórios. Na retomada aproveite arquivos compatíveis. Quando mudar o escopo, crie outra rodada sem substituir decisões aprovadas. Na ausência de delegação, execute o mesmo método na conversa. Nada aqui autoriza publicar, cobrar ou contatar.

- Antes da aprovação da ficha, o estrategista envia planos e restrições ao `estrategista-de-monetizacao`. Compare sem adicional, complemento opcional ou oferta posterior quando couber. Mostre somente alternativas viáveis, com preço, moeda, entrega e margem conhecida ou pendente, na mesma escolha da ficha. O financeiro revisa. Quando já decidido, preserve a escolha.
- Na revisão, `especialista-cro` inspeciona o caminho do anúncio ao primeiro uso. Entrega ao revisor falhas verificáveis e hipóteses separadas. Quando houver tráfego, o gestor coleta uma vez, financeiro confere a contribuição e CRO prioriza o gargalo. Experimentos monta um único teste com o limite aprovado.
- Se o problema envolve abandono, Pix, OXXO ou cobrança recusada, `especialista-em-recuperacao` classifica o estado após a conciliação e prepara apenas rascunhos elegíveis. X1 confere os blocos, o responsável pelo checkout confere o método e o suporte recebe falhas de acesso. No WhatsApp direto não exija site nem checkout de página.
- Em recompra, o curador reúne uso e histórico autorizado. Monetização compara alternativas e o CEO apresenta a decisão. Na análise mostre primeiro a perda, a causa possível, o teste, o que faria mudar de ideia e o que falta confirmar. Não abra aprovação por especialista.

## Passagens por tarefa

- **Arbitragem internacional ou saturação**. `cacador-de-oportunidades-internacionais` compara destinos a pedido. `analista-de-saturacao` separa os quatro eixos na seleção da referência. Use `referencias/oportunidades.md`.
- **Segunda opinião e escolhas**. Aplique o contraponto de `referencias/oportunidades.md` aos finalistas, sem nova aprovação.
- **Pesquisa e teste de apps**. `especialista-em-experiencia-de-produto` compara a tarefa e verifica a primeira impressão com prévia funcional conforme `referencias/entregavel-codex.md`.
- **Qualidade do corte**. `diretor-de-qualidade-audiovisual` confere mudo, som isolado e versão completa conforme `referencias/ganchos-e-broll.md`.
- **Abandono ou simulação de X1**. `analista-de-comportamento-x1` investiga perdas. `especialista-x1` ensaia o grafo offline conforme `referencias/laboratorio-x1.md`.
- **Atualizar a agência**. Siga `docs/atualizacao.md` com `ferramentas/atualizar.py`. Diferencie atualização do clone de sincronização do Codex.

O 31 só compara destinos a pedido. Para uma referência escolhida, depois de 02 e 29 o CEO encaminha ao 19 apenas mudanças de mercado ou adaptações solicitadas. Destino definido dispensa 31. A localização entra no 03 antes das dez opções. O 32 usa a amostra do minerador, e o 18 incorpora a síntese na validação. O CEO cruza as perspectivas antes da escolha, sem repetir o briefing. O 34 pesquisa em paralelo à preparação do produto e só testa o app depois de receber uma prévia acessível. O 15 desmonta o vídeo viral além dos três segundos iniciais. O 33 revisa cada corte antes do 14. No X1 o 22 testa o fluxo local antes da entrega e o 35 analisa perdas após conciliação pelo 17. Pareceres não autorizam gasto, publicação ou alteração externa.

### Revisão de copy e conversão

Na etapa correspondente, use `referencias/copy.md` §§2–5 para tese e continuidade, `referencias/variacoes.md` para rodadas e `referencias/conversao.md` para VSL, quiz, X1 e checkout. Reaproveite as evidências registradas na oferta. Só pesquise novamente uma pergunta que permaneça sem resposta.
