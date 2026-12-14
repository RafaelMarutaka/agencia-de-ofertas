<div align="center">

<img src="docs/icones/guia/capa.svg" width="100%" alt="Agência de Ofertas — 34 agentes de IA para vender com Meta Ads">

<p>
  <a href="CLAUDE.md"><img src="docs/icones/claudecode.svg" height="28" width="28" align="middle" alt=""> <strong>Claude Code</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="docs/codex.md"><img src="docs/icones/codex.svg" height="28" width="28" align="middle" alt=""> <strong>Codex</strong></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <a href="GEMINI.md"><img src="docs/icones/antigravity.svg" height="28" width="28" align="middle" alt=""> <strong>Antigravity</strong></a>
</p>

**[Como começar](#inicio)** &nbsp; · &nbsp; [Etapas](#etapas) &nbsp; · &nbsp; [Exemplos](#exemplos) &nbsp; · &nbsp; [Equipe](#equipe) &nbsp; · &nbsp; [Guias](#guias)

</div>

Você escolhe o produto e o mercado. A agência pesquisa referências, escreve os anúncios e prepara a venda por **página, vídeo ou WhatsApp**. Depois, acompanha os resultados até o pagamento e sugere o próximo teste.

<a name="inicio"></a>

## <img src="docs/icones/guia/inicio.svg" width="32" height="32" align="middle" alt=""> Como começar

### 1. Escolha onde instalar

Abra uma **pasta vazia**. Escolha uma das opções abaixo e cole a mensagem no chat.

<details>
<summary><img src="docs/icones/claudecode.svg" width="24" height="24" align="middle" alt=""> &nbsp;<strong>Claude Code</strong></summary>

```text
Instale a Agência de Ofertas nesta pasta vazia.
Clone a main de https://github.com/RafaelMarutaka/agencia-de-ofertas.git
Confira Git e Python 3.12+, leia CLAUDE.md e instale as dependências.
Prepare a pasta privada, preserve os dados existentes e verifique a instalação.
```

[Abrir o site do Claude Code](https://claude.com/claude-code) · [Guia da agência](CLAUDE.md)

</details>

<details>
<summary><img src="docs/icones/codex.svg" width="24" height="24" align="middle" alt=""> &nbsp;<strong>Codex</strong> ou ChatGPT</summary>

No ChatGPT, use o Codex com acesso à pasta e ao terminal.

```text
Instale a Agência de Ofertas nesta pasta vazia.
Clone a main de https://github.com/RafaelMarutaka/agencia-de-ofertas.git
Confira Git e Python 3.12+. Siga AGENTS.md e a instalação de docs/codex.md.
Prepare as dependências e a pasta privada, preserve meus dados e rode a verificação.
```

[Guia de instalação do Codex](docs/codex.md)

</details>

<details>
<summary><img src="docs/icones/antigravity.svg" width="24" height="24" align="middle" alt=""> &nbsp;<strong>Antigravity</strong> com Gemini</summary>

Selecione o **Gemini** no Antigravity.

```text
Instale a Agência de Ofertas nesta pasta vazia.
Clone a main de https://github.com/RafaelMarutaka/agencia-de-ofertas.git
Leia GEMINI.md e confira Git e Python 3.12+.
Instale as dependências de ferramentas/requirements.txt.
Preserve meus dados e confira a pasta privada com python ferramentas/dados.py pasta.
Mostre quais integrações estão disponíveis.
```

[Guia do Gemini](GEMINI.md)

</details>

**Já instalou?** Na pasta da agência, peça [“Atualize a agência”](docs/atualizacao.md).

### 2. Faça o primeiro pedido

Abra uma nova conversa na pasta da agência e diga o que quer vender e onde.

```text
Quero vender moldes de roupas para pets na Argentina.
Pesquise anúncios em espanhol e compare página de vendas com WhatsApp.
Mostre as melhores referências para eu escolher.
```

Se já tiver um anúncio de referência, envie o link junto.

### 3. Continue de onde parou

Na próxima conversa, abra a mesma pasta e diga **“Continue a oferta de moldes para pets na Argentina”**.

<details>
<summary><img src="docs/icones/guia/atalhos.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Atalhos e troca de ferramenta</strong></summary>

| Ferramenta | Nova oferta | Retomar oferta |
|---|---|---|
| Claude Code | `/nova-oferta` | `/oferta` |
| Codex | `$nova-oferta` | `$oferta` |
| Antigravity com Gemini | “Crie uma oferta” | “Continue a oferta de…” |

Ao trocar de ferramenta, mantenha `AGENCIA_DADOS` apontando para a mesma pasta privada. Edite a oferta em um ambiente por vez. Navegador, conectores e delegação dependem dos recursos disponíveis.

</details>

<details>
<summary><img src="docs/icones/guia/terminal.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Instalação manual no Claude Code e dados privados</strong></summary>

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

<a name="etapas"></a>

## <img src="docs/icones/guia/fluxo.svg" width="32" height="32" align="middle" alt=""> Da pesquisa à primeira venda

Você fala com o **CEO**, que coordena os especialistas. Se já tiver uma referência, mande o link para ir direto à análise. Os três ambientes usam a mesma equipe e as mesmas regras.

| Etapa | O que você recebe |
| --- | --- |
| <img src="docs/icones/guia/pesquisa.svg" width="24" height="24" align="middle" alt="">&nbsp;**Pesquisa** | Anúncios, páginas e conversas X1 do mercado escolhido. Tempo em veiculação é um sinal de interesse, sem comprovar lucro. |
| <img src="docs/icones/guia/ideias.svg" width="24" height="24" align="middle" alt="">&nbsp;**Modelagem** | Dez versões da oferta com entregáveis, diferenciais e preços dos planos Básico e Premium. |
| <img src="docs/icones/guia/publico.svg" width="24" height="24" align="middle" alt="">&nbsp;**Público** | Dores, desejos, objeções e frases de quem compra, organizados no GPS da oferta. |
| <img src="docs/icones/guia/estrategia.svg" width="24" height="24" align="middle" alt="">&nbsp;**Estratégia** | Ficha do produto com promessa, provas, bônus, margem e custo máximo por venda. |
| <img src="docs/icones/guia/criativos.svg" width="24" height="24" align="middle" alt="">&nbsp;**Anúncios** | Roteiros por subpúblico e ângulo, vídeos e imagens no idioma do mercado. Você escolhe duração, estrutura e estilo White ou Black. |
| <img src="docs/icones/guia/funil.svg" width="24" height="24" align="middle" alt="">&nbsp;**Funil** | Página de vendas em texto (TSL), roteiro de vídeo (VSL) ou conversa de venda pelo WhatsApp (X1). |
| <img src="docs/icones/guia/campanha.svg" width="24" height="24" align="middle" alt="">&nbsp;**Campanha** | Vídeo, texto, botão e link de cada anúncio. Se você pedir, a agência prepara o rascunho na Meta com a conta, página, pixel e estrutura escolhidos. |
| <img src="docs/icones/guia/resultados.svg" width="24" height="24" align="middle" alt="">&nbsp;**Resultados** | Análise de vendas e margem, recomendações sobre o que manter, pausar ou escalar e registro do próximo teste. |

> [!IMPORTANT]
> **O que fica com você**
>
> Você escolhe a referência e a versão da oferta, aprova a ficha e produz os arquivos do produto. A agência pede autorização para usar créditos, cadastrar produtos ou preparar campanhas. A ativação de anúncios exige um pedido explícito.

<a name="exemplos"></a>

## <img src="docs/icones/guia/pedidos.svg" width="32" height="32" align="middle" alt=""> Como pedir

Fale em português e indique o país e o idioma da oferta. Abra um grupo para ver exemplos de pedidos.

<details>
<summary><img src="docs/icones/guia/pesquisa.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Pesquisar e criar uma oferta</strong></summary>

| Objetivo | Mensagem para o chat |
| --- | --- |
| **Começar do zero** | Quero montar uma oferta de planner de casamento para o México. |
| **Analisar uma referência** | Analise este anúncio e proponha versões para o meu mercado. Vou mandar o link. |
| **Minerar ofertas** | Procure anúncios de receitas fit no Brasil e explique quais sinais de demanda encontrou. |
| **Conhecer o público** | Pesquise as principais dificuldades de quem cuida de idosos em casa. |
| **Retomar** | Abra minha oferta do planner. Onde paramos? |
| **Revisar uma parte** | Refaça só a página do planner e mantenha os preços dos dois planos. |

</details>

<details>
<summary><img src="docs/icones/guia/criativos.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Criar anúncios e montar a campanha</strong></summary>

| Objetivo | Mensagem para o chat |
| --- | --- |
| **Pesquisar ganchos** | Quais vídeos de costura pet mais chamaram atenção no TikTok argentino? Adapte as aberturas para minha oferta. |
| **Encontrar fundos** | Busque no TikTok 50 fundos orgânicos de costura autorizados em 1080p ou mais. Mostre quais cenas combinam com cada fala. |
| **Testar uma variação** | Use o anúncio A1 como controle e mude só a ponte entre o gancho e a demonstração. |
| **Simular compradores** | Simule as objeções desta oferta e me mostre o que testar primeiro. |
| **Preparar a campanha** | Monte a campanha do planner em rascunho na Meta para eu revisar. |
| **Registrar uma mudança** | Troquei o gancho do anúncio 1 hoje. Registre a mudança. |

</details>

<details>
<summary><img src="docs/icones/guia/resultados.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Analisar vendas e melhorar o funil</strong></summary>

| Objetivo | Mensagem para o chat |
| --- | --- |
| **Ver resultados** | Como foi a campanha do planner nos últimos três dias? |
| **Revisar a conversão** | Muita gente chega ao checkout e pouca gente paga. Onde trava? |
| **Comparar versões** | Compare a chegada à oferta, a aprovação no checkout e a margem por visitante das duas versões. |
| **Recuperar vendas** | Confira os pedidos pendentes e prepare respostas sem enviar. |
| **Avaliar um upsell** | O que posso oferecer depois da compra sem tirar nada do Básico? |
| **Definir uma regra** | A partir de agora, use garantia de 30 dias nas minhas ofertas. |

</details>

<a name="equipe"></a>

## <img src="docs/icones/guia/equipe.svg" width="32" height="32" align="middle" alt=""> Conheça os 34 agentes

O CEO chama os especialistas conforme o pedido. Depois que você aprova a ficha, anúncios e funil podem avançar em paralelo. Veja [quando cada agente entra em ação](referencias/rotas.md) ou clique em um nome para ler suas instruções.

<details>
<summary><img src="docs/icones/guia/pesquisa.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Coordenação e pesquisa · 5</strong></summary>

| Agente | Responsabilidade |
| --- | --- |
| [CEO](.claude/agents/00-ceo.md) | Conduz o chat, apresenta as escolhas e acompanha cada entrega até a próxima decisão. |
| [Minerador](.claude/agents/01-minerador.md) | Encontra anúncios no mercado escolhido e separa os que levam para página ou WhatsApp. |
| [Caçador de oportunidades internacionais](.claude/agents/31-cacador-de-oportunidades-internacionais.md) | Quando você quer escolher onde minerar, compara países e procura sinais de demanda local. |
| [Analista de saturação](.claude/agents/32-analista-de-saturacao.md) | Mostra o que os concorrentes repetem no produto, na promessa, no mecanismo e no anúncio. |
| [Validador de oferta](.claude/agents/18-validador-de-oferta.md) | Confere os sinais de demanda e mostra o que ainda falta validar. |

</details>

<details>
<summary><img src="docs/icones/guia/ideias.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Modelagem e público · 7</strong></summary>

| Agente | Responsabilidade |
| --- | --- |
| [Analista de oferta](.claude/agents/02-analista-de-oferta.md) | Faz o raio-X da referência escolhida pelos seis pilares. |
| [Analista de copy vencedora](.claude/agents/29-analista-de-copy-vencedora.md) | Desmonta o argumento de um anúncio e aponta o que vale testar na sua oferta. |
| [Gerador de ideias](.claude/agents/03-gerador-de-ideias.md) | Propõe 10 modelagens e explica o que muda em cada uma. |
| [Pesquisador de público](.claude/agents/04-pesquisador-de-publico.md) | Reúne dúvidas, objeções e relatos de quem pode comprar. |
| [GPS da oferta](.claude/agents/16-gps-da-oferta.md) | Identifica as dores, os desejos e as palavras que orientam a copy. |
| [Expansão internacional](.claude/agents/19-expansao-internacional.md) | Adapta a referência escolhida ao idioma, à moeda, ao preço e aos meios de pagamento do novo mercado. |
| [Simulador de público](.claude/agents/simulador-de-publico.md) | Antecipa dúvidas de compra, revisa a jornada e confere as previsões com as vendas reais. |

</details>

<details>
<summary><img src="docs/icones/guia/estrategia.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Estratégia e produto · 5</strong></summary>

| Agente | Responsabilidade |
| --- | --- |
| [Diretor de copy](.claude/agents/28-diretor-de-copy.md) | Liga o motivo de compra e a principal objeção a uma prova concreta. |
| [Estrategista](.claude/agents/05-estrategista-de-oferta.md) | Monta a ficha com a promessa, o produto, os planos, os preços e os bônus. |
| [Especialista em experiência de produto](.claude/agents/34-especialista-em-experiencia-de-produto.md) | Compara apps do nicho e testa a primeira tarefa na prévia. |
| [Estrategista de monetização](.claude/agents/26-estrategista-de-monetizacao.md) | Compara manter os planos com oferecer complementos ou upgrades opcionais. |
| [Financeiro](.claude/agents/20-financeiro.md) | Calcula a margem e o CPA máximo para a oferta se pagar. |

</details>

<details>
<summary><img src="docs/icones/guia/criativos.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Anúncios e produção · 5</strong></summary>

| Agente | Responsabilidade |
| --- | --- |
| [Pesquisador orgânico](.claude/agents/15-pesquisador-organico.md) | Compara views, curtidas e os primeiros três segundos no TikTok, Reels e Shorts. |
| [Copywriter de anúncio](.claude/agents/07-copywriter-anuncio.md) | Escreve por subpúblico, ângulo e nível de consciência, respeitando a duração, a voz e a estrutura escolhidas. |
| [Diretor de B-rolls](.claude/agents/24-diretor-de-brolls.md) | Confere os vídeos disponíveis. Quando falta cena, pesquisa primeiro no TikTok e depois em outras redes e bancos como o Pexels. Verifica a autorização de uso. |
| [Criativos](.claude/agents/12-criativos.md) | Abre cada anúncio com vídeo em movimento, mantém vídeo no corpo e usa imagens só como apoio depois do gancho. |
| [Diretor de qualidade audiovisual](.claude/agents/33-diretor-de-qualidade-audiovisual.md) | Confere imagem, voz e vídeo completo e aponta em qual segundo corrigir. |

</details>

<details>
<summary><img src="docs/icones/guia/funil.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Página, WhatsApp e checkout · 7</strong></summary>

| Agente | Responsabilidade |
| --- | --- |
| [Copywriter de página](.claude/agents/08-copywriter-pagina.md) | Escreve a página de vendas (TSL) ou o roteiro do vídeo (VSL). |
| [Construtor de página](.claude/agents/09-construtor-de-pagina.md) | Monta a página e confere como ela aparece no celular e no computador. |
| [Especialista X1](.claude/agents/22-especialista-x1.md) | No WhatsApp, organiza a conversa desde a primeira mensagem até o pagamento e a entrega. |
| [Analista de comportamento X1](.claude/agents/35-analista-de-comportamento-x1.md) | Compara dúvidas de quem comprou e de quem saiu da conversa. |
| [Cadastro de produto](.claude/agents/10-cadastro-de-produto.md) | Prepara os planos e os links de checkout e pede autorização antes do cadastro. |
| [Especialista em CRO](.claude/agents/25-especialista-cro.md) | Localiza a perda por etapa na página, VSL, quiz ou checkout e propõe o próximo teste. |
| [Especialista em recuperação](.claude/agents/27-especialista-em-recuperacao.md) | Separa pendências, desistências e problemas de acesso. Prepara respostas sem enviar. |

</details>

<details>
<summary><img src="docs/icones/guia/resultados.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Revisão, tráfego e testes · 5</strong></summary>

| Agente | Responsabilidade |
| --- | --- |
| [Revisor de persuasão](.claude/agents/30-revisor-de-persuasao.md) | Confere se o anúncio, a página ou o WhatsApp entregam o que foi prometido antes de gastar com produção. |
| [Revisor](.claude/agents/14-revisor.md) | Confere a oferta, os criativos, os preços e os links antes da publicação. |
| [Gestor de tráfego](.claude/agents/17-gestor-de-trafego.md) | Planeja a mídia, prepara a campanha em rascunho quando você pede e analisa os resultados. |
| [Experimentos](.claude/agents/21-experimentos.md) | Compara o controle com uma variação de gancho, subpúblico, nível de consciência, ponte ou cena inicial. |
| [Curador de aprendizados](.claude/agents/23-curador-de-aprendizados.md) | Registra o que funcionou, em quais condições e o que vale repetir. |

</details>

<a name="guias"></a>

## <img src="docs/icones/guia/arquivos.svg" width="32" height="32" align="middle" alt=""> Guias e arquivos

[Instalação](docs/README.md) &nbsp; · &nbsp; [Atualização](docs/atualizacao.md) &nbsp; · &nbsp; [Ofertas](docs/ofertas.md) &nbsp; · &nbsp; [Cenas](docs/cenas.md) &nbsp; · &nbsp; [Novidades](docs/CHANGELOG.md)

<details>
<summary><img src="docs/icones/guia/arquivos.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Mapa do projeto</strong></summary>

| Pasta | O que você encontra |
| --- | --- |
| [`.claude/`](.claude/) | Agentes, responsabilidades e habilidades da equipe. |
| [`docs/`](docs/) | Guias de instalação, atualização e uso. |
| [`ferramentas/`](ferramentas/) | Scripts de produção, análise e testes. |
| [`referencias/`](referencias/) | Métodos de pesquisa, copy, criativos e conversão. |

As instruções de cada ambiente ficam em [AGENTS.md](AGENTS.md) para Codex e ChatGPT, [CLAUDE.md](CLAUDE.md) para Claude Code e [GEMINI.md](GEMINI.md) para Gemini e Antigravity.

</details>

<details>
<summary><img src="docs/icones/guia/privado.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Dados e backup</strong></summary>

O código fica no GitHub. As ofertas, as configurações privadas e as exportações ficam em uma pasta local separada. Mantenha uma cópia de segurança dessa pasta fora do repositório. Consulte o [guia de dados das ofertas](docs/ofertas.md).

</details>

<details>
<summary><img src="docs/icones/guia/extras.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Conectores e ferramentas opcionais</strong></summary>

A agência usa as integrações disponíveis e avisa quando algo precisa ser configurado.

| Conector | Pra quê |
|---|---|
| **Meta Ads** | Dados e relatórios pelo MCP da Meta primeiro. Só preparar rascunho mediante pedido, sem ativar. |
| **Checkout** (Hotmart, Wiapy...) | Cadastrar o produto |
| **ElevenLabs** | Voz dos vídeos |
| **Utmify** | Saber qual anúncio gerou cada venda |
| **Google Drive** | Ler materiais de apoio |
| **Higgsfield / Google Flow** | Vídeos com IA (pago, sempre com o seu ok) |

**Ferramentas opcionais**

O `humanizer` ajuda a revisar a linguagem, o `hyperframes` monta e legenda os vídeos e o `playwright-cli` automatiza a navegação.

</details>

<details>
<summary><img src="docs/icones/guia/ajuda.svg" width="26" height="26" align="middle" alt=""> &nbsp;<strong>Perguntas frequentes</strong></summary>

**Preciso saber programar?**

Você conversa com o CEO em português. A instalação por mensagem exige acesso à pasta do projeto e ao terminal.

**Funciona para produtos de qualquer preço?**

Sim. A equipe considera a margem e o custo de aquisição. Para produtos de maior valor, pode sugerir uma apresentação em vídeo.

**A agência pode gastar dinheiro sozinha?**

O uso de créditos, o cadastro de produtos e a campanha dependem da sua autorização. A campanha fica em rascunho até você pedir a ativação.

**E se eu fechar o chat no meio?**

A agência registra o andamento de cada oferta. Na mesma pasta, peça “Continue a oferta do planner”.

**Posso vender em outros idiomas?**

Sim. Informe o país e o idioma para a equipe adaptar a pesquisa, os textos e os criativos ao mercado escolhido.

</details>

---

<p align="center">
  <a href="#inicio">Voltar ao início</a> &nbsp; · &nbsp;
  <a href="LICENSE">Licença MIT</a> &nbsp; · &nbsp;
  <a href="docs/icones/guia/LICENSE.txt">Ícones Lucide</a> &nbsp; · &nbsp;
  <a href="docs/icones/LICENSE.txt">Lobe Icons</a>
</p>
