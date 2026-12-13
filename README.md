<div align="center">

# 🏭 Agência de Ofertas

### Uma equipe de 34 agentes de IA que monta ofertas de direct response pra você vender com anúncios na Meta

**Você dá a ideia. A agência pesquisa, planeja, escreve, cria a página e os anúncios.**
**Você aprova, produz o seu produto e sobe a campanha.**

<br>

![Claude Code](https://img.shields.io/badge/feito_para-Claude_Code-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
[![Codex](https://img.shields.io/badge/Codex-ChatGPT-13795b?style=for-the-badge)](docs/codex.md)
![Agentes](https://img.shields.io/badge/agentes-34-1f6feb?style=for-the-badge)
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

Imagine contratar uma agência de marketing inteira: alguém pra achar produtos que já vendem, um estrategista, um redator, um designer de página, um editor de vídeo e um gestor de tráfego. Este projeto é essa agência, feita de agentes de IA que rodam no **Claude Code** ou no **Codex com acesso à pasta**.

Ela trabalha com **ofertas de direct response**: o anúncio leva a pessoa pra uma página de vendas, e a página leva ao checkout. Serve pra qualquer faixa de preço, do produto de R$10 ao de R$2.000.

| | |
|---|---|
| 🔎 **Pesquisa referências** | Compara anúncios, páginas e conversas X1. Tempo em veiculação é um sinal, sem comprovar lucro. |
| 💡 **Cria a sua versão** | Mostra 10 produtos com o que a pessoa recebe, diferencial e preços dos dois planos. |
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

### 1. Instale a agência uma vez

**Codex ou ChatGPT com acesso à pasta** · Selecione uma pasta vazia no Codex e cole o pedido abaixo.

```text
Instale a Agência de Ofertas nesta pasta vazia usando a versão principal de
https://github.com/RafaelMarutaka/agencia-de-ofertas.git
Leia AGENTS.md e docs/codex.md, prepare as dependências e os dados privados,
preserve a configuração existente e verifique a instalação.
```

[Como instalar e conferir no Codex](docs/codex.md)

**Já instalou?** Peça “Atualize a agência” no chat da pasta. Em um clone oficial com a nova ferramenta, ela confere as mudanças, cria um backup local e atualiza o projeto. Depois abra uma conversa nova. [Veja como atualizar uma versão antiga](docs/atualizacao.md).

**Claude Code** · Abra o [Claude Code](https://claude.com/claude-code) em uma pasta vazia e cole esta mensagem no chat.

```text
Instale a Agência de Ofertas nesta pasta.
https://github.com/RafaelMarutaka/agencia-de-ofertas

Confira se tenho Git e Python 3.12 ou superior, instale as dependências
e prepare a pasta privada das ofertas. No final, me diga qual pasta abrir.
```

### 2. Faça seu primeiro pedido

Abra a pasta da agência na ferramenta escolhida e inicie uma nova conversa. O **CEO** já vem configurado para coordenar a equipe. Experimente este pedido.

> Quero vender moldes de roupas para pets na Argentina. Pesquise anúncios em espanhol e compare página de vendas com WhatsApp X1. Me mostre as melhores referências para eu escolher.

O CEO aproveita o que você já informou, pergunta o que falta e chama os agentes de cada etapa. Se você já tem um anúncio de referência, pode mandar o link direto.

### 3. Continue de onde parou

Na próxima vez, abra a mesma pasta e diga **“Continua a oferta de moldes da Argentina”**. No Claude, use `/nova-oferta` ou `/oferta`. No Codex, use `$nova-oferta` ou `$oferta`.

<details>
<summary><strong>Instalação manual no Claude Code e configuração da pasta de dados</strong></summary>

Com Git e Python 3.12 ou superior instalados, abra o terminal na pasta do projeto. Use um ambiente Python isolado e execute os comandos abaixo.

```sh
python -m pip install -r ferramentas/requirements.txt
python -m playwright install chromium
python ferramentas/dados.py pasta
python ferramentas/config.py iniciar
claude --agent ceo
```

O último comando abre o chat com o CEO. Os dados ficam em `Agencia de Ofertas - Dados`, na pasta do seu usuário. Para mudar o local, defina `AGENCIA_DADOS` antes da instalação com o caminho completo de uma pasta privada fora do Git.

Se já usava uma versão anterior, faça um backup antes de atualizar e consulte o [guia de migração das ofertas](docs/ofertas.md). Confira as cópias antes de mexer nos originais. Configurações e históricos privados precisam ser transferidos separadamente.

</details>

---

## 💬 Como pedir

Não tem comando pra decorar. Fale normal, como falaria com alguém da equipe, e a agência entende o que fazer:

| Você quer | Mande algo como |
|---|---|
| Começar uma oferta do zero | "Quero montar uma oferta de planner de casamento pro México" |
| Partir de um concorrente | "Monta uma oferta parecida com esta: <link>" |
| Só achar o que está vendendo | "Acha ofertas de receitas fit que estão vendendo no Brasil" |
| Retomar de onde parou | "Abre minha oferta do Planner, onde a gente parou?" |
| Revisar a conversão | "Chega muita gente ao checkout e pouca gente paga. Onde trava?" |
| Recuperar vendas | "Confira os pedidos pendentes e prepare respostas sem enviar." |
| Avaliar um upsell | "O que posso oferecer depois da compra sem tirar nada do Básico?" |
| Simular compradores | "Simule as objeções desta oferta e me mostre o que testar primeiro." |
| Mudar uma parte | "Refaz só a página do Planner" ou "troca o preço do Premium" |
| Subir a campanha | "Sobe a campanha do Planner pra mim" (fica em rascunho na Meta) |
| Ver os resultados | "Como tá a campanha do Planner nos últimos 3 dias?" |
| Pesquisar hooks | "Quais vídeos de costura pet mais chamaram atenção no TikTok argentino? Adapte as aberturas para minha oferta." |
| Encontrar B-rolls | "Busque cenas de costura no Pexels para cada fala do roteiro. Mostre os cortes e as fontes." |
| Contar uma mudança | "Troquei o gancho do anúncio 1 hoje" |
| Ensinar uma regra nova | "A partir de agora, toda oferta tem garantia de 30 dias" |
| Entender um público | "Pesquisa as dores de quem cuida de idoso em casa" |

---

## 👥 A equipe

Você fala com o **CEO** durante toda a operação. Ele chama os especialistas conforme o pedido. Depois que você aprova a ficha, a equipe pode trabalhar nos anúncios e no funil ao mesmo tempo.

| Etapa | Agente | O que faz |
|---|---|---|
| **Coordenação** | 👑 **CEO** | Conduz o chat, apresenta as escolhas e acompanha cada entrega até a próxima decisão. |
| **Mineração** | 🔎 **Minerador** | Encontra anúncios no mercado escolhido e separa os que levam para página ou WhatsApp. |
| | 🌎 **Caçador de oportunidades internacionais** | Compara a mesma tarefa em outros países e procura sinais de demanda local. |
| | 🔎 **Analista de saturação** | Mostra o que os concorrentes repetem no produto, na promessa, no mecanismo e no anúncio. |
| | 🔍 **Validador de oferta** | Confere os sinais de demanda e mostra o que ainda falta validar. |
| **Modelagem** | 🧬 **Analista de oferta** | Faz o raio-X da referência escolhida pelos seis pilares. |
| | 🔬 **Analista de copy vencedora** | Desmonta o argumento de um anúncio e aponta o que vale testar na sua oferta. |
| | 💡 **Gerador de ideias** | Propõe 10 modelagens e explica o que muda em cada uma. |
| **Público e mercado** | 🗂️ **Pesquisador de público** | Reúne dúvidas, objeções e relatos de quem pode comprar. |
| | 🧭 **GPS da oferta** | Identifica as dores, os desejos e as palavras que orientam a copy. |
| | 🌍 **Expansão internacional** | Adapta linguagem, moeda, preço e forma de pagamento ao país escolhido. |
| | 🧠 **Simulador de público** | Antecipa dúvidas de compra, revisa a jornada e confere as previsões com as vendas reais. |
| **Estratégia** | 🎯 **Diretor de copy** | Escolhe o argumento da oferta e mostra como demonstrar a promessa. |
| | 📋 **Estrategista** | Monta a ficha com a promessa, o produto, os planos, os preços e os bônus. |
| | 📱 **Especialista em experiência de produto** | Compara apps do nicho e testa a primeira tarefa na prévia. |
| | 💎 **Estrategista de monetização** | Compara manter os planos com oferecer complementos ou upgrades opcionais. |
| | 🧮 **Financeiro** | Calcula a margem e o CPA máximo para a oferta se pagar. |
| **Anúncios** | 📱 **Pesquisador orgânico** | Compara views, curtidas e os primeiros três segundos no TikTok, Reels e Shorts. |
| | ✍️ **Copywriter de anúncio** | Escreve hooks, roteiros, títulos e chamadas para ação no tom White ou Black. |
| | 🎞️ **Diretor de B-rolls** | Confere os vídeos disponíveis. Quando falta cena, pesquisa primeiro no TikTok e depois em outras redes e bancos como o Pexels. Verifica a autorização de uso. |
| | 🎬 **Criativos** | Abre cada anúncio com vídeo em movimento, mantém vídeo no corpo e usa imagens só como apoio depois do gancho. |
| | 🎧 **Diretor de qualidade audiovisual** | Confere imagem, voz e vídeo completo e aponta em qual segundo corrigir. |
| **Funil de vendas** | 📝 **Copywriter de página** | Escreve a página de vendas (TSL) ou o roteiro do vídeo (VSL). |
| | 🖥️ **Construtor de página** | Monta a página e confere como ela aparece no celular e no computador. |
| | 📲 **Especialista X1** | No WhatsApp, organiza a conversa desde a primeira mensagem até o pagamento e a entrega. |
| | 💬 **Analista de comportamento X1** | Compara dúvidas de quem comprou e de quem saiu da conversa. |
| | 🛒 **Cadastro de produto** | Prepara os planos e os links de checkout e pede autorização antes do cadastro. |
| | 📊 **Especialista em CRO** | Descobre onde a venda trava e qual mudança testar primeiro. |
| | 🔄 **Especialista em recuperação** | Separa pendências, desistências e problemas de acesso. Prepara respostas sem enviar. |
| **Revisão** | 🧐 **Revisor de persuasão** | Confere se o anúncio, a página ou o WhatsApp entregam o que foi prometido antes de gastar com produção. |
| **Campanha** | ✅ **Revisor** | Confere a oferta, os criativos, os preços e os links antes da publicação. |
| | 📈 **Gestor de tráfego** | Planeja a mídia, prepara a campanha em rascunho quando você pede e analisa os resultados. |
| **Próximo teste** | 🧪 **Experimentos** | Escolhe o que variar e qual métrica usar para comparar as versões. |
| | 📚 **Curador de aprendizados** | Registra o que funcionou, em quais condições e o que vale repetir. |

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
Não. Você conversa com o CEO em português, do jeito que falaria com uma pessoa.

**Funciona pra produto caro?**
Sim. A agência serve pra qualquer ticket. Em produto mais caro, ela costuma sugerir página com vídeo (VSL) e ajusta os números de tráfego pela margem da sua oferta.

**Ela vai gastar meu dinheiro sozinha?**
Não. Créditos de IA, cadastro de produto e campanha só acontecem com o seu "pode". E na sua conta de anúncios ela deixa rascunho e só ativa se você pedir.

**E se eu fechar o chat no meio?**
A agência guarda onde cada oferta parou. É só pedir "continua a oferta do Planner".

**Funciona em outros idiomas?**
Sim, em qualquer um. Você diz o país e o idioma do mercado e a agência pesquisa, escreve e produz nele, do jeito que o público de lá fala.

</details>

---

<div align="center">

Licença **MIT** (veja [LICENSE](LICENSE))

</div>
