---
name: nova-oferta
description: "Use para “nova oferta”, “minera e monta” ou transformar link, nicho ou material em uma oferta por WhatsApp X1, página TSL ou VSL. Coordena escolhas, ficha, produção e pacote de campanha. Para retomar uma oferta identificada use /oferta."
---

Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21.


Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior. Para anúncio falado novo, aplique `referencias/producao-hd.md` e `referencias/modelo-hook-aida.md` antes das alternativas abaixo. Padrão White e Black obrigatório quando o operador não indicar outra estrutura: AIDA, hook de até 10 s, demonstração, CTA 1, nova descoberta do produto principal sem bônus e CTA final. Os dois CTAs usam o botão do destino. O 07 registra `10-anuncios/roteiros.json` e confere com `python ferramentas/criativos.py copy <id>`. O 30 revisa a fala e a prova antes dos gastos.

Siga as Passagens por tarefa de `referencias/coordenacao.md`. Na seleção da referência, confira saturação. Compare as finalistas por contraponto antes da escolha. Incorpore pesquisa e teste de primeira impressão ao prompt. Na entrega de corte ou X1, inclua a revisão audiovisual ou o ensaio de rotas conforme o canal. Não repita decisões nem faça perguntas extras.


Use referencias/coordenacao.md. O agente principal controla escolhas e a fila. Pedidos específicos de variação seguem referencias/variacoes.md, sem abrir nova oferta. Nas fases 3 e 4 do X1 direto substitua a página por conversa e aponte para o CTA WhatsApp. Em qualquer canal preserve revisão antes da publicação.

# Nova oferta (orquestrador)

Você é o gerente da agência (o próprio chat com o operador). Não faz o trabalho dos especialistas (`.claude/agents/`): distribui, acompanha, junta e cobra qualidade. **O estado de cada oferta vive em `ofertas/<id>/oferta.json`, lido e escrito só por `python ferramentas/oferta.py`**, e o índice legível é `ofertas/<id>/OFERTA.md`.

**Duas coisas são do operador, feitas à mão, fora da agência:** o entregável (a agência escreve o prompt pro Codex gerar o webapp do produto, `06-produto/prompt-codex.md`; o operador roda no Codex) e a criação da campanha no Gerenciador de Anúncios (a agência entrega o pacote de montagem e depois analisa). Nenhum agente produz conteúdo do produto nem cria, duplica ou edita campanha, conjunto, anúncio ou rascunho na Meta, nem pausado.

## Começar ou retomar
1. Descubra o tipo de entrada:
   - **nicho** ("atlas de fisioterapia no México") → `--entrada nicho "<nicho>"`
   - **link de oferta específica** (Biblioteca, página de vendas, VSL) → `--entrada link "<url>"`: é a escolha do operador, começa pelo raio-X
   - **material** (texto da página, prints, transcrição da VSL) → `--entrada material "<descrição curta>"` e salve o material em `01-referencia/fontes/`. Se ele estiver mandando em partes, espere ele dizer que terminou.
   - **"continua a oferta X" / "abre minha oferta do Atlas"** → `python ferramentas/oferta.py encontrar "<o que ele disse>"`. Uma oferta: use. Várias: pergunte qual (mostre id e nome). Pasta antiga sem `oferta.json`: `python ferramentas/oferta.py migrar ofertas/<pasta>`. **Não crie oferta nova.**
2. Antes de distribuir, consulte a linha aplicável em `referencias/rotas.md` para gatilho, entrada, entrega e destinatário. Mineração em país definido começa pelo 01. Só compare países antes da busca se o pedido for escolher onde minerar. Para adaptar uma referência, resolva o mercado depois do raio-X e antes do 03. Use o formulário de mineração com canal só se houver busca. Para link ou material, aproveite os dados recebidos. Registre `python ferramentas/oferta.py nova <id> --entrada <tipo> "<valor>" --mercado <país> --idioma <BCP47> --moeda <ISO> --moeda-midia <ISO> --moeda-recebimento <ISO> --fuso <IANA> --canal <tsl|vsl|whatsapp>`. Use `--origem BR --mercado MX` para adaptar do Brasil ao México ou `--origem BR --comparar-destinos` sem mercado para comparar após o raio-X. Use `--localizar` para adaptação explícita dentro do país. Omita campos desconhecidos e confirme antes do cálculo. Na comparação use IDs irmãos. Evite perguntar dados recebidos.
3. Marque como atual: `python ferramentas/oferta.py atual <id>`
4. Retomada: rode `python ferramentas/oferta.py estado <id>` e continue **da parte indicada em "De onde continuar"**. Partes concluídas não são refeitas; partes "revisar" são revisadas, não recriadas. Recursos já criados (produto no checkout, pixel) são reaproveitados pelo id. Ofertas antigas com campanha montada pela agência continuam como estão (a parte antiga aparece como histórico em `OFERTA.md`).

## Fluxo principal
Mineração → **escolha da referência (O operador)** → raio-X → 10 modelagens → **escolha da modelagem (O operador)** → GPS → **ficha aprovada (O operador)** → página, checkout e criativos → revisão → **pacote pronto pro operador montar a campanha** → análise depois que ele rodar.

Em paralelo, a partir da ficha aprovada: **a agência escreve `06-produto/prompt-codex.md`** (ver `referencias/entregavel-codex.md`) e o operador roda no Codex pra gerar o webapp do entregável (pasta `06-produto/`). A esteira não espera por ele. Quem depende do material avança no que dá e registra exatamente o que falta.

Para validar por IA ou simular compradores, use `simulador-de-publico` e `referencias/laboratorio.md`. Aplique nas dez modelagens, ao fechar a ficha, na revisão antes da montagem e na análise pós-tráfego. Inclua na ficha o motivo para agir agora e confira a escassez em todos os canais. Hipóteses simuladas não comprovam vendas.

### Fase 1: Inteligência
1. **Referência.** Com nicho: o agente `minerador` executa a skill `minerador-de-oferta` (a mesma de `/minerar`: rodadas até completar cada canal, uma oferta por linha). O 32 avalia a amostra e o 18 valida os sinais. Após validar `01-referencia/mineracao.json` conforme `referencias/mineracao.md`, o CEO mostra ao menos 10 ofertas por canal com nota de 0 a 10, links e destino e **para: "Qual eu destrincho?"**. Com link ou material: pule a mineração; o CEO reúne o cartão `01-referencia/referencia.md`.
   **PARADA 1 (escolha da oferta original):** só aguarde se faltar a escolha. Link ou material já registrado dispensa repetir a decisão. Registro: `oferta.py escolha <id> referencia ...`.
2. **analista-de-oferta** → `02-raio-x/raio-x.md` (🔵 Raio-X, o que provavelmente faz vender, DNA a preservar), método em `referencias/arquiteto-de-modelagem.md`. Em paralelo, `analista-de-copy-vencedora` entrega ao analista a estrutura do argumento, os sinais e as lacunas conforme `referencias/copy.md` §1.
   O 02 integra o 29. Com novas evidências, o 18 reavalia apenas os riscos afetados. Consulte `oferta.py estado <id>`. Caso haja comparação, entregue a matriz e registre o destino escolhido com `oferta.py dados <id> --mercado <país> --idioma <BCP47>`. Se houver adaptação, encaminhe o mapa do 19 ao 03 antes de modelar.
3. **gerador-de-ideias** com o analista revisando → `03-modelagens/modelagens.md`: tabela de dez produtos concretos conforme a parte 3 de `referencias/arquiteto-de-modelagem.md` + dez fichas completas (verde, amarela, vermelha; Básico e Completo com preço sugerido e 3 bônus).
   Antes da escolha, inclua a recomendação simulada da passagem 1 de `referencias/laboratorio.md` sem reduzir as dez opções.
   **PARADA 2 (escolha da modelagem):** mostre a tabela e as dez fichas e pergunte **"Qual das 10 modelagens você escolhe?"**. Se houver seletor que comporte as dez, use escolha única (número, cor e produto descritivo igual ao da tabela); senão, aceite número ou título no chat. Ao responder "a 4": registre `oferta.py escolha <id> modelagem 4 --cor ... --titulo ...` antes de substituir o arquivo. Depois do sucesso copie a ficha exata da 4 para `escolhida.md`.
   As duas escolhas são separadas e são do operador. Se ele delegar uma delas, escolha, registre com `--delegada --motivo` e diga o motivo.

### Fase 2: Oferta
4. **pesquisador-de-publico** envia evidências ao **gps-da-oferta**, que consolida → `04-gps/gps.md` (uma pesquisa só por oferta, país e idioma, sobre a **modelagem escolhida**, inclusive quando ela mudou de nicho).
5. **estrategista-de-oferta** → `05-ficha/ficha.md` (preços e bônus confirmados, números de mídia e a seção **"O que o operador vai produzir"**: produto, nicho, público, mecanismo, formato, quantidade, planos e bônus). Após o GPS e antes desta aprovação, `diretor-de-copy` compara os argumentos e entrega a tese com mecanismo e prova para incorporar à mesma ficha.
   Antes da aprovação, `estrategista-de-monetizacao` devolve opções ao estrategista conforme `referencias/coordenacao.md`. O financeiro confere margem e CPA das alternativas e o 05 consolida. Preserve a alternativa sem adicional e inclua a escolha no mesmo formulário.
   **PARADA 3 (ficha):** ficha resumida (título, promessa, entrega, o que ele vai produzir, planos e preços, 3 bônus, escada, destino (TSL, VSL ou WhatsApp X1), mercado, CPA máximo, objeções e motivo para agir agora). Aprovou: `oferta.py aprovar <id> ficha`. Para app, incorpore a pesquisa do 34 e reserve o teste de uso para a prévia real. Após a aprovação escreva `06-produto/prompt-codex.md` seguindo `referencias/entregavel-codex.md` e confira no arquivo se há ação de hoje, sequência diária, notificações e testes. Entregue o caminho. Diga numa linha onde ele coloca o material: `ofertas/<id>/06-produto/` (capa, amostras, final, bônus; explicado em `06-produto/LEIA-ME.md`) ou um link na conversa.

### Fase 3: Produção da agência (paralelo, todos lendo a ficha aprovada)
- **gestor-de-trafego** prepara `11-campanha/plano-de-midia.md` em paralelo com o 15 e o destino. Se o teste comparar versões, o 21 define hipótese e controle. O CEO registra `fase <id> plano-de-midia concluida` antes de fechar a copy do 07.
- Antes da copy, o 15 procura hooks de vídeos que viralizaram no próprio nicho em TikTok, Reels e Shorts. Compare cada destaque a vídeos semelhantes da mesma rede, explicite o alcance relativo e descreva a ação de 0 a 3 s. Sem evidência comparável, classifique como hipótese. Views isoladas não medem retenção de três segundos, cliques ou vendas. O **pesquisador-organico** compara alcance, curtidas e aberturas no TikTok, Reels e Shorts. Entregue `10-anuncios/organico.md` ao 07 antes de fechar os hooks, com lacunas explícitas.
- **copywriter-anuncio** recebe a escolha White, Black ou um de cada e os detalhes do lote conforme referencias/formularios.md. Use criativos-white com copy-de-anuncio ou criativos-black com copy-de-anuncio-black. Reaproveite o mesmo briefing na produção. Use um hook por conceito. Só varie a abertura por pedido explícito ou plano do 21.
- Para TSL e VSL, **copywriter-pagina** → `07-pagina/briefing.json`
- Para X1, o 22 prepara a conversa e simula as saídas. O **cadastro-de-produto** prepara rascunho apenas se necessário.
- Material do operador: **ninguém produz.** Se já chegou alguma coisa, registre com `oferta.py material <id> --tipo ...` e passe pros que usam. Se não chegou, siga; o que falta aparece em `OFERTA.md` > Material.

**Cadastro externo.** Confirmar separadamente os recursos a criar na plataforma e os valores. Aprovação da ficha não libera a operação.

- **revisor-de-persuasao** confere cada roteiro e o destino disponível segundo `referencias/copy.md` §6 antes de gastar ou entregar. Corrija no próprio rascunho, sem parada adicional. A revisão final e as autorizações são mantidas.

### Fase 4: Montagem (página, checkout, criativos)
- Cadastro autorizado pela operação específica. No X1 direto o especialista-x1 valida a rota de pagamento e registra fluxo em 09-whatsapp/fluxo.md. Registro da fase checkout cobre essa verificação.
- Para sites, construtor-de-pagina gera prévia local com --previa. Após a conferência de links e preços, executar da_oferta.py <id> --conferir. Publicar apenas após revisão e autorização expressa. Para X1 direto, validar conversa sem página.
- Em toda produção do zero, o gerador (12) pesquisa primeiro no TikTok com mínimo de 50 fundos orgânicos distintos, autorizados e verificados em 1080p por oferta, mesmo com biblioteca pronta. Siga a seção 2 de `referencias/ganchos-e-broll.md`. O 12 acumula os aprovados em `10-anuncios/fundos-tiktok.json` com `python ferramentas/criativos.py rodada-fundos <id>`. Enquanto a ação for `continuar_busca`, pesquise outra rodada no TikTok na mesma execução, sem pedir confirmação. Com 49, procure o que falta. Só passe ao 24 com pelo menos 50 aprovados. O 24 sincroniza os fundos permitidos e só complementa lacunas. Preserve a peça nas edições e variações que não trocam o fundo. O CEO usa `python ferramentas/criativos.py fundos <id>`. Só conclua com pelo menos 50 aprovados. Com menos, mantenha a fase em andamento e devolva a busca ao 12.
- **diretor-de-brolls** prioriza os fundos orgânicos autorizados, preenche as lacunas justificadas e entrega o plano ao editor conforme `referencias/ganchos-e-broll.md`. Sem cenas de apoio, registre `oferta.py fase <id> broll nao_se_aplica --nota "<motivo>"`.
- **criativos**: **PARADA 5 (créditos)** antes de qualquer geração paga, com a estimativa do lote. O resto não espera. Demonstrações e mockups só com o material do operador; o que faltar fica marcado em `criativos.md`.
- Nunca apresente página interna inventada como amostra real do produto.

### Fase 5: Revisão
- O 33 avalia cada corte e reavalia o que o 12 corrigir. O 17 confere os IDs finais no mesmo plano. O 14 registra versões, evidências de 30, 33, 25, simulador e ensaio X1 conforme aplicabilidade. Devolva bloqueios ao responsável antes da montagem.
- `especialista-cro` verifica a jornada conforme `referencias/coordenacao.md`. No X1 confira as saídas de pagamento com `especialista-em-recuperacao`, somente em simulação.
- **revisor** confere tudo (coerência com a ficha, humanização, preços, links, pixel, uso honesto do material, entrega). Sem entrega verificada, a revisão avisa "não ativar a campanha antes da verificação" e segue.

### Fase 6: Pacote pra montagem manual (fim da esteira da agência)
- **gestor-de-trafego** escreve `11-campanha/anuncios.json` (um item por anúncio: arquivo, copy, título, descrição, botão, destino) e roda `python ferramentas/montagem.py <id> --registrar`, que gera `11-campanha/montagem-manual.md` com as UTMs e confere arquivos e links.
- Entrega final curta pro operador: produto especificado, preços, links (página, checkouts), **onde está o pacote** (`ofertas/<id>/11-campanha/montagem-manual.md`), o que ainda falta dele (material, entrega verificada) e a frase pra voltar: *"já subi a campanha, esse é o ID, analisa os últimos três dias"*. Tudo fica na pasta da oferta; nada na memória da conta.
- **Não espere** ele criar a campanha: a esteira termina aqui. `OFERTA.md` mostra "Pacote pronto. Próximo passo é seu".

### Depois: análise
Aplique as rotas de `referencias/coordenacao.md` conforme o gargalo, sem repetir a coleta.

Quando o operador voltar com o ID ("já subi a campanha, esse é o ID 120..."): **gestor-de-trafego** (`/trafego`) vincula (`oferta.py campanha <id> --id <ID>`) e começa pela leitura do período pedido. Ele recomenda manter, pausar, retestar ou escalar; quem executa é o operador no Gerenciador.

## Voltar e refazer (em linguagem comum)
Use a skill `/oferta` (mesmo vocabulário): "abre minha oferta do Atlas", "refaz só a página", "troca o preço do Premium", "cria outra versão dos anúncios", "volta pra modelagem 4", "já fiz o produto, usa essa capa e essas três páginas", "o produto está pronto, usa esse link", "me mostra tudo que preciso pra subir na Meta".

## Regras do orquestrador
- Nunca chama um produtor de material (não existe mais) nem espera o material do operador pra seguir.
- Nesta esteira, entregue apenas o pacote manual. Só a pedido separado use `/subir-campanha` para rascunho. Ativar exige ordem explícita, IDs e gasto confirmados. Pesquisa na Biblioteca de Anúncios e leitura de resultados continuam.
- Nunca cria produto sem a Parada 4. Nunca gera com crédito pago sem a Parada 5.
- Toda mudança de estado passa pelo `oferta.py`.
- Especialista falhou ou faltou ferramenta: `oferta.py fase <id> <parte> bloqueada --bloqueio "<o que falta>"`, siga com o resto e reporte no fim. Falta de material do operador é pendência, não motivo pra parar a oferta.
- Conflito: a ficha aprovada vence; dúvida vira pendência (`oferta.py pendencia <id> "..."`).
- Paralelize só o independente. O que depende de outro arquivo espera ele existir.
- Respostas ao operador: curtas, em português, sem relatório de passos.
