<div align="center">

# 🏭 Agência de Ofertas

### 17 agentes de IA que levam uma oferta low ticket da mineração até o pacote pronto pra você subir na Meta, analisam o tráfego depois e não param de estudar o mercado

**Mineração → Referência → Raio-X → 10 modelagens → GPS → Ficha → Página ou X1 → Criativos → Revisão → Pacote de montagem → Análise**

*Você produz o entregável e cria a campanha no Gerenciador. O resto é da agência.*

<br>

![Claude Code](https://img.shields.io/badge/Claude_Code-Projetos-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
![Agentes](https://img.shields.io/badge/agentes-17-1f6feb?style=for-the-badge)
![Canais](https://img.shields.io/badge/canais-X1_%2B_Direct-2ea043?style=for-the-badge)
![Mercados](https://img.shields.io/badge/mercados-BR_·_MX_·_LATAM-f0b72f?style=for-the-badge)
![Licença](https://img.shields.io/badge/licença-MIT-8b949e?style=for-the-badge)

<br>

```
/nova-oferta atlas visual de fisioterapia pro México, X1 e Direct
```

*Você manda uma linha. O escritório abre no navegador, a agência minera, para pra você escolher a referência e a modelagem, fecha a ficha do que você vai produzir, monta página ou X1, checkout e criativos e termina com um resumo, anúncio por anúncio, pra você criar a campanha no Gerenciador. Depois você manda o ID e ela analisa.*

</div>

---

## ⚡ Em 30 segundos

| | |
|---|---|
| 🎯 **O que faz** | Pega um nicho ou o link de um concorrente e entrega a oferta pronta: especificação do produto, página, checkout, flow de WhatsApp, criativos e o pacote de montagem da campanha. |
| ✋ **O que é seu** | **O entregável** (a ficha diz exatamente o que produzir; você põe os arquivos em `06-produto/` ou manda o link) e **a campanha na Meta** (você cria no Gerenciador com `11-campanha/montagem-manual.md`). |
| 🛣️ **Dois caminhos** | **X1**: anúncio → WhatsApp → flow na Leona → Pix/SPEI/OXXO<br>**Direct**: anúncio → página → checkout Wiapy/Hotmart |
| 🙋 **Quanto você trabalha** | Escolhe a oferta original, escolhe 1 das 10 modelagens, aprova a ficha, produz o material, autoriza cadastro e créditos e cria a campanha. A agência não espera seu material pra seguir. |
| 🔁 **Voltar depois** | Cada oferta tem um id e um `OFERTA.md` que diz o que foi escolhido, o que está aprovado, os links ativos e de onde continuar. |
| 🛡️ **O que a agência nunca faz** | Criar, duplicar ou editar campanha, conjunto, anúncio ou rascunho na Meta; inventar página interna como amostra do seu produto. Cadastro, flow e crédito de IA só com o seu ok. |

---

## 🏢 O escritório

<div align="center">
<img src="docs/escritorio.png" alt="Escritório 3D da agência" width="900">
</div>

Os agentes trabalham num escritório 3D que você abre no navegador. Cada um tem a sua mesa, o CEO fica na sala de vidro, os balões mostram o que cada um está fazendo e as linhas azuis aparecem quando um passa trabalho pro outro. Verde é trabalhando, amarelo é esperando você.

O `/nova-oferta` abre o escritório sozinho. Pra abrir na mão:
```bash
python escritorio/abrir.py            # agentes rodando no seu PC
python escritorio/abrir.py --github   # agentes rodando no Projeto (nuvem): eventos e ofertas vêm do GitHub
```
Ele reaproveita o servidor se já estiver de pé e, se outro programa estiver na porta 8765, usa a próxima sem mexer no outro. O painel mostra a oferta atual, a fase, quem está com a bola, bloqueios e a última atualização, e o selo do topo diz se é **ao vivo**, **desatualizado** ou **demonstração** (`/?demo`).

Pergunte ao **CEO** a qualquer momento: *"como tá?"*

---

## 🗺️ Como a esteira roda

```mermaid
flowchart LR
    A([🔎 Minerador]) --> P1{{"🙋 1. escolhe a<br/>oferta original"}}
    P1 --> B([🧬 Analista<br/>raio-X + DNA]) --> C([💡 Gerador<br/>10 modelagens])
    C --> P2{{"🙋 2. escolhe 1<br/>das 10"}}
    P2 --> D([🧭 GPS do público]) --> E([📋 Estrategista])
    E --> P3{{"🙋 3. aprova a ficha"}}

    P3 -.-> F[["✋ Você produz o material<br/>capa · amostras · final"]]
    P3 --> G([✍️ Copy anúncio])
    P3 --> H([📝 Copy página])
    P3 --> O([🎵 Orgânico])
    P3 --> I([💬 Mensagens X1])
    P3 --> T([📊 Gestor de tráfego<br/>plano de mídia])

    H & I --> P4{{"🙋 4. autoriza cadastro + flow"}}
    P4 --> J([🧾 Checkout]) & K([🤖 Flow Leona]) & L([🌐 Página<br/>pagina-low-ticket])
    O & G --> M([🎬 Criativos]) --> P5{{"🙋 5. libera créditos"}}
    F -. mockups e amostras reais .-> L & M & K

    J & K & L & P5 --> R([✅ Revisor]) --> N([📦 Pacote de montagem<br/>11-campanha/montagem-manual.md])
    T --> N
    N --> P6[["✋ Você cria a campanha<br/>no Gerenciador e manda o ID"]] --> T2([📊 Tráfego<br/>lê resultados])

    classDef stop fill:#f0b72f,stroke:#9a6700,color:#000
    classDef voce fill:#d2f4ea,stroke:#1a7f64,color:#000
    class P1,P2,P3,P4,P5 stop
    class F,P6 voce
```

---

## 🧳 Numa conta nova (memória vazia)

O repositório é a memória da agência. Numa conta Claude zerada:
```bash
git clone https://github.com/RafaelMarutaka/agencia-de-ofertas && cd agencia-de-ofertas
pip install -r requirements.txt && python -m playwright install chromium
python -m unittest discover -s testes
python ferramentas/config.py iniciar        # cria privado/config.json (fora do git) pra você preencher
python ferramentas/config.py verificar      # o que já dá pra fazer e o que cada etapa precisa
```
Abra o Claude Code na pasta e rode `/nova-oferta`. Ofertas de outra conta: `python ferramentas/oferta.py importar <zip>`. Detalhes em [`referencias/portabilidade.md`](referencias/portabilidade.md).

---

## 🚀 Começando

1. **Projetos** → **Novo projeto** no Claude Code (ou abra a pasta do repositório no Claude Code do PC)
2. Em **Contexto**, adicione este repositório
3. `pip install -r requirements.txt` e `python -m playwright install chromium` (página e conferência no navegador)
4. Mande os prompts de configuração do [`PROMPTS.md`](PROMPTS.md) (1 a 4)
5. Primeiro teste sem gastar nada: `/minerar devocional e oração, Brasil`

### Comandos

| Comando | O que faz |
|---|---|
| `/nova-oferta <nicho \| link \| material>` | Abre o escritório, registra a oferta e roda a esteira |
| `/nova-oferta continua a oferta <nome>` | Acha a oferta salva e retoma da pendência certa |
| `/minerar <nicho>` = `/minerador-de-oferta` | Só mineração (mesma implementação), top 5 e parada pra escolher |
| `/oferta <pedido>` | Abre, retoma ou refaz parte: "refaz só a página", "troca o preço do Premium", "volta pra modelagem 4", "já fiz o PDF, usa essa capa e essas três páginas", "me mostra tudo que preciso pra subir na Meta" |
| `/gps-da-oferta` | GPS do público (dores contadas, one belief), na agência ou solto |
| `/trafego <oferta> <período>` | Plano de mídia, pacote de montagem, ou leitura de resultados da campanha que você criou ("já subi, esse é o ID"). Também as métricas diárias: "os 4 melhores criativos por CPA", "esse criativo sempre foi caro? dia a dia", "por que abandonamos esse anúncio?", "os dados estão em dia?" |
| `/aprendizado <frase ou pergunta>` | Histórico de aprendizado da oferta (X1, TSL e VSL): "troquei o gancho", "o checkout do Premium estava abrindo o Básico", "abre o histórico e mostra o que mudou desde a última rodada", "em que minuto a VSL mostra o produto e quantos chegaram lá?", "já tivemos esse erro?", "o que vale fazer agora?" |
| `/aprender <regra>` | Grava uma regra nova no lugar certo do repositório (ou só na oferta, se for decisão dela) |
| `/escritorio` | Abre o escritório 3D |
| `/pesquisa <pergunta>` | Pesquisador de mercado: "o que você aprendeu de novo?", "quanto da VTurb já foi estudado?", "quem você descobriu esta semana?", "o que apareceu de bom sobre vídeos editados com Claude?", "que técnica de edição já estudamos que serviria pra este criativo?" |
| `/pesquisa agendar` | (no Claude Desktop) cria as quatro tarefas agendadas da pesquisa com as frequências de `conhecimento/rotinas.json` |

### As paradas (e o que responder)

| Parada | Quando | Responda |
|:---:|---|---|
| **1** 🔎 | Saiu o top 5 da mineração | `Destrincha a 2.` |
| **2** 💡 | Saíram as 10 modelagens | `A 4.` (ou `escolhe você`) |
| **3** 📋 | Ficha pronta (preços, bônus, escada, canal) | `Ficha aprovada, pode seguir.` |
| **4** 🧾 | Antes de criar produto e flow | `Pode cadastrar o produto e criar o flow.` |
| **5** 🎬 | Antes de gastar crédito de IA | `Pode gerar.` |

### O que é seu (e como devolver pra agência)

| Você | Onde / como | Frase pra agência |
|---|---|---|
| Produz o entregável a partir da ficha aprovada (em paralelo, nada espera por ele) | arquivos em `ofertas/<id>/06-produto/` (`capa/`, `amostras/`, `final/`, `bonus/`) ou um link | `Já fiz o PDF, usa essa capa e essas três páginas na página de vendas.` · `O produto está pronto, usa esse link.` |
| Cria a campanha no Gerenciador de Anúncios | `ofertas/<id>/11-campanha/montagem-manual.md`: por anúncio, o arquivo, a copy, o botão e pra onde o clique leva (com UTMs) | `Me mostra tudo que preciso para subir essa oferta na Meta.` |
| Manda o ID pra análise | — | `Já subi a campanha, esse é o ID 120... Analisa os últimos três dias.` |

> [!IMPORTANT]
> A agência **não cria nada na Meta**: nem campanha, nem conjunto, nem anúncio, nem rascunho pausado. Publicar, pausar, escalar e mexer em orçamento é você quem faz. O gestor de tráfego lê os resultados e recomenda.

---

## 👥 O time

<table>
<tr><th colspan="3">👔 Diretoria</th></tr>
<tr><td><b>ceo</b></td><td>Coordena a esteira, cobra quem parou e te resume tudo em poucas linhas</td><td><code>OFERTA.md</code> de cada oferta</td></tr>

<tr><th colspan="3">🔎 Inteligência</th></tr>
<tr><td><b>minerador</b></td><td>Roda a skill minerador-de-oferta: Biblioteca + orgânico, uma oferta por linha, top 5</td><td><code>_mineracao/</code> · <code>01-referencia/</code></td></tr>
<tr><td><b>analista-de-oferta</b></td><td>Raio-X da original: o que faz vender e o DNA a preservar</td><td><code>02-raio-x/</code></td></tr>
<tr><td><b>gerador-de-ideias</b></td><td>10 modelagens (🟢 🟡 🔴) com planos, preços sugeridos e 3 bônus</td><td><code>03-modelagens/</code></td></tr>
<tr><td><b>gps-da-oferta</b></td><td>GPS do público: coleta real, dores contadas, inimigo, desejo, one belief, e a linguagem do público antes e depois da compra (na mesma coleta)</td><td><code>04-gps/</code></td></tr>
<tr><td><b>pesquisador-de-publico</b></td><td>Junta o que já foi achado e entrega uma pesquisa só por oferta, país e idioma</td><td><code>04-gps/</code></td></tr>
<tr><td><b>pesquisador-organico</b></td><td>Vídeos que estouraram no TikTok/Reels e os fundos que funcionam</td><td><code>10-anuncios/organico.md</code></td></tr>

<tr><th colspan="3">📋 Estratégia</th></tr>
<tr><td><b>estrategista-de-oferta</b></td><td>Ficha: o que você vai produzir (formato, quantidade, planos, bônus), preços confirmados, escada (com a jornada do comprador: quando cada bônus é usado, duplicidades, bump e upsell com evidência), canal, números de mídia</td><td><code>05-ficha/</code></td></tr>

<tr><th colspan="3">✍️ Produção</th></tr>
<tr><td><b>copywriter-anuncio</b></td><td>Ganchos, narração, texto principal</td><td><code>10-anuncios/copy-anuncios.md</code></td></tr>
<tr><td><b>copywriter-pagina</b></td><td>Briefing da página no formato da skill pagina-low-ticket + VSL, com a linguagem real do público que o GPS salvou</td><td><code>07-pagina/briefing.json</code></td></tr>
<tr><td><b>criativos</b></td><td>Vídeos Bia Feldman + filmes-em-codigo + Higgsfield/Flow; mockups e demonstrações com o seu material</td><td><code>10-anuncios/criativos/</code></td></tr>

<tr><th colspan="3">🔧 Montagem</th></tr>
<tr><td><b>construtor-de-pagina</b></td><td>Gera e confere a página (celular, desktop, botão de cada plano) com pixel; mockup e galeria com a sua capa e as suas páginas</td><td><code>07-pagina/site/</code> · <code>06-produto/mockups/</code></td></tr>
<tr><td><b>cadastro-de-produto</b></td><td>Produto, bump e upsell na Wiapy/Hotmart, ids registrados</td><td><code>08-checkout/</code></td></tr>
<tr><td><b>montador-x1</b></td><td>Flow na Leona a partir dos seus templates</td><td><code>09-x1/</code></td></tr>

<tr><th colspan="3">📣 Lançamento e tráfego</th></tr>
<tr><td><b>revisor</b></td><td>Coerência, humanização, links, pixel, uso honesto do seu material, entrega verificada e política da Meta</td><td><code>12-revisao/</code></td></tr>
<tr><td><b>gestor-de-trafego</b></td><td>Plano de mídia e pacote de montagem manual antes; com o ID da campanha que você criou, lê Meta, Utmify, Leona, player e checkout e diz o que manter, pausar, retestar ou escalar. Dono do histórico de aprendizado de cada oferta (mudanças, erros, leituras e decisões) e das métricas diárias por anúncio e por peça</td><td><code>11-campanha/</code> · <code>13-resultados/</code> · <code>14-aprendizado/</code></td></tr>

<tr><th colspan="3">📚 Pesquisa de mercado (roda sozinho)</th></tr>
<tr><td><b>pesquisador-de-mercado</b></td><td>Estuda quem faz bom trabalho em marketing digital e em vídeo editado com código e IA. Quatro rotinas agendadas no Claude Desktop: acervo da VTurb em lotes, novidades das fontes a cada 6 h, edição de vídeo terça e sexta, descoberta de players novos e grandes toda segunda. Guarda tudo com link e minuto e te avisa do que vale testar</td><td><code>conhecimento/</code></td></tr>
</table>

## 🧠 Aprender com as nossas ofertas

Cada oferta tem um **histórico só**, em `ofertas/<id>/14-aprendizado/`, pro X1 e pro Direct (TSL ou VSL). Ali fica:
- o que fizemos e por quê;
- que versão o público recebeu (flow, página, VSL, checkout, anúncio);
- o que aconteceu, que decisão tomamos e o que vale reaproveitar.

Funciona sem teste A/B: mudança manual sua e erro operacional entram do mesmo jeito. Nada é apagado. Correção, verificação e nova leitura entram datadas, junto com o motivo pelo qual a decisão antiga parecia razoável.

| Caminho | Unidade de entrada | O que separa |
|---|---|---|
| X1: anúncio → conversa → etapas do flow → pagamento | conversa (Meta ou Leona, dito qual) | instrução de pagamento, material recebido e confirmação financeira; OXXO dentro da janela não é perda; valor recebido na contribuição variável |
| TSL: anúncio → página em texto → checkout → pagamento | visita (sessão ou visitante único) | visita, seção vista, clique por botão, checkout carregado, pagamento iniciado, compra; botão que abre o plano errado é erro, não teste de copy |
| VSL: anúncio → página com vídeo → player → checkout → pagamento | visita, e plays pro vídeo | denominador de cada leitura (÷ visitas ou ÷ plays), minuto da demonstração, compras de quem não deu play |

**Como comparar:**
- X1 contra Direct: custo por comprador e margem após mídia por comprador, com volume e cobertura de atribuição.
- "Por 100 conversas" e "por 100 visitas" servem só pra diagnosticar cada canal.

Método completo: `referencias/aprendizado.md`. Pra ver funcionando, há duas ofertas de **exemplo** com dados fictícios: `ofertas/_exemplo-x1-mx/` e `ofertas/_exemplo-direct-br/`. Elas não entram nas buscas reais.

```bash
python ferramentas/aprendizado.py historico <oferta> --desde-rodada
```
Os outros comandos estão na skill `/aprendizado`.

## 🗣️ Linguagem do público e jornada do comprador

Duas melhorias dentro dos agentes que já existiam, sem etapa nova nem outra parada:

| Melhoria | Quem faz | Quando entra |
|---|---|---|
| **Linguagem do público**: palavras, verbos, gírias, expressões regionais, comparações e ditados, com trecho original, significado, região, fonte e situação; recorrente x isolada; antes da compra (problema, o que tentou, dúvidas, desejo) e depois (o que só percebeu ao usar, surpresa, expectativa errada, dificuldade, nova tarefa) | `gps-da-oferta` (com o `pesquisador-de-publico`), na mesma coleta | GPS, e de novo depois do lançamento com feedback, avaliações e suporte autorizados |
| **Usar essa linguagem na copy** | `copywriter-pagina` (TSL) e skill `arquiteto-vsl` (roteiro) | ao receber o briefing e em toda revisão de página ou roteiro, sem refazer a coleta |
| **Jornada do comprador**: quando cada bônus é usado, o que cada plano já inclui, bump repetindo bônus, bump e upsell em aberto com evidência, ofertas irmãs, instrução que falta no produto, adesão por plano | `estrategista-de-oferta` | dentro da ficha, depois da modelagem escolhida; com a escada aprovada, vira sugestão que só vale com o seu ok |

```bash
python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl --para tsl   # ou --para vsl
python ferramentas/jornada.py analisar <id>                  # "revise a jornada do comprador"
python ferramentas/jornada.py sugerir <id> --tipo upsell     # "me sugira um upsell"
python ferramentas/jornada.py ver <id>                       # o que escolhemos, por quê, o que está pendente
```
O Arquiteto de Modelagem continua criando as concepções e os bônus do Completo, sua escolha e a ficha aprovada continuam valendo, e o checkout só recebe o aprovado (`jornada.py para-checkout`). Métodos: `referencias/linguagem-do-publico.md` e `referencias/jornada-do-comprador.md`. Exemplo fictício: `exemplos/jornada/` (testes em `testes/test_jornada.py`).

## 📈 Métricas diárias por anúncio e por peça

A agência guarda **um registro por dia, anúncio e fonte** com contagens e valores: gasto, impressões, cliques no link, vídeo, conversas, páginas, checkouts, compras e receita. Junto vai o contexto:
- conta, campanha, conjunto, anúncio, criativo e peça;
- oferta, mercado, moeda e fuso;
- destino e versão do flow, da TSL, da VSL ou do checkout no ar naquele dia.

Importar de novo não duplica. Compra atrasada, OXXO confirmado e reembolso entram como **revisão** com o antes e o depois, e a versão antiga fica guardada. Assim dá pra responder:
- "qual é o resultado hoje?";
- "o que sabíamos quando decidimos parar esse criativo?".

**Os números reais não ficam aqui.** Ficam no repositório **privado** `RafaelMarutaka/agencia-de-ofertas-dados`, clonado ao lado deste. Aqui ficam só a implementação, os modelos e os exemplos fictícios de `exemplos/metricas/`.

| Você quer | Comando (`python ferramentas/metricas.py ...`) |
|---|---|
| Começar a acompanhar a campanha que você criou | `acompanhar <oferta> --conta act_... --campanha <ID> --mercado --moeda --fuso --canal --destino --objetivo --cpa-alvo` |
| Atualizar (todo dia; reconsulta os dias que ainda mudam) | `sincronizar` e depois `python ferramentas/dados.py salvar` |
| Ver se está em dia | `status` (também no índice da oferta e no escritório: 📈 em dia, 📉 dias pendentes) |
| Em qual conta rodou / melhores criativos | `contas --oferta X`, `ranking --oferta X [--por peca] [--criterio cpa] [--conta --pais --canal]` |
| Comparar, gancho, dia a dia, história do anúncio | `comparar <ids>`, `gancho --oferta X`, `diario <anúncio>`, `historia <anúncio>` |
| X1 com conversa barata e pouca compra / onde o Direct perde | `x1-conversas --oferta X`, `funil --oferta X` |
| O mesmo vídeo em outras ofertas / por que paramos | `reuso <peça ou anúncio>`, `abandono <anúncio>` |

Os rankings sempre dizem o critério, o período, o gasto e o volume. Um primeiro lugar com uma compra ganha o aviso "pouca evidência". Anúncio com gasto e zero compra aparece com o gasto e o CPA "sem valor". Método e fórmulas: [`referencias/metricas.md`](referencias/metricas.md).

Pra ver funcionando com dados fictícios:
```bash
python exemplos/metricas/montar_demo.py /tmp/dados-demo
```
```bash
python ferramentas/metricas.py --dados /tmp/dados-demo ranking --oferta guia
```

## 📚 Pesquisa de mercado

O `pesquisador-de-mercado` lê as fontes pelo **navegador integrado do Claude Desktop**. Seu navegador pessoal só entra numa etapa que comprovadamente não abre no Claude Desktop, só pra ler aquela fonte e sem guardar dado de sessão. Ele roda em quatro rotinas independentes, com frequência em `conhecimento/rotinas.json`:

| Rotina | Frequência | O que faz |
|---|---|---|
| Acervo VTurb | a cada 3 h, um lote de até 50 min | episódios dos últimos 6 meses, do mais novo pro mais antigo, inteiros, em blocos com minuto de retomada e cobertura por episódio |
| Novidades das fontes | a cada 6 h | o que cada fonte acompanhada postou desde o último item lido |
| Edição de vídeo | terça e sexta | X e YouTube, depois GitHub e documentação: Remotion, HyperFrames, vídeos editados com Claude; examina o resultado e faz prova pequena quando dá |
| Descoberta | toda segunda e durante os estudos | players novos, players grandes e o que eles acabaram de postar |

**Janela de 6 meses:** a pesquisa inteira, inclusive a VTurb, só usa conteúdo publicado nos últimos 6 meses (`janela_meses` em `conhecimento/rotinas.json`). O mais antigo está desatualizado: não entra na fila nem no índice, e nota cuja fonte passou disso aparece marcada como desatualizada.

**Onde roda:** nas tarefas agendadas do Claude Desktop, no seu computador. Ele precisa estar ligado e com o app aberto; uma execução perdida roda quando o app abre de novo. Pra ligar, abra a pasta do repositório no Claude Desktop e peça `/pesquisa agendar`. Uma rotina só aparece como operacional no painel depois que uma execução disparada pelo próprio agendador termina.

**Dependem do navegador:** YouTube (legenda e transcrição da VTurb e dos canais) e X (Franklim Gui e as buscas de edição). Não dependem dele: GitHub, documentação aberta, arquivos do repositório e o que já foi baixado.

**Achar uma técnica pela tarefa:** `python ferramentas/pesquisa.py buscar "mostrar ficha no celular"`. Os criativos e as bases de edição fazem isso sozinhos antes de planejar as cenas.

**Resumo e escritório:** o resumo está em `conhecimento/PAINEL.md`. No escritório, o painel "Pesquisa de mercado" mostra o que ele está fazendo, a cobertura da VTurb, as fontes novas, as notas de edição, as pendências e a última e a próxima execução.

---

## 🧱 Regras da casa

| | Regra |
|:---:|---|
| ✍️ | Todo texto humanizado: zero travessão, nada de "não é só X, é Y" |
| ✋ | Entregável e campanha na Meta são seus: a agência especifica, prepara o pacote e analisa, mas não cria nada no Gerenciador |
| 🖼️ | Mockup, galeria e demonstração só com o material real que você mandou; nunca página interna inventada |
| 🧾 | Nada que gere cobrança real sem confirmação |
| 💰 | Estimativa de créditos **antes** de qualquer geração de IA · 720p · até 15 s por cena |
| 🎭 | Seedance e modelos potentes só pra UGC |
| 🚫 | Nunca inventar depoimento, número de vendas ou prova social |
| 🧬 | Modelar a lógica do concorrente, nunca copiar o material |
| 🤖 | Leona: integração OpenAI da conta + `gpt-6-luna` |
| 🌎 | Espanhol latino neutro (tú, ustedes), nunca da Espanha; só México: espanhol mexicano |
| 📦 | Amostra pronta ≠ produto final ≠ entrega verificada: só a verificada libera vender (ativar a campanha) |
| 🌐 | Navegador do Claude primeiro; o navegador logado do operador quando precisa de login; nunca o Chrome |
| 🧠 | Nada da memória pessoal da conta: as regras estão no repositório e os dados da conta em `privado/` |

---

## 🗂️ Estrutura

```
agencia-de-ofertas/
├── CLAUDE.md                 ← regras que todo agente segue
├── PROMPTS.md                ← prompts prontos, na ordem
├── .claude/
│   ├── agents/               ← os 17 agentes (CEO + 16 especialistas)
│   └── skills/               ← /nova-oferta, /minerador-de-oferta (/minerar), /pagina-low-ticket,
│                               /oferta, /gps-da-oferta, /trafego, /aprendizado, /pesquisa, /escritorio + skills de copy e criativos
├── ferramentas/              ← oferta.py (estado, versões, material, vínculo da campanha, exportar), montagem.py (pacote da Meta),
│                               config.py, gps_contagem.py (dores e objeções), trafego.py (leitura por unidade de entrada),
│                               aprendizado.py (histórico de mudanças, erros e decisões), pesquisa.py (base de conhecimento e rotinas),
│                               metricas.py (métricas diárias por anúncio e peça), dados.py (repositório privado dos dados reais)
├── exemplos/metricas/        ← exportações fictícias (Meta API e CSV, Leona, checkout, player) e montar_demo.py
├── config/                   ← privado.exemplo.json (modelo da configuração da conta)
├── privado/                  ← config.json, legado e exportações da sua conta (fora do git)
│   (../agencia-de-ofertas-dados ← repositório PRIVADO ao lado deste: métricas reais e cópia das ofertas reais)
├── conhecimento/             ← o que a pesquisa aprendeu: marketing/, edicao-de-video/, provas/, propostas/, fontes, VTurb, rotinas, PAINEL.md
├── referencias/              ← arquiteto de modelagem, método, modelos de página, Leona, economia de IA
├── escritorio/               ← escritório 3D, abrir.py, servidor e registro de eventos
├── biblioteca-cenas/         ← cenas coringa reaproveitáveis por nicho
├── testes/                   ← python -m unittest discover -s testes
└── ofertas/
    ├── _modelo/              ← modelos de ficha e do cartão da referência (público)
    ├── _mineracao/           ← resultados de mineração
    ├── _exemplo-*/           ← ofertas de exemplo, com dados fictícios, que mostram o aprendizado funcionando
    ├── _indice.json          ← todas as ofertas e a oferta atual (o escritório lê daqui)
    └── <id>/                 ← uma oferta real (fora do git público: zip ou repositório privado)
        ├── OFERTA.md         ← abra este: escolhas, versões, material que falta, pacote, campanha vinculada, de onde continuar
        ├── oferta.json       ← estado (só via ferramentas/oferta.py)
        ├── 01-referencia/ 02-raio-x/ 03-modelagens/ 04-gps/ 05-ficha/
        ├── 06-produto/       ← SEU material: capa/ amostras/ final/ bonus/ outros/ (+ mockups/ da agência)
        ├── 07-pagina/ 08-checkout/ 09-x1/ 10-anuncios/
        ├── 11-campanha/      ← plano-de-midia.md, anuncios.json e montagem-manual.md (o pacote pra você subir)
        ├── 12-revisao/ 13-resultados/
        ├── 14-aprendizado/   ← histórico de testes, mudanças, erros e decisões (APRENDIZADO.md)
        ├── _versoes/         ← versões anteriores de cada parte
        └── historico.md
```

---

<details>
<summary><b>🔌 Conectores e ferramentas</b></summary>

<br>

**Conectores da conta:** Meta Ads · Leona · Wiapy · Google Drive · ElevenLabs · Utmify · Higgsfield (opcional)

**Meta Ads:** só Biblioteca de Anúncios (mineração, GPS) e leitura de resultados; nada é criado na conta.

**Pelo navegador logado do operador:** ChatGPT (mockups a partir do seu material) · Google Flow · TikTok

**Downloads:** yt-dlp ou Rafa Downloader (sem marca d'água)

**Plugins recomendados:**

| Repositório | Pra quê | Instalar |
|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 2ª passada anti "cara de IA" | `/plugin marketplace add blader/humanizer` · `/plugin install humanizer@humanizer` |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Montar e legendar os vídeos | `claude plugin marketplace add heygen-com/hyperframes` · `claude plugin install hyperframes@hyperframes` |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | Navegar gastando menos tokens | `npm install -g @playwright/cli@latest` · `playwright-cli install --skills` |
| [googleworkspace/cli](https://github.com/googleworkspace/cli) | Opcional: Drive/Sheets por terminal | `npm install -g @googleworkspace/cli` |

</details>

<details>
<summary><b>📚 Referências</b></summary>

<br>

| Arquivo | Conteúdo |
|---|---|
| `arquiteto-de-modelagem.md` | Raio-X, 10 modelagens por distância e a escolha (método do Rafael) |
| `palavras-chave-mineracao.md` | Aponta pra lista única dentro da skill minerador-de-oferta |
| `metodo-6-pilares.md` | Aponta pro PDF do Gerador de Ideias PRO no Drive |
| `modelos-de-pagina.md` | 12 páginas de referência, estrutura, CTAs, mockups e preços |
| `escrita-humanizada.md` | Roteiro anti "cara de IA" em PT, ES e EN |
| `templates-leona.md` | Templates de flow com ids |
| `video-ia-economia.md` | Higgsfield e Flow gastando pouco + cenas coringa |
| `imagens-chatgpt.md` | Prompts de mockup (a partir da sua capa e das suas páginas) e imagem |
| `trafego.md` | Teste 1-1-1, pacote de montagem, UTMs, leitura e escala |

</details>

---

<div align="center">

**MIT** © 2026 Rafael Marutaka

<sub>three.js (MIT) incluído em <code>escritorio/vendor</code>. A lista de palavras-chave e o método dos 6 pilares são de Fernando Oliveira PRO (LowSpy / LowticketPRO) e não entram na licença.</sub>

</div>
