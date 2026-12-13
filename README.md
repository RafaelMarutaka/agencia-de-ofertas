<div align="center">

# 🏭 Agência de Ofertas

### Uma equipe de 21 agentes de IA que monta ofertas de direct response pra você vender com anúncios na Meta

**Você dá a ideia. A agência pesquisa, planeja, escreve, cria a página e os anúncios.**
**Você aprova, produz o seu produto e sobe a campanha.**

<br>

![Claude Code](https://img.shields.io/badge/feito_para-Claude_Code-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
![Agentes](https://img.shields.io/badge/agentes-21-1f6feb?style=for-the-badge)
![Direct response](https://img.shields.io/badge/direct_response-TSL_·_VSL-2ea043?style=for-the-badge)
![Qualquer ticket](https://img.shields.io/badge/ticket-low_·_mid_·_high-f0b72f?style=for-the-badge)
![Licença](https://img.shields.io/badge/licença-MIT-8b949e?style=for-the-badge)

<br>

```
Quero montar uma oferta de curso de confeitaria pra iniciantes, no Brasil
```

*Uma frase. O resto é com a agência.*

</div>

---

## 🤔 O que é isso, em português claro

Imagine contratar uma agência de marketing inteira: alguém pra achar produtos que já vendem, um estrategista, um redator, um designer de página, um editor de vídeo e um gestor de tráfego. Este projeto é essa agência, feita de agentes de IA que rodam dentro do **Claude Code**.

Ela trabalha com **ofertas de direct response**: o anúncio leva a pessoa pra uma página de vendas, e a página leva ao checkout. Serve pra qualquer faixa de preço, do produto de R$10 ao de R$2.000.

| | |
|---|---|
| 🔎 **Pesquisa referências** | Compara anúncios, páginas e conversas X1. Tempo em veiculação é um sinal, sem comprovar lucro. |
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
3. **Publicar a campanha.** A agência te entrega o pacote e, se você quiser, já deixa a campanha montada **em rascunho** na Meta. Ela só ativa se você pedir com todas as letras.

> 🛡️ Nada que custa dinheiro (créditos de IA, cadastro de produto, campanha) acontece sem o seu "pode".

---

## 🚀 Como começar

### Início com o CEO

Use Python 3.12 ou superior e Git. Na raiz do clone, execute os comandos abaixo em um ambiente Python isolado.

```sh
python -m pip install -r ferramentas/requirements.txt
python -m playwright install chromium
python ferramentas/dados.py pasta
python ferramentas/config.py iniciar
claude --agent ceo
```

Digite `/nova-oferta` ou escreva “Quero pesquisar moldes na Argentina, WhatsApp X1, em espanhol”. Confira o agente ativo em `/agents`. Para retomar use `/oferta`. Para variar, envie os criativos validados. Veja [como o CEO coordena a equipe](referencias/coordenacao.md).

A área padrão é `Agencia de Ofertas - Dados` na pasta do usuário. Para mudar, configure `AGENCIA_DADOS` com o caminho absoluto de uma pasta privada fora de qualquer clone antes da inicialização. Autorize essa pasta no Claude Code quando necessário. Em uma instalação anterior, revise `python ferramentas/dados.py migrar` e copie com `python ferramentas/dados.py migrar --confirmar` na cópia que tem as ofertas. Migre separadamente configurações e históricos privados, com autorização. Preserve a origem até conferir tudo. Não use pull sobre alterações locais sem revisá-las.

### Instalação assistida

Abra o [Claude Code](https://claude.com/claude-code) na pasta onde você quer a agência e mande esta mensagem:

```
Instala este repositório do GitHub nesta pasta: https://github.com/RafaelMarutaka/agencia-de-ofertas
```

O Claude baixa a agência, instala tudo que ela precisa e te pergunta o que faltar (conta de anúncio, plataforma de checkout, vozes). Essas informações ficam só no seu computador e nunca vão pro GitHub.

---

## 💬 Como pedir

Não tem comando pra decorar. Fale normal, como falaria com alguém da equipe, e a agência entende o que fazer:

| Você quer | Mande algo como |
|---|---|
| Começar uma oferta do zero | "Quero montar uma oferta de planner de casamento pro México" |
| Partir de um concorrente | "Monta uma oferta parecida com esta: <link>" |
| Só achar o que está vendendo | "Acha ofertas de receitas fit que estão vendendo no Brasil" |
| Retomar de onde parou | "Abre minha oferta do Planner, onde a gente parou?" |
| Mudar uma parte | "Refaz só a página do Planner" ou "troca o preço do Premium" |
| Subir a campanha | "Sobe a campanha do Planner pra mim" (fica em rascunho na Meta) |
| Ver os resultados | "Como tá a campanha do Planner nos últimos 3 dias?" |
| Contar uma mudança | "Troquei o gancho do anúncio 1 hoje" |
| Ensinar uma regra nova | "A partir de agora, toda oferta tem garantia de 30 dias" |
| Entender um público | "Pesquisa as dores de quem cuida de idoso em casa" |

> 💡 Quer mais exemplos? O arquivo [PROMPTS.md](docs/PROMPTS.md) tem frases prontas pra copiar e colar, na ordem.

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
| 📈 | **Gestor de tráfego** | Monta o pacote, deixa a campanha em rascunho na Meta e analisa os resultados |
| 💬 | **CEO** | Coordena o chat, os formulários e a retomada |
| 🔍 | **Validador de oferta** | Distingue evidência de suposição |
| 🌍 | **Expansão internacional** | Adapta idioma, preço, moeda e canal |
| 🧮 | **Financeiro** | Verifica margem, CPA limite e risco |
| 🧪 | **Experimentos** | Isola a variável e escolhe o próximo teste |
| 📲 | **Especialista X1** | Revisa a conversa e a passagem ao pagamento |
| 📚 | **Curador de aprendizados** | Separa conclusões locais de padrões replicáveis |

---

## 🔒 Seus dados

O código fica no GitHub. Ofertas, configurações privadas e exportações ficam em uma pasta local separada. Mantenha um backup privado dessa pasta. Veja os guias de [ofertas](docs/ofertas.md) e [biblioteca de cenas](docs/cenas.md).

---

<details>
<summary><b>🔌 Conectores e ferramentas extras (opcional)</b></summary>

<br>

Quanto mais coisa conectada, mais a agência faz sozinha. Sem elas, ela entrega o material pronto e avisa o que faltou.

| Conector | Pra quê |
|---|---|
| **Meta Ads** | Dados e relatórios pelo MCP da Meta primeiro. Só preparar rascunho mediante pedido, sem ativar. |
| **Checkout** (Hotmart, Wiapy...) | Cadastrar o produto |
| **ElevenLabs** | Voz dos vídeos |
| **Utmify** | Saber qual anúncio gerou cada venda |
| **Google Drive** | Ler materiais de apoio |
| **Higgsfield / Google Flow** | Vídeos com IA (pago, sempre com o seu ok) |

**Extras recomendados:** peça pro Claude instalar o **humanizer** (tira a "cara de IA" dos textos), o **hyperframes** (monta e legenda os vídeos) e o **playwright-cli** (navega na internet gastando menos).

</details>

<details>
<summary><b>❓ Perguntas comuns</b></summary>

<br>

**Preciso saber programar?**
Não. Você conversa com o Claude em português, do jeito que falaria com uma pessoa.

**Funciona pra produto caro?**
Sim. A agência serve pra qualquer ticket. Em produto mais caro, ela costuma sugerir página com vídeo (VSL) e ajusta os números de tráfego pela margem da sua oferta.

**Ela vai gastar meu dinheiro sozinha?**
Não. Créditos de IA, cadastro de produto e campanha só acontecem com o seu "pode". E na sua conta de anúncios ela deixa rascunho e só ativa se você pedir.

**E se eu fechar o Claude no meio?**
A agência guarda onde cada oferta parou. É só pedir "continua a oferta do Planner".

**Funciona em outros idiomas?**
Sim, em qualquer um. Você diz o país e o idioma do mercado e a agência pesquisa, escreve e produz nele, do jeito que o público de lá fala.

</details>

---

<div align="center">

Licença **MIT** (veja [LICENSE](LICENSE))

</div>
