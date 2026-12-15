# Webapp do comprador

Após a aprovação da ficha, escreva `06-produto/prompt-codex.md` na pasta externa da oferta. Entregue o caminho e uma frase sobre o primeiro resultado do comprador. O operador executa o prompt em um projeto próprio no Codex. A agência não preenche o produto nem publica. A produção dos outros materiais segue em paralelo.

## Antes de escrever

Leia a ficha, o GPS e as decisões desta oferta. Aproveite identidade e ativos aprovados de `07-pagina/` quando existirem. Consulte `referencias/experiencia-produto.md` para escolher o fluxo, o retorno e a política de ofertas. Pedido atual do operador tem prioridade sobre padrões e skills. Mudança de escopo comercial exige atualizar a ficha antes de ativar a mudança. Deduza o que estiver claro. Só pergunte por uma decisão que mude a promessa, o acesso ou um custo real. Se faltar um item de integração, avance localmente e identifique o bloqueio.

## O que entregar ao Codex

Escreva uma ordem executável, autossuficiente e específica desta oferta. Incorpore as decisões e dados aprovados, sem depender de acesso ao repositório, memória ou pastas da agência. Remova alternativas descartadas, instruções internas e campos vazios. Abra com uma cena real de uso, o resultado esperado e o que estará na tela quando o comprador voltar. Inclua os requisitos abaixo já resolvidos para este produto.

### Produto inteiro desde o MVP

- Defina usuário, situação, verbo principal, resultado verificável e como usá-lo fora da tela. Inclua mercado, idioma, tom humanizado, unidade, moeda, fuso e restrições da ficha. Diferencie conteúdo próprio, dados do usuário e dados que só uma integração pode fornecer.
- Traduza cada promessa em um inventário verificável por plano. Registre quantidade contratada, IDs, origem, localização na interface, ações e teste de aceite. Abranja variações, formatos, bônus e dependências. Se a promessa for uma ferramenta, especifique operações, entradas, resultados e casos extremos em vez de inventar uma quantidade de itens.
- Exija implementação, execução e correção. Uma amostra pode validar estilo durante o trabalho. A primeira versão para testar a oferta já inclui todo o escopo aprovado. Gere lotes até completar o inventário. Valide contagem real, acesso pela interface, itens distintos, consistência e qualidade. Proíba conteúdo de enchimento, botões sem ação e dados falsos de produção. Declare o que estiver incompleto. Conteúdo sensível requer fontes primárias atuais e revisão apropriada.

### Experiência e direção de arte

- Incorpore no próprio prompt as decisões da seção Pesquisa comparativa, inclusive sua aplicação na primeira tela. Inclua o Teste de primeira impressão nos critérios de entrega. Mesmo sem a pasta da Agência, quem construir o app deve conseguir executar o teste.
- Desenhe em palavras a tela inicial vazia, o fluxo principal com dados reais, a conclusão e o retorno. Diga o que ocupa o primeiro plano, qual ação predomina e que gesto, visualização ou ferramenta torna o produto reconhecível. Inclua uma escolha editorial concreta de tipografia, composição, ilustração ou fotografia e feedback de interação. Preserve o tom da página, sem importar a pressão de venda.
- Especifique quais abas aparecem na barra inferior do celular e em que ordem, a função de cada uma e o que retoma ao voltar. Para produtos com várias áreas, use três a cinco destinos com ícone e nome, respeitando a área segura e a navegação por teclado. Em tela única não crie destinos artificiais.
- Abra direto na tarefa ou em uma escolha curta que muda o resultado. Preveja salvar e retomar sem perder trabalho, corrigir erros, voltar, recuperar e exportar quando útil. Especifique estados de carregamento, vazio, sem conexão, falha e sucesso. Mostre valor antes de pedir permissões. Escolha aulas, quizzes, painel ou XP apenas quando ajudarem a tarefa.
- Todo app, inclusive ferramenta ou catálogo, entrega desde o MVP uma sequência diária (streak), uma ação curta de hoje, progresso visível e notificações contextuais com consentimento. Inclua no prompt uma ação específica do nicho, o evento que conta, a volta após uma pausa, dois textos de lembrete no idioma do comprador, o destino exato do toque e quando cancelar. Escreva as decisões completas com base na seção “Retorno diário” de `referencias/experiencia-produto.md`.
- Com destino Quiz, o primeiro acesso usa as mesmas perguntas de segmentação do quiz (ou recebe as respostas) e monta o plano prometido no resultado (`referencias/quiz.md` §9).
- Informe como implementar e validar o agendamento no horário local, o push com o app fechado e a alternativa sem permissão ou sem infraestrutura. Peça implementação real dos recursos disponíveis. Marque push não verificado como pendência. Não faça disparos reais em nome do operador.
- Explique quando sugerir um extra ou omita essa superfície se a ficha não permitir. Um aviso de rotina nunca vira propaganda.

### Acesso, construção e aceite

- Escreva uma matriz por plano, bônus, compra adicional, preço e condição aprovada. Separe direito de acesso, histórico de uso e consentimento. Exija validação confiável no servidor para material restrito. Isole prévia local, demonstração pública e produção. Build público sem conteúdo privado, chaves ou liberação simulada. Sem provedor, mantenha a parte protegida fechada. Confirmação explícita antes de gastar créditos, contratar, enviar, cadastrar, cobrar, apagar ou publicar.
- Respeite a arquitetura existente. Em projeto novo, padrão Vite, React, TypeScript e Tailwind. Defina o que funciona localmente e a infraestrutura de que compra, sincronização ou push dependem. Documente instalação, testes, build, backup e recuperação.
- Exija testes de todas as promessas e permissões, retomada após recarregar, erro e recuperação, valores extremos, recusa de notificação e supressão de oferta indevida. Verifique 320, 375, 430 px e desktop, teclado, leitor de tela, foco, contraste AA, zoom de 200%, texto longo e movimento reduzido. Alvo Lighthouse mobile de desempenho ≥ 90. Informe medição real ou impedimento.
- Capture e inspecione a abertura, o uso e o resultado com dados representativos em celular e desktop. Corrija cortes, hierarquia confusa, aparência genérica, vazios e fricção antes da entrega. Inclua capturas reais e gravação do fluxo principal sem dados pessoais para os criativos. Entregue código, README, build, inventário prometido x acessível x testado, integrações pendentes e evidências. Diferencie prévia local, revisão e liberação comercial.

## Pesquisa comparativa

Considere convivência com outros aplicativos já usados pelo público. Use rankings, avaliações de lojas ou adoção verificável no mercado para justificar a seleção. Se não houver dados de liderança, descreva como referências. Separe observação em app funcional, vídeo, captura, relato e hipótese.

Para cada aplicativo registre link, data, mercado, versão conhecida e tarefa observada. Compare, com o mesmo objetivo, a tela de entrada, número de decisões até o primeiro resultado, navegação inferior, cadastro, salvamento, retomada, gatilho de retorno, recursos pagos e saída. Estude elogios e reclamações recentes e recorrentes, indicando amostra e contexto. Descarte padrões que exigem dados, permissões ou assinatura incompatíveis com a oferta.

Entregue uma matriz curta **padrão observado | problema que resolve | aplicar, adaptar ou rejeitar | tela e interação próprias | como validar**. Escolha uma direção. Traduza em abas, ação principal, hierarquia, componentes, transições, estados vazio, erro, sucesso e retorno. Preserve identidade própria. Não reproduza telas, marcas ou mascotes. Sem acesso, explicite a lacuna e use hipóteses de design testáveis. Guarde a pesquisa em `06-produto/experiencia.md`. O responsável pelo prompt recebe a decisão pronta, sem impor leituras externas ao construtor.

## Teste de primeira impressão

No prompt e na inspeção de uma prévia funcional autorizada, peça uma sessão nova com dados fictícios por plano, sem apagar o progresso do operador. Não apresente o briefing ao avaliador antes da primeira leitura. Teste o menor celular suportado e um aparelho comum do mercado. Registre versão, tela, tempo, ações, resultado, evidência e correção.

- Mostre a abertura por cinco segundos e oculte a tela. O que se faz aqui, qual é o produto e onde tocaria primeiro? Compare com a tarefa aprovada. A leitura de IA é uma inspeção, não um teste com cliente real.
- Sem tutorial, faça a primeira tarefa completa. Cronometre até um resultado aproveitável, registre bloqueios, toques sem efeito e se o resultado pode ser salvo ou usado fora do app. Use o alvo definido para a tarefa. Não simule um tempo medido.
- Retome depois de fechar. Confira o estado salvo, o próximo benefício e a continuidade da rotina no dia seguinte com relógio de teste quando possível. Negue notificações e valide a alternativa. Confira se o Básico cumpre a promessa sem exigir upgrade.
- Mostre a prova concreta de valor que o comprador recebeu. Classifique por critério como observado, falhou ou pendente. Corrija e repita a tarefa afetada. Preserve capturas sem dados pessoais. Sem build executável entregue o protocolo e mantenha o aceite pendente.

## Conferência

Ao aprovar a ficha ou retomar a produção com ficha aprovada, confira o arquivo real. Se faltar ou estiver vazio, gere agora sem pedir outra aprovação. Se existir, preserve edições do operador, confira a versão da ficha e corrija somente as lacunas, com cópia antes de substituir. Reabra o arquivo e confira pesquisa comparativa, teste de cinco segundos, promessa completa por plano, navegação, ação diária, sequência, lembretes e testes. Informe caminho e versão da ficha. Se não puder gravar, entregue o prompt completo no chat e declare a pendência. Registrar aprovação no Python sozinho não escreve o prompt.

Antes de enviar o prompt, tente trocar o nome do produto por outro nicho. Se a tela, a interação principal e a prova de valor ainda servirem iguais, reescreva esses trechos. O revisor confronta a entrega real com a ficha. Registre o link fornecido pelo operador com `python ferramentas/oferta.py material <id> --tipo produto --link <url>` apenas quando existir. Um link de prévia sozinho não comprova a entrega.

Nesta etapa aplique também “Produto e pós-venda” de `referencias/decisoes.md`.

Ao escrever o prompt, selecione em Webapp de `referencias/estrategias/resultado.md` a tarefa de ativação, o retorno e o teste de acesso de cada plano. Com proibição de adicionais, omita ofertas comerciais e preserve a entrega integral.
