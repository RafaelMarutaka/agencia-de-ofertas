# Como escolher a experiência de cada produto

A pergunta de partida é “o que a pessoa vai conseguir fazer agora?”. Escolha a linha pela ação do comprador. Combine linhas só se a segunda reforçar a primeira. Crie outra para tarefas diferentes. As ideias abaixo são hipóteses de design, não promessas comerciais.

| Uso | Primeira ação e resultado | Interação própria | Motivo para voltar |
| --- | --- | --- | --- |
| Cozinhar | Informar porções e montar a lista | Alterar rendimento recalcula ingredientes e marca o que já tem | Próxima compra ou preparo |
| Costurar | Escolher peça, medida e gerar molde correto | Encaixe das folhas, escala de impressão e conferência da régua | Retomar a peça na etapa salva |
| Consultar um catálogo | Filtrar pelo que está diante da pessoa e comparar opções | Fotos com detalhes ampliáveis e comparação lado a lado | Coleção salva para o próximo atendimento |
| Calcular ou precificar | Inserir custos e obter valor explicado | Simulação ao vivo, arredondamento na moeda e comparação de cenários | Recalcular ao mudar o insumo |
| Criar ou editar | Abrir uma peça e exportar uma versão utilizável | Prévia fiel ao formato final, desfazer e versões | Duplicar para outro cliente |
| Gerir uma rotina | Concluir a ação agendada | Agenda e próxima pendência com reagendamento | Próximo compromisso escolhido |
| Praticar uma habilidade | Resolver uma situação e enxergar o detalhe decisivo | Feedback específico e nova tentativa em outra situação | Revisão espaçada e meta flexível |
| Resolver uma única necessidade | Chegar à resposta ou ao arquivo em poucos toques | Caminho guiado com conferência e cópia do resultado | Acesso futuro ao arquivo, sem exigir frequência |

## Navegação familiar no celular

O [Instagram](https://about.fb.com/news/2025/09/in-india-instagram-debuts-a-reels-first-experience-for-its-mobile-app/) priorizou destinos muito usados na barra. O [TikTok](https://support.tiktok.com/en/business-and-creator/tiktok-series/create-and-manage-series) facilita a criação pelo botão inferior. Aproveite a posição familiar ao polegar, com ícones e identidade próprios. A [orientação Android](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns) recomenda de três a cinco destinos de mesmo nível.

- No celular com várias áreas, barra fixa inferior com três a cinco destinos reais. Início à esquerda, tarefa frequente fácil de alcançar e área pessoal ou ajustes à direita quando fizer sentido. Exemplo de receitas, Início, Receitas, Lista, Salvos e Perfil. Em uma calculadora isolada, mantenha só a ação necessária. Não invente abas, feed ou botão de criar sem função.
- Diferencie ação de destino. Uma ação central como Criar abre um editor com saída clara. Uma aba como Projetos restaura a lista, filtros e posição. Ícone com nome curto visível, seleção por forma e cor, estado acessível, alvo mínimo de 44 px, área segura inferior e espaço para que a barra não cubra controles ou texto. Teste teclado virtual, voltar, rolagem, troca de aba e restauração. Em tarefas de foco, permita sair e retomar. Em telas largas adapte para lateral preservando a ordem.
- Use apenas preferências fornecidas com finalidade compatível para montar o primeiro resultado. Se não houver nenhuma, ofereça uma escolha curta e editável ou um bom padrão. Não refaça o quiz da página. Em rotinas, conecte tarefa do dia, progresso visível, sequência e convite específico. Exemplos de referência, [Murilo Bono sobre apps de rotina, 9min45 a 11min43](https://www.youtube.com/watch?v=W5dYyiEOkFc&t=585s) e [personalização, 4min28 a 5min08](https://www.youtube.com/watch?v=vYClqu2VAj4&t=268s). Trate como hipóteses a testar. Preserve o modelo de cobrança aprovado.

## Referências para decisões

- [Duolingo](https://blog.duolingo.com/improving-the-streak/) separou meta diária e sequência. Para prática, considere contar uma ação significativa por dia mesmo quando a meta maior não for atingida.
- [Apple Watch](https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/) permite flexibilizar metas e pausas. Para rotinas, respeite os dias escolhidos.
- [Spotify daylist](https://newsroom.spotify.com/2023-09-12/ever-changing-playlist-daylist-music-for-all-day/) varia sugestões com o contexto. Num catálogo, priorize o que é útil agora sem esconder a coleção completa.
- [Google Maps](https://support.google.com/maps/answer/9948049) organiza lugares salvos em listas. Para trabalho por projeto, deixe retomar um conjunto pronto.
- [Baymard](https://baymard.com/guidelines/578-relevance-of-cross-sell-suggestions) discute relevância de complementos. [Apple](https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase) orienta a apresentação de compras. Adote transparência e contexto. Nenhuma dessas fontes garante ganho de receita neste produto.

## Retorno que entrega algo ao cliente

Defina o evento de valor, o intervalo natural e a próxima ação. Abrir o app, recarregar ou tocar em uma notificação não prova sucesso. Salve trabalho em andamento por usuário e versão. Se houver sequência, use o dia civil local, deduplique eventos e permita retomar sem perder conteúdo ou benefícios comprados. Ofereça reduzir animações e silenciar lembretes.

Exemplo de convite após um resultado real, “Sua lista ficou pronta. Quer lembrar dela no sábado às 9h?”. Peça permissão só depois do aceite, com horário local, frequência, adiamento e desligamento. Cancele se a tarefa passou ou já terminou. Sem autorização, mantenha a tarefa acessível no app. [Push com o app fechado](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Offline_and_background_operation) precisa de infraestrutura compatível. Diferencie aviso em primeiro plano, evento de calendário e push verificado no aparelho. Não envie mensagens em nome do operador sem autorização.

## Quando oferecer um complemento

A ficha precisa autorizar produto, preço, canal dentro do app e momento. O item oferecido no checkout é um order bump. Oferecê-lo depois da compra é uma nova oferta contextual. Não interprete um campo ausente como recusa.

| Situação verificada | Comportamento |
| --- | --- |
| Ficha sem pós-venda, dados desconhecidos, compra pendente, divergência, estorno em análise ou catálogo sem autorização | Suprimir venda. Preservar acesso legítimo e mostrar suporte quando necessário |
| Item incluído no plano ou adquirido separadamente | Abrir recurso ou restaurar acesso sem cobrar |
| Bump não adquirido, checkout concluído e complemento útil para o próximo passo | Após entregar o resultado, mostrar uma prévia opcional do item autorizado. Exemplo, rótulos para o lote de geleias já calculado |
| Upgrade autorizado e ganho concreto | Explicar o que já tem, o que se acrescenta e o preço aprovado para a troca. Sem presumir crédito da compra anterior |
| Usuário dispensou ou concluiu a compra | Ocultar imediatamente e respeitar sua escolha inclusive após reiniciar |

No máximo uma sugestão por conclusão, com intervalo padrão de sete dias por pessoa entre sugestões automáticas. Uma recusa explícita encerra novas sugestões daquele item. Se a frequência ou o direito não puderem ser conferidos, não disparar automaticamente. Prefira uma área opcional quando o usuário pedir para conhecer extras. Sem oferta no primeiro acesso, durante erro ou no meio do trabalho. Exibir preço total, moeda, recorrência ou pagamento único, acesso e caminho claro para fechar. Nada pré-selecionado, nenhuma cobrança automática, falsa urgência ou bloqueio da função paga.

Teste usuário elegível, já comprador, dispensado, sem consentimento, reembolso, perda de conexão e reenvio de confirmação. Revalidar no servidor antes do checkout, liberar só após confirmação confiável e tratar repetição sem duplicar direitos.

## Como saber se melhorou

Defina eventos mínimos para início, resultado entregue, retomada, lembrete autorizado ou desativado, sugestão elegível, exibida, dispensada, compra confirmada e reembolso. Não registre respostas sensíveis, documentos ou dados pessoais no repositório. Telemetria externa depende de autorização. Sem integração, teste em ambiente local.

Meça tempo até o primeiro resultado e proporção que o alcança. Para hábitos, acompanhe retorno com ação útil em D1, D7 e D30 por coorte de primeiro resultado, contando só quem já teve a janela completa. Para uso ocasional, prefira conclusão, exportação, reuso no próximo ciclo e suporte. Para pós-venda, compare receita líquida por comprador elegível com um grupo sem sugestão, observando abandono, reembolso e reclamações. Não declare vitória por cliques ou com amostra insuficiente.
