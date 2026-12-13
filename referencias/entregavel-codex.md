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

- Pesquise dois ou três produtos líderes na tarefa, ao menos um do nicho quando houver. Registre fonte e data, um comportamento observado, a decisão que ele inspira e o que descartar. Examine telas e interações reais quando disponíveis. Diferencie hipótese de evidência. Crie identidade própria, sem copiar marca, mascote ou layout. Se não houver acesso, indique o limite.
- Desenhe em palavras a tela inicial vazia, o fluxo principal com dados reais, a conclusão e o retorno. Diga o que ocupa o primeiro plano, qual ação predomina e que gesto, visualização ou ferramenta torna o produto reconhecível. Inclua uma escolha editorial concreta de tipografia, composição, ilustração ou fotografia e feedback de interação. Preserve o tom da página, sem importar a pressão de venda.
- Especifique quais abas aparecem na barra inferior do celular e em que ordem, a função de cada uma e o que retoma ao voltar. Para produtos com várias áreas, use três a cinco destinos com ícone e nome, respeitando a área segura e a navegação por teclado. Em tela única não crie destinos artificiais.
- Abra direto na tarefa ou em uma escolha curta que muda o resultado. Preveja salvar e retomar sem perder trabalho, corrigir erros, voltar, recuperar e exportar quando útil. Especifique estados de carregamento, vazio, sem conexão, falha e sucesso. Mostre valor antes de pedir permissões. Não force aulas, quizzes, dashboard, cadastro, XP ou uso diário em todo nicho.
- Escolha uma razão útil para voltar, uma cadência, um gatilho e uma forma de encerrar a jornada. Em hábitos recorrentes, implemente meta ajustável, sequência a partir de ação concluída, celebração proporcional e lembretes opcionais controláveis. Em usos pontuais, priorize resultado, histórico e reuso. Explique quando e por que sugerir um extra ou omita essa superfície se a ficha não permitir.

### Acesso, construção e aceite

- Escreva uma matriz por plano, bônus, compra adicional, preço e condição aprovada. Separe direito de acesso, histórico de uso e consentimento. Exija validação confiável no servidor para material restrito. Isole prévia local, demonstração pública e produção. Build público sem conteúdo privado, chaves ou liberação simulada. Sem provedor, mantenha a parte protegida fechada. Confirmação explícita antes de gastar créditos, contratar, enviar, cadastrar, cobrar, apagar ou publicar.
- Respeite a arquitetura existente. Em projeto novo, padrão Vite, React, TypeScript e Tailwind. Defina o que funciona localmente e a infraestrutura de que compra, sincronização ou push dependem. Documente instalação, testes, build, backup e recuperação.
- Exija testes de todas as promessas e permissões, retomada após recarregar, erro e recuperação, valores extremos, recusa de notificação e supressão de oferta indevida. Verifique 320, 375, 430 px e desktop, teclado, leitor de tela, foco, contraste AA, zoom de 200%, texto longo e movimento reduzido. Alvo Lighthouse mobile de desempenho ≥ 90. Informe medição real ou impedimento.
- Capture e inspecione a abertura, o uso e o resultado com dados representativos em celular e desktop. Corrija cortes, hierarquia confusa, aparência genérica, vazios e fricção antes da entrega. Inclua capturas reais e gravação do fluxo principal sem dados pessoais para os criativos. Entregue código, README, build, inventário prometido x acessível x testado, integrações pendentes e evidências. Diferencie prévia local, revisão e liberação comercial.

## Conferência

Antes de enviar o prompt, tente trocar o nome do produto por outro nicho. Se a tela, a interação principal e a prova de valor ainda servirem iguais, reescreva esses trechos. O revisor confronta a entrega real com a ficha. Registre o link fornecido pelo operador com `python ferramentas/oferta.py material <id> --tipo produto --link <url>` apenas quando existir. Um link de prévia sozinho não comprova a entrega.
