<div align="center">

# 🏭 Agência de Ofertas

### Uma equipe de 14 agentes de IA que monta ofertas de direct response pra você vender com anúncios na Meta

**Você dá a ideia. A agência pesquisa, planeja, escreve, cria a página e os anúncios.**
**Você aprova, produz o seu produto e sobe a campanha.**

<br>

![Claude Code](https://img.shields.io/badge/feito_para-Claude_Code-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
![Agentes](https://img.shields.io/badge/agentes-14-1f6feb?style=for-the-badge)
![Direct response](https://img.shields.io/badge/direct_response-TSL_·_VSL-2ea043?style=for-the-badge)
![Qualquer ticket](https://img.shields.io/badge/ticket-low_·_mid_·_high-f0b72f?style=for-the-badge)
![Licença](https://img.shields.io/badge/licença-MIT-8b949e?style=for-the-badge)

<br>

```
/nova-oferta curso de confeitaria para iniciantes, Brasil
```

*Uma linha. O resto é com a agência.*

</div>

---

## 🤔 O que é isso, em português claro

Imagine contratar uma agência de marketing inteira: alguém pra achar produtos que já vendem, um estrategista, um redator, um designer de página, um editor de vídeo e um gestor de tráfego. Este projeto é essa agência, feita de agentes de IA que rodam dentro do **Claude Code**.

Ela trabalha com **ofertas de direct response**: o anúncio leva a pessoa pra uma página de vendas, e a página leva ao checkout. Serve pra qualquer faixa de preço, do produto de R$10 ao de R$2.000.

| | |
|---|---|
| 🔎 **Acha o que já vende** | Procura na Biblioteca de Anúncios da Meta e nas redes as ofertas que estão rodando há tempo (sinal de que dão lucro). |
| 💡 **Cria a sua versão** | Mostra 10 jeitos de fazer um produto parecido, mas seu. Você escolhe um. |
| 🧭 **Entende o público** | Pesquisa as dores, os desejos e o jeito de falar de quem compra. |
| ✍️ **Escreve tudo** | Página de vendas em texto (TSL) ou roteiro de vídeo (VSL), e os textos dos anúncios. |
| 🎬 **Faz os anúncios** | Vídeos e imagens prontos pra Meta, no idioma do seu mercado. |
| 📦 **Entrega o pacote** | Uma lista anúncio por anúncio: qual vídeo, qual texto, qual botão, qual link. Você só copia e cola no Gerenciador. |
| 🚀 **Monta a campanha pra você** | Se você quiser, sobe tudo na Meta em **rascunho**: você escolhe conta, página, pixel e estrutura num formulário e só revisa e publica. |
| 📈 **Analisa os resultados** | Depois que a campanha roda, diz o que manter, pausar ou escalar, e guarda o que aprendeu. |

---

## ✋ O que fica com você

A agência faz quase tudo, mas três coisas são suas, de propósito:

1. **Escolher.** Ela para e pergunta nos momentos certos: em qual oferta se inspirar, qual das 10 versões seguir, se a ficha do produto está boa.
2. **Produzir o produto.** A agência diz exatamente o que fazer (formato, quantidade, bônus). Você cria e coloca os arquivos numa pasta.
3. **Publicar a campanha.** A agência te entrega o pacote e, se você quiser, já deixa a campanha montada **em rascunho** na Meta (`/subir-campanha`). Ela só ativa se você pedir com todas as letras.

> 🛡️ Nada que custa dinheiro (créditos de IA, cadastro de produto, campanha) acontece sem o seu "pode".

---

## 🗺️ O caminho de uma oferta

```mermaid
flowchart LR
    A([🔎 Achar ofertas]) --> P1{{"🙋 você escolhe"}}
    P1 --> B([🧬 Raio-X]) --> C([💡 10 versões])
    C --> P2{{"🙋 você escolhe"}}
    P2 --> D([🧭 Pesquisa de público]) --> E([📋 Ficha do produto])
    E --> P3{{"🙋 você aprova"}}
    P3 --> F([✍️ Página + anúncios]) --> G([✅ Revisão]) --> H([📦 Pacote pronto])
    H --> R([🚀 Rascunho na Meta]) --> P4{{"🙋 você publica"}}
    P4 --> I([📈 Análise])
```

---

## 🚀 Como começar

**Você vai precisar de:** [Claude Code](https://claude.com/claude-code), [Python 3.10+](https://www.python.org/downloads/) e [Git](https://git-scm.com/).

**1. Baixe a agência**
```bash
git clone <url-deste-repositório> agencia-de-ofertas
cd agencia-de-ofertas
```

**2. Instale o que ela usa**
```bash
pip install -r requirements.txt
python -m playwright install chromium
```

**3. Crie a sua configuração** (fica só no seu computador, nunca vai pro GitHub)
```bash
python ferramentas/config.py iniciar
```
Abra `privado/config.json` e preencha o que você já tiver (conta de anúncio, plataforma de checkout, vozes). Pode deixar em branco e preencher depois. Pra ver o que falta: `python ferramentas/config.py verificar`.

**4. Abra o Claude Code na pasta e comece**
```
/nova-oferta <seu nicho ou o link de um concorrente>
```

> 💡 Não sabe o que pedir? O arquivo [PROMPTS.md](PROMPTS.md) tem frases prontas pra copiar e colar, na ordem.

---

## 💬 Os comandos

| Comando | O que faz | Exemplo |
|---|---|---|
| `/nova-oferta` | Começa uma oferta do zero (ou continua uma) | `/nova-oferta planner de casamento, México` |
| `/minerar` | Só procura ofertas que estão vendendo | `/minerar receitas fit, Brasil, qualquer ticket` |
| `/oferta` | Abre, muda ou refaz uma parte de uma oferta | `/oferta refaz só a página do Planner` |
| `/subir-campanha` | Deixa a campanha montada em rascunho na Meta (só ativa se você pedir) | `/subir-campanha Planner` |
| `/trafego` | Analisa a campanha depois que você subiu | `/trafego Planner, últimos 3 dias` |
| `/aprendizado` | Conta uma mudança ou pergunta ao histórico | `/aprendizado troquei o gancho do A1 hoje` |
| `/aprender` | Ensina uma regra nova pra todas as ofertas | `/aprender a partir de agora, garantia de 30 dias` |
| `/gps-da-oferta` | Pesquisa o público de um nicho | `/gps-da-oferta quem cuida de idoso em casa` |

E pra saber como anda uma oferta, é só perguntar no chat: **"Como tá a oferta do Atlas? O que falta?"**

---

## 🚀 Subir a campanha na Meta (`/subir-campanha`)

Quem faz é o **Gestor de tráfego**, pelo conector da Meta. Você fala "sobe a campanha do Planner pra mim" e recebe um formulário com botões:

1. **Reaproveitar?** Só aparece se você já criou uma campanha neste chat ou nesta oferta: criar do zero ou copiar a configuração. A cópia se ajusta: era `CBO 1-1-5` e agora são 2 anúncios, vira `CBO 1-1-2`.
2. **Conta(s) de anúncio.** A lista vem da Meta na hora. Marque mais de uma pra fazer um **teste de conta** (a mesma campanha na CA1 e na CA2 pra ver onde a oferta vai melhor).
3. **Página e pixel de cada conta.** Só aparecem os daquela conta. Dá pra pedir um pixel novo pra oferta (ela cria) ou uma página nova (ela abre no seu navegador e você conclui).
4. **Estrutura:** CBO ou ABO, quantas cópias da campanha, conjuntos por campanha e anúncios por conjunto (ex.: CBO 1-1-10).
5. **Orçamento e lance:** orçamento diário e a estratégia de lance. Cada estratégia pede o valor dela: Meta de custo pede o custo por compra, Meta de ROAS pede o ROAS mínimo e Limite de lance pede o lance máximo. Volume mais alto não pede nada.
6. **Localização:** país, estados ou cidades com raio pra incluir, e o que excluir.
7. **Anúncio:** criar com a mídia do pacote ou usar um post que já existe, URL de destino, link de exibição, textos, botão e UTMs.

Sempre fixo: objetivo Vendas, evento Compra, público aberto Advantage+ (sem idade, gênero ou exclusões), posicionamentos automáticos, mídia sem IA e sem data de término.

Antes de criar, ela mostra os nomes e o custo do teste e espera o seu "pode". Tudo fica em **rascunho** no Gerenciador. Ela só ativa se você pedir com todas as letras ("pode ativar").

Nome padrão, quando você não der um: `[CA1] - [AD TESTE] - [ad01] - [CBO 1-1-1] - [06/12]` (conta, nome da campanha, anúncio, estrutura, data).

---

## 👥 A equipe

| | Agente | O que faz |
|---|---|---|
| 🔎 | **Minerador** | Acha ofertas que já vendem na Biblioteca de Anúncios e nas redes |
| 🧬 | **Analista de oferta** | Faz o raio-X da oferta escolhida: por que ela vende |
| 💡 | **Gerador de ideias** | Cria as 10 versões do seu produto |
| 🧭 | **GPS da oferta** | Descobre as dores, os desejos e as palavras do público |
| 🗂️ | **Pesquisador de público** | Junta toda a pesquisa num lugar só |
| 📱 | **Pesquisador orgânico** | Acha os vídeos que estão bombando no TikTok e no Reels |
| 📋 | **Estrategista** | Fecha a ficha: o produto, os planos, os preços e os bônus |
| ✍️ | **Copywriter de anúncio** | Escreve os ganchos e os textos dos anúncios |
| 📝 | **Copywriter de página** | Escreve a página de vendas (TSL) ou o roteiro do vídeo (VSL) |
| 🖥️ | **Construtor de página** | Monta a página e confere no celular e no computador |
| 🛒 | **Cadastro de produto** | Prepara o produto no checkout (Hotmart, Kiwify, Wiapy...) |
| 🎬 | **Criativos** | Produz os vídeos e as imagens dos anúncios, no tom que você escolher: white (acolhe) ou black (confronta) |
| ✅ | **Revisor** | Confere tudo antes de ir pro ar: links, preços, regras da Meta |
| 📈 | **Gestor de tráfego** | Monta o pacote, deixa a campanha em rascunho na Meta (`/subir-campanha`) e analisa os resultados |

---

## 🗂️ Onde fica cada coisa

```
agencia-de-ofertas/
├── CLAUDE.md          → as regras da agência (o Claude lê sozinho)
├── PROMPTS.md         → frases prontas pra usar
├── .claude/agents/    → os 14 agentes
├── .claude/skills/    → as habilidades (copy, página, criativos, mineração...)
├── referencias/       → métodos e critérios (tráfego, escrita, páginas...)
├── ferramentas/       → scripts em Python que os agentes usam
├── ofertas/           → suas ofertas, uma pasta por oferta (só no seu computador)
└── privado/           → sua configuração e chaves (só no seu computador)
```

> 🔒 **Suas ofertas e suas chaves nunca vão pro GitHub.** As pastas `ofertas/` e `privado/` ficam fora do repositório. Pra guardar uma cópia, use um repositório **privado** seu (veja `referencias/portabilidade.md`).

---

<details>
<summary><b>🔌 Conectores e ferramentas extras (opcional)</b></summary>

<br>

Quanto mais coisa conectada, mais a agência faz sozinha. Sem elas, ela entrega o material pronto e avisa o que faltou.

| Conector | Pra quê |
|---|---|
| **Meta Ads** | Procurar na Biblioteca de Anúncios e ler os resultados (nunca cria nada na sua conta) |
| **Checkout** (Hotmart, Wiapy...) | Cadastrar o produto |
| **ElevenLabs** | Voz dos vídeos |
| **Utmify** | Saber qual anúncio gerou cada venda |
| **Google Drive** | Ler materiais de apoio |
| **Higgsfield / Google Flow** | Vídeos com IA (pago, sempre com o seu ok) |

**Plugins recomendados do Claude Code:**

| Plugin | Pra quê | Instalar |
|---|---|---|
| [humanizer](https://github.com/blader/humanizer) | Tira a "cara de IA" dos textos | `/plugin marketplace add blader/humanizer` · `/plugin install humanizer@humanizer` |
| [hyperframes](https://github.com/heygen-com/hyperframes) | Monta e legenda os vídeos | `claude plugin marketplace add heygen-com/hyperframes` · `claude plugin install hyperframes@hyperframes` |
| [playwright-cli](https://github.com/microsoft/playwright-cli) | Navega na internet gastando menos | `npm install -g @playwright/cli@latest` · `playwright-cli install --skills` |

</details>

<details>
<summary><b>❓ Perguntas comuns</b></summary>

<br>

**Preciso saber programar?**
Não. Você conversa com o Claude em português. Os comandos acima são tudo que precisa.

**Funciona pra produto caro?**
Sim. A agência serve pra qualquer ticket. Em produto mais caro, ela costuma sugerir página com vídeo (VSL) e ajusta os números de tráfego pela margem da sua oferta.

**Ela vai gastar meu dinheiro sozinha?**
Não. Créditos de IA, cadastro de produto e campanha só acontecem com o seu "pode". E na sua conta de anúncios ela deixa rascunho e só ativa se você pedir.

**E se eu fechar o Claude no meio?**
Cada oferta tem um arquivo `OFERTA.md` que diz onde parou. É só pedir `/nova-oferta continua a oferta X`.

**Funciona em outros idiomas?**
Sim, em qualquer um. Você diz o país e o idioma do mercado e a agência pesquisa, escreve e produz nele, do jeito que o público de lá fala.

</details>

---

<div align="center">

Licença **MIT** (veja [LICENSE](LICENSE))

</div>
