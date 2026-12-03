---
name: nova-oferta
description: Orquestra a agência inteira e abre o escritório no localhost - da mineração (ou de um link/material de concorrente, ou de uma oferta já salva) até o pacote pronto pro Rafael montar a campanha no Gerenciador de Anúncios, e a análise depois que ele rodar. O entregável e a campanha na Meta são feitos à mão pelo Rafael; a agência especifica o produto, faz página ou X1, checkout, criativos e o pacote de montagem. Aceita nicho, link de oferta específica, texto da página, prints, transcrição de X1 ou "continua a oferta X". Use quando o Rafael pedir "nova oferta", "monta uma oferta", "minera e monta", mandar link de concorrente pra virar oferta, ou pedir pra retomar uma oferta.
---
# Nova oferta (orquestrador)

Você é o gerente (age como o agente `ceo`). Não faz o trabalho dos especialistas (`.claude/agents/`): distribui, acompanha, junta e cobra qualidade. **O estado de cada oferta vive em `ofertas/<id>/oferta.json`, lido e escrito só por `python ferramentas/oferta.py`**, e o índice legível é `ofertas/<id>/OFERTA.md`.

**Duas coisas são do Rafael, feitas à mão, fora da agência:** o entregável (a agência só especifica o que ele vai produzir) e a criação da campanha no Gerenciador de Anúncios (a agência entrega o pacote de montagem e depois analisa). Nenhum agente produz conteúdo do produto nem cria, duplica ou edita campanha, conjunto, anúncio ou rascunho na Meta, nem pausado.

## Passo 0: abrir o escritório e registrar a oferta (sempre, antes de qualquer outra coisa)
1. Descubra o tipo de entrada:
   - **nicho** ("atlas de fisioterapia no México") → `--entrada nicho "<nicho>"`
   - **link de oferta específica** (Biblioteca, página, WhatsApp) → `--entrada link "<url>"`: é a escolha do Rafael, começa pelo raio-X
   - **material** (texto da página, prints, transcrição de X1) → `--entrada material "<descrição curta>"` e salve o material em `01-referencia/fontes/`. Se ele estiver mandando em partes, espere ele dizer que terminou.
   - **"continua a oferta X" / "abre minha oferta do Atlas"** → `python ferramentas/oferta.py encontrar "<o que ele disse>"`. Uma oferta: use. Várias: pergunte qual (mostre id e nome). Pasta antiga sem `oferta.json`: `python ferramentas/oferta.py migrar ofertas/<pasta>`. **Não crie oferta nova.**
2. Oferta nova: `python ferramentas/oferta.py nova <slug-curto> --entrada <tipo> "<valor>" --mercado <BR|MX|...> --canal <x1|direct|os-dois>` (sem canal: `os-dois`; o estrategista recomenda). O id impresso é estável: não renomeie a pasta depois, o nome comercial fica no `oferta.json`.
3. Marque como atual e abra o escritório: `python escritorio/abrir.py --oferta <id>`
   - Linha `ESCRITORIO <url> reaproveitado|iniciado` → diga o endereço numa linha.
   - Linha `ESCRITORIO remoto` (sessão na nuvem) → repasse as 3 instruções que ele imprimiu, numa mensagem curta, e siga o trabalho. Ao fim de cada fase faça commit e push de `escritorio/eventos.jsonl` e `ofertas/<id>/` pra o escritório do PC enxergar.
   - Se outro programa ocupava a porta, o script já usou a próxima e não mexeu no outro: informe a porta usada.
4. Retomada: rode `python ferramentas/oferta.py estado <id>` e continue **da parte indicada em "De onde continuar"**. Partes concluídas não são refeitas; partes "revisar" são revisadas, não recriadas. Recursos já criados (produto no checkout, flow) são reaproveitados pelo id. Ofertas antigas com campanha montada pela agência continuam como estão (a parte antiga aparece como histórico em `OFERTA.md`).

## Fluxo principal
Mineração → **escolha da referência (Rafael)** → raio-X → 10 modelagens → **escolha da modelagem (Rafael)** → GPS → **ficha aprovada (Rafael)** → página ou X1, checkout quando aplicável e criativos → revisão → **pacote pronto pro Rafael montar a campanha** → análise depois que ele rodar.

Em paralelo, a partir da ficha aprovada: **o Rafael produz o entregável** (pasta `06-produto/`). A esteira não espera por ele. Quem depende do material avança no que dá e registra exatamente o que falta.

### Fase 1: Inteligência
1. **Referência.** Com nicho: o agente `minerador` executa a skill `minerador-de-oferta` (a mesma de `/minerar`: uma rodada de buscas, uma oferta por linha). Ela mostra o top 5 com links e destino e **para: "Qual eu destrincho?"**. Com link ou material: pule a mineração; o minerador só monta o cartão `01-referencia/referencia.md`.
   **PARADA 1 (escolha da oferta original):** espere o Rafael. Registro: `oferta.py escolha <id> referencia ...`.
2. **analista-de-oferta** → `02-raio-x/raio-x.md` (🔵 Raio-X, o que provavelmente faz vender, DNA a preservar), método em `referencias/arquiteto-de-modelagem.md`.
3. **gerador-de-ideias** com o analista revisando → `03-modelagens/modelagens.md`: tabela das dez + dez fichas completas (verde, amarela, vermelha; Básico e Completo com preço sugerido e 3 bônus).
   **PARADA 2 (escolha da modelagem):** mostre a tabela e as dez fichas e pergunte **"Qual das 10 modelagens você escolhe?"**. Se houver seletor que comporte as dez, use escolha única (número, cor, título); senão, aceite número ou título no chat. Ao responder "a 4": copie a ficha exata da 4 pra `escolhida.md` e registre `oferta.py escolha <id> modelagem 4 --cor ... --titulo ...`.
   As duas escolhas são separadas e são do Rafael. Se ele delegar uma delas, escolha, registre com `--delegada --motivo` e diga o motivo.

### Fase 2: Oferta
4. **gps-da-oferta** com o **pesquisador-de-publico** → `04-gps/gps.md` (uma pesquisa só por oferta, país e idioma, sobre a **modelagem escolhida**, inclusive quando ela mudou de nicho).
5. **estrategista-de-oferta** → `05-ficha/ficha.md` (preços e bônus confirmados, números de mídia e a seção **"O que o Rafael vai produzir"**: produto, nicho, público, mecanismo, formato, quantidade, planos e bônus).
   **PARADA 3 (ficha):** ficha resumida (título, promessa, entrega, o que ele vai produzir, planos e preços, 3 bônus, escada, canal, mercado, CPA máximo). Aprovou: `oferta.py aprovar <id> ficha`. Diga numa linha onde ele coloca o material: `ofertas/<id>/06-produto/` (capa, amostras, final, bônus; explicado em `06-produto/LEIA-ME.md`) ou um link na conversa.

### Fase 3: Produção da agência (paralelo, todos lendo a ficha aprovada)
- **copywriter-anuncio**, **pesquisador-organico**
- **copywriter-pagina** → `07-pagina/briefing.json` (se tem Direct)
- **cadastro-de-produto** prepara o rascunho (se tem Direct ou link de pagamento)
- **montador-x1** escreve `09-x1/mensagens.md` (se tem X1)
- **gestor-de-trafego** escreve `11-campanha/plano-de-midia.md`
- Material do Rafael: **ninguém produz.** Se já chegou alguma coisa, registre com `oferta.py material <id> --tipo ...` e passe pros que usam. Se não chegou, siga; o que falta aparece em `OFERTA.md` > Material.

**PARADA 4 (ação real):** um pedido só: "posso cadastrar o produto na <plataforma> e criar o flow na Leona?" com o resumo. Uma confirmação vale pros dois.

### Fase 4: Montagem (página, X1, checkout, criativos)
- **cadastro-de-produto** cria (ou reaproveita) produto, bumps e upsell; registra ids e links de checkout. Sem o produto final do Rafael, deixa o entregável pendente e registra o bloqueio exato.
- **montador-x1** duplica o template e cria o flow; registra o id. Mídias de demonstração só com amostras reais dele.
- **construtor-de-pagina** roda a skill `pagina-low-ticket` (`da_oferta.py <id> --conferir`) e publica. Faz os mockups a partir da capa real; sem capa, mockup em CSS e pendência registrada.
- **criativos**: **PARADA 5 (créditos)** antes de qualquer geração paga, com a estimativa do lote. O resto não espera. Demonstrações e mockups só com o material do Rafael; o que faltar fica marcado em `criativos.md`.
- Nunca apresente página interna inventada como amostra real do produto.

### Fase 5: Revisão
- **revisor** confere tudo (coerência com a ficha, humanização, preços, links, pixel, uso honesto do material, entrega). Sem entrega verificada, a revisão avisa "não ativar a campanha antes da verificação" e segue.

### Fase 6: Pacote pra montagem manual (fim da esteira da agência)
- **gestor-de-trafego** escreve `11-campanha/anuncios.json` (um item por anúncio: arquivo, copy, título, descrição, botão, destino) e roda `python ferramentas/montagem.py <id> --registrar`, que gera `11-campanha/montagem-manual.md` com as UTMs e confere arquivos e links.
- Entrega final curta pro Rafael: produto especificado, preços, links (página, checkouts, flow), **onde está o pacote** (`ofertas/<id>/11-campanha/montagem-manual.md`), o que ainda falta dele (material, entrega verificada) e a frase pra voltar: *"já subi a campanha, esse é o ID, analisa os últimos três dias"*. Flow criado: `09-x1/flow.md` da oferta + recurso registrado (ver `referencias/leona/padroes.md`); nada na memória da conta.
- **Não espere** ele criar a campanha: a esteira termina aqui. `OFERTA.md` mostra "Pacote pronto. Próximo passo é seu".

### Depois: análise
Quando o Rafael voltar com o ID ("já subi a campanha, esse é o ID 120..."): **gestor-de-trafego** (`/trafego`) vincula (`oferta.py campanha <id> --id <ID>`) e começa pela leitura do período pedido. Ele recomenda manter, pausar, retestar ou escalar; quem executa é o Rafael no Gerenciador.

## Voltar e refazer (em linguagem comum)
Use a skill `/oferta` (mesmo vocabulário): "abre minha oferta do Atlas", "refaz só a página", "troca o preço do Premium", "cria outra versão dos anúncios", "volta pra modelagem 4", "já fiz o PDF, usa essa capa e essas três páginas", "o produto está pronto, usa esse link", "me mostra tudo que preciso pra subir na Meta".

## Regras do orquestrador
- Nunca chama um produtor de material (não existe mais) nem espera o material do Rafael pra seguir.
- Nunca cria, duplica ou edita nada na Meta Ads (campanha, conjunto, anúncio, rascunho, mídia na conta). Pesquisa na Biblioteca de Anúncios e leitura de resultados continuam.
- Nunca cria produto/flow sem a Parada 4. Nunca gera com crédito pago sem a Parada 5.
- Toda mudança de estado passa pelo `oferta.py` (ele também registra o evento do escritório). Eventos extras: `python escritorio/evento.py <agente> <tipo> "<msg>" --oferta <id>`.
- Especialista falhou ou faltou ferramenta: `oferta.py fase <id> <parte> bloqueada --bloqueio "<o que falta>"`, siga com o resto e reporte no fim. Falta de material do Rafael é pendência, não motivo pra parar a oferta.
- Conflito: a ficha aprovada vence; dúvida vira pendência (`oferta.py pendencia <id> "..."`).
- Paralelize só o independente. O que depende de outro arquivo espera ele existir.
- Respostas ao Rafael: curtas, em português, sem relatório de passos.
