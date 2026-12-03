---
name: nova-oferta
description: Orquestra a agência inteira e abre o escritório no localhost - da mineração (ou de um link/material de concorrente, ou de uma oferta já salva) até a campanha pausada e o acompanhamento do gestor de tráfego. Aceita nicho, link de oferta específica, texto da página, prints, transcrição de X1 ou "continua a oferta X". Use quando o Rafael pedir "nova oferta", "monta uma oferta", "minera e monta", mandar link de concorrente pra virar oferta, ou pedir pra retomar uma oferta.
---
# Nova oferta (orquestrador)

Você é o gerente (age como o agente `ceo`). Não faz o trabalho dos especialistas (`.claude/agents/`): distribui, acompanha, junta e cobra qualidade. **O estado de cada oferta vive em `ofertas/<id>/oferta.json`, lido e escrito só por `python ferramentas/oferta.py`**, e o índice legível é `ofertas/<id>/OFERTA.md`.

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
4. Retomada: rode `python ferramentas/oferta.py estado <id>` e continue **da parte indicada em "De onde continuar"**. Partes concluídas não são refeitas; partes "revisar" são revisadas, não recriadas. Recursos já criados (produto, flow, campanha) são reaproveitados pelo id.

## Fluxo principal
Mineração → **escolha da referência (Rafael)** → raio-X → 10 modelagens → **escolha da modelagem (Rafael)** → GPS da escolhida → **ficha aprovada (Rafael)** → produção (produto, página ou X1, criativos) → **cadastro/flow (Rafael confirma)** → plano de mídia → campanha pausada → revisão → acompanhamento pelo gestor de tráfego.

### Fase 1: Inteligência
1. **Referência.** Com nicho: o agente `minerador` executa a skill `minerador-de-oferta` (a mesma de `/minerar`: uma rodada de buscas, uma oferta por linha). Ela mostra o top 5 com links e destino e **para: "Qual eu destrincho?"**. Com link ou material: pule a mineração; o minerador só monta o cartão `01-referencia/referencia.md`.
   **PARADA 1 (escolha da oferta original):** espere o Rafael. Registro: `oferta.py escolha <id> referencia ...`.
2. **analista-de-oferta** → `02-raio-x/raio-x.md` (🔵 Raio-X, o que provavelmente faz vender, DNA a preservar), método em `referencias/arquiteto-de-modelagem.md`.
3. **gerador-de-ideias** com o analista revisando → `03-modelagens/modelagens.md`: tabela das dez + dez fichas completas (verde, amarela, vermelha; Básico e Completo com preço sugerido e 3 bônus).
   **PARADA 2 (escolha da modelagem):** mostre a tabela e as dez fichas e pergunte **"Qual das 10 modelagens você escolhe?"**. Se houver seletor que comporte as dez, use escolha única (número, cor, título); senão, aceite número ou título no chat. Ao responder "a 4": copie a ficha exata da 4 pra `escolhida.md` e registre `oferta.py escolha <id> modelagem 4 --cor ... --titulo ...`.
   As duas escolhas são separadas e são do Rafael. Se ele delegar uma delas, escolha, registre com `--delegada --motivo` e diga o motivo.

### Fase 2: Oferta
4. **gps-da-oferta** com o **pesquisador-de-publico** → `04-gps/gps.md` (uma pesquisa só por oferta, país e idioma, sobre a **modelagem escolhida**, inclusive quando ela mudou de nicho).
5. **estrategista-de-oferta** → `05-ficha/ficha.md` (preços e bônus confirmados; números de mídia).
   **PARADA 3 (ficha):** ficha resumida (título, promessa, entrega, planos e preços, 3 bônus, escada, canal, mercado, CPA máximo). Aprovou: `oferta.py aprovar <id> ficha`.

### Fase 3: Produção (paralelo, todos lendo a ficha aprovada)
- **produtor-do-material**: amostra (3 unidades) primeiro → libera página, X1 e criativos; depois produto final; depois entrega verificada.
- **copywriter-anuncio**, **pesquisador-organico**
- **copywriter-pagina** → `07-pagina/briefing.json` (se tem Direct)
- **cadastro-de-produto** prepara o rascunho (se tem Direct ou link de pagamento)
- **montador-x1** escreve `09-x1/mensagens.md` (se tem X1)
- **gestor-de-trafego** escreve `11-campanha/plano-de-midia.md`

**PARADA 4 (ação real):** um pedido só: "posso cadastrar o produto na <plataforma> e criar o flow na Leona?" com o resumo. Uma confirmação vale pros dois.

### Fase 4: Montagem
- **cadastro-de-produto** cria (ou reaproveita) produto, bumps e upsell; registra ids e links de checkout.
- **montador-x1** duplica o template e cria o flow; registra o id.
- **construtor-de-pagina** roda a skill `pagina-low-ticket` (`da_oferta.py <id> --conferir`) e publica.
- **criativos**: **PARADA 5 (créditos)** antes de qualquer geração paga, com a estimativa do lote. O resto não espera.

### Fase 5: Campanha
- **gestor-de-campanha** monta o plano de mídia do gestor de tráfego, TUDO PAUSADO, registrando cada id.

### Fase 6: Revisão e entrega
- **revisor** confere o pacote (bloqueia publicação sem entrega verificada).
- Entrega final curta: produto, preços, links (página, checkouts, flow, campanha em rascunho), o que está pendente e o que o Rafael faz pra publicar. Flow criado: `09-x1/flow.md` da oferta + recurso registrado (ver `referencias/leona/padroes.md`); nada na memória da conta.

### Depois: acompanhamento
Dias depois ("como tá a campanha do Atlas?"): **gestor-de-trafego** (`/trafego <id> <período>`). Publicar, pausar anúncio ativo, mudar orçamento ou aumentar gasto só com o ok explícito do Rafael.

## Voltar e refazer (em linguagem comum)
Use a skill `/oferta` (mesmo vocabulário): "abre minha oferta do Atlas", "refaz só a página", "troca o preço do Premium", "cria outra versão dos anúncios", "volta pra modelagem 4".

## Regras do orquestrador
- Nunca publica campanha, nunca ativa nada que gaste dinheiro, nunca cria produto/flow sem a Parada 4.
- Toda mudança de estado passa pelo `oferta.py` (ele também registra o evento do escritório). Eventos extras: `python escritorio/evento.py <agente> <tipo> "<msg>" --oferta <id>`.
- Especialista falhou ou faltou ferramenta: `oferta.py fase <id> <parte> bloqueada --bloqueio "<o que falta>"`, siga com o resto e reporte no fim.
- Conflito: a ficha aprovada vence; dúvida vira pendência (`oferta.py pendencia <id> "..."`).
- Paralelize só o independente. O que depende de outro arquivo espera ele existir.
- Respostas ao Rafael: curtas, em português, sem relatório de passos.
