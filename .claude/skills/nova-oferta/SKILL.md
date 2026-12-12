---
name: nova-oferta
description: Orquestra a agência inteira - da mineração (ou de um link/material de concorrente, ou de uma oferta já salva) até o pacote pronto pro operador montar a campanha no Gerenciador de Anúncios, e a análise depois que ele rodar. O entregável sai como webapp gerado no Codex a partir do prompt que a agência escreve; a campanha na Meta é feita à mão pelo operador; a agência especifica o produto, faz página (TSL ou VSL), checkout, criativos e o pacote de montagem. Aceita nicho, link de oferta específica, texto da página, prints, transcrição de VSL ou "continua a oferta X". Use quando o operador pedir "nova oferta", "monta uma oferta", "minera e monta", mandar link de concorrente pra virar oferta, ou pedir pra retomar uma oferta.
---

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
2. Em criação nova, use o formulário de mineração da skill minerador-de-oferta, incluindo canal. Registre `python ferramentas/oferta.py nova <id> --entrada <tipo> "<valor>" --mercado <país> --idioma <BCP47> --moeda <ISO> --moeda-midia <ISO> --moeda-recebimento <ISO> --fuso <IANA> --canal <tsl|vsl|whatsapp>`. Omitir campos desconhecidos, confirmar antes do cálculo. Na comparação use IDs irmãos. Evite perguntar dados recebidos.
3. Marque como atual: `python ferramentas/oferta.py atual <id>`
4. Retomada: rode `python ferramentas/oferta.py estado <id>` e continue **da parte indicada em "De onde continuar"**. Partes concluídas não são refeitas; partes "revisar" são revisadas, não recriadas. Recursos já criados (produto no checkout, pixel) são reaproveitados pelo id. Ofertas antigas com campanha montada pela agência continuam como estão (a parte antiga aparece como histórico em `OFERTA.md`).

## Fluxo principal
Mineração → **escolha da referência (O operador)** → raio-X → 10 modelagens → **escolha da modelagem (O operador)** → GPS → **ficha aprovada (O operador)** → página, checkout e criativos → revisão → **pacote pronto pro operador montar a campanha** → análise depois que ele rodar.

Em paralelo, a partir da ficha aprovada: **a agência escreve `06-produto/prompt-codex.md`** (ver `referencias/entregavel-codex.md`) e o operador roda no Codex pra gerar o webapp do entregável (pasta `06-produto/`). A esteira não espera por ele. Quem depende do material avança no que dá e registra exatamente o que falta.

### Fase 1: Inteligência
1. **Referência.** Com nicho: o agente `minerador` executa a skill `minerador-de-oferta` (a mesma de `/minerar`: uma rodada de buscas, uma oferta por linha). Ela mostra o top 5 com links e destino e **para: "Qual eu destrincho?"**. Com link ou material: pule a mineração; o minerador só monta o cartão `01-referencia/referencia.md`.
   **PARADA 1 (escolha da oferta original):** espere o operador. Registro: `oferta.py escolha <id> referencia ...`.
2. **analista-de-oferta** → `02-raio-x/raio-x.md` (🔵 Raio-X, o que provavelmente faz vender, DNA a preservar), método em `referencias/arquiteto-de-modelagem.md`.
3. **gerador-de-ideias** com o analista revisando → `03-modelagens/modelagens.md`: tabela das dez + dez fichas completas (verde, amarela, vermelha; Básico e Completo com preço sugerido e 3 bônus).
   **PARADA 2 (escolha da modelagem):** mostre a tabela e as dez fichas e pergunte **"Qual das 10 modelagens você escolhe?"**. Se houver seletor que comporte as dez, use escolha única (número, cor, título); senão, aceite número ou título no chat. Ao responder "a 4": copie a ficha exata da 4 pra `escolhida.md` e registre `oferta.py escolha <id> modelagem 4 --cor ... --titulo ...`.
   As duas escolhas são separadas e são do operador. Se ele delegar uma delas, escolha, registre com `--delegada --motivo` e diga o motivo.

### Fase 2: Oferta
4. **gps-da-oferta** com o **pesquisador-de-publico** → `04-gps/gps.md` (uma pesquisa só por oferta, país e idioma, sobre a **modelagem escolhida**, inclusive quando ela mudou de nicho).
5. **estrategista-de-oferta** → `05-ficha/ficha.md` (preços e bônus confirmados, números de mídia e a seção **"O que o operador vai produzir"**: produto, nicho, público, mecanismo, formato, quantidade, planos e bônus).
   **PARADA 3 (ficha):** ficha resumida (título, promessa, entrega, o que ele vai produzir, planos e preços, 3 bônus, escada, destino (TSL ou VSL), mercado, CPA máximo). Aprovou: `oferta.py aprovar <id> ficha`. Logo depois escreva `06-produto/prompt-codex.md` seguindo `referencias/entregavel-codex.md` e entregue o caminho. Diga numa linha onde ele coloca o material: `ofertas/<id>/06-produto/` (capa, amostras, final, bônus; explicado em `06-produto/LEIA-ME.md`) ou um link na conversa.

### Fase 3: Produção da agência (paralelo, todos lendo a ficha aprovada)
- **copywriter-anuncio** (antes, pergunte white, black ou um de cada, como em `referencias/formularios.md` > 4; depois **PARADA 4.5 (formulário de criativos)**: abra o formulário da `criativos-white`/`-black` e espere a resposta "Detalhes do criativo"; nenhum agente escreve copy ou roteiro antes. Só então as skills `criativos-white`/`-black`, que puxam o `copy-de-anuncio`; teste inicial sem variação de gancho; pergunta a quantidade de anúncios e propõe uma fatia de público por criativo a partir do GPS, regra 13), **pesquisador-organico**
- **copywriter-pagina** → `07-pagina/briefing.json`
- **cadastro-de-produto** prepara o rascunho
- **gestor-de-trafego** escreve `11-campanha/plano-de-midia.md`
- Material do operador: **ninguém produz.** Se já chegou alguma coisa, registre com `oferta.py material <id> --tipo ...` e passe pros que usam. Se não chegou, siga; o que falta aparece em `OFERTA.md` > Material.

**Cadastro externo.** Confirmar separadamente os recursos a criar na plataforma e os valores. Aprovação da ficha não libera a operação.

### Fase 4: Montagem (página, checkout, criativos)
- Cadastro autorizado pela operação específica. No X1 direto o especialista-x1 valida a rota de pagamento e registra fluxo em 09-whatsapp/fluxo.md. Registro da fase checkout cobre essa verificação.
- Para sites, construtor-de-pagina gera prévia local com --previa. Após a conferência de links e preços, executar da_oferta.py <id> --conferir. Publicar apenas após revisão e autorização expressa. Para X1 direto, validar conversa sem página.
- **criativos**: **PARADA 5 (créditos)** antes de qualquer geração paga, com a estimativa do lote. O resto não espera. Demonstrações e mockups só com o material do operador; o que faltar fica marcado em `criativos.md`.
- Nunca apresente página interna inventada como amostra real do produto.

### Fase 5: Revisão
- **revisor** confere tudo (coerência com a ficha, humanização, preços, links, pixel, uso honesto do material, entrega). Sem entrega verificada, a revisão avisa "não ativar a campanha antes da verificação" e segue.

### Fase 6: Pacote pra montagem manual (fim da esteira da agência)
- **gestor-de-trafego** escreve `11-campanha/anuncios.json` (um item por anúncio: arquivo, copy, título, descrição, botão, destino) e roda `python ferramentas/montagem.py <id> --registrar`, que gera `11-campanha/montagem-manual.md` com as UTMs e confere arquivos e links.
- Entrega final curta pro operador: produto especificado, preços, links (página, checkouts), **onde está o pacote** (`ofertas/<id>/11-campanha/montagem-manual.md`), o que ainda falta dele (material, entrega verificada) e a frase pra voltar: *"já subi a campanha, esse é o ID, analisa os últimos três dias"*. Tudo fica na pasta da oferta; nada na memória da conta.
- **Não espere** ele criar a campanha: a esteira termina aqui. `OFERTA.md` mostra "Pacote pronto. Próximo passo é seu".

### Depois: análise
Quando o operador voltar com o ID ("já subi a campanha, esse é o ID 120..."): **gestor-de-trafego** (`/trafego`) vincula (`oferta.py campanha <id> --id <ID>`) e começa pela leitura do período pedido. Ele recomenda manter, pausar, retestar ou escalar; quem executa é o operador no Gerenciador.

## Voltar e refazer (em linguagem comum)
Use a skill `/oferta` (mesmo vocabulário): "abre minha oferta do Atlas", "refaz só a página", "troca o preço do Premium", "cria outra versão dos anúncios", "volta pra modelagem 4", "já fiz o produto, usa essa capa e essas três páginas", "o produto está pronto, usa esse link", "me mostra tudo que preciso pra subir na Meta".

## Regras do orquestrador
- Nunca chama um produtor de material (não existe mais) nem espera o material do operador pra seguir.
- Nunca cria, duplica ou edita nada na Meta Ads (campanha, conjunto, anúncio, rascunho, mídia na conta). Pesquisa na Biblioteca de Anúncios e leitura de resultados continuam.
- Nunca cria produto sem a Parada 4. Nunca gera com crédito pago sem a Parada 5.
- Toda mudança de estado passa pelo `oferta.py`.
- Especialista falhou ou faltou ferramenta: `oferta.py fase <id> <parte> bloqueada --bloqueio "<o que falta>"`, siga com o resto e reporte no fim. Falta de material do operador é pendência, não motivo pra parar a oferta.
- Conflito: a ficha aprovada vence; dúvida vira pendência (`oferta.py pendencia <id> "..."`).
- Paralelize só o independente. O que depende de outro arquivo espera ele existir.
- Respostas ao operador: curtas, em português, sem relatório de passos.
