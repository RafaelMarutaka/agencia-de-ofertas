<div align="center">

# Agência de Ofertas

**Pesquise ofertas, crie anúncios e descubra o que testar na próxima campanha.**

![Claude Code](https://img.shields.io/badge/Claude_Code-21_agentes-D97757?style=flat-square)
![Direct response](https://img.shields.io/badge/Direct_Response-TSL_%C2%B7_VSL_%C2%B7_X1-167D71?style=flat-square)
![Licença MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-54657E?style=flat-square)

[Começar](#como-comecar) · [Ver um exemplo](#na-pratica) · [Copiar pedidos](#pedidos-prontos) · [Conhecer a equipe](#equipe)

</div>

No **Claude Code**, você conversa em português com o **CEO**, o agente que coordena a equipe. Ele chama os especialistas de cada etapa e traz as escolhas para o mesmo chat.

Em **direct response**, cada anúncio convida a pessoa a dar um passo que você consegue medir, como abrir a página, chamar no WhatsApp ou comprar. A agência ajuda a montar esse caminho e a descobrir onde as vendas estão travando.

> **Um primeiro pedido**
>
> Quero vender um kit de moldes para roupas de pet na Argentina. Pesquise anúncios em espanhol e compare quem vende por página com quem fecha pelo WhatsApp. Me mostre as melhores referências antes de criar a minha oferta.

<a id="como-comecar"></a>

## 🚀 Como começar

**Primeira vez por aqui?** Abra o [Claude Code](https://claude.com/claude-code) em uma pasta vazia e cole este pedido no chat.

```text
Instale a Agência de Ofertas nesta pasta usando o repositório abaixo.
https://github.com/RafaelMarutaka/agencia-de-ofertas

Confira os requisitos, prepare a pasta privada das ofertas e rode os testes.
Quando terminar, me mostre como abrir uma conversa com o CEO.
```

**Já instalou?** Abra a pasta da agência no Claude Code. Escreva o que quer vender ou digite `/nova-oferta`. Pode começar com um nicho, um link de anúncio ou um produto que você já tem. Para continuar um trabalho salvo, digite `/oferta`.

<details>
<summary><strong>Prefiro instalar pelo terminal</strong></summary>

Use Git, Python 3.12 ou superior e o Claude Code instalado. Abra o terminal na pasta em que deseja guardar o projeto.

```sh
git clone https://github.com/RafaelMarutaka/agencia-de-ofertas.git
cd agencia-de-ofertas
python -m venv ../.venv-agencia
```

Para guardar as ofertas em um local personalizado, veja [onde ficam os dados](#dados) antes de continuar.

Ative o ambiente com `..\.venv-agencia\Scripts\Activate.ps1` no PowerShell ou `source ../.venv-agencia/bin/activate` no macOS e Linux. Se o seu sistema usa `python3`, use esse nome para criar o ambiente.

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python ferramentas/dados.py pasta
python ferramentas/config.py iniciar
python -m unittest discover -s testes
claude --agent ceo
```

O último comando abre o chat com o CEO.

</details>

<a id="na-pratica"></a>

## 🧵 Uma oferta na prática

Vamos continuar com o kit de moldes para roupas de pet. O exemplo abaixo mostra as decisões que você toma em cada etapa.

### 1. Encontrar uma referência

Na **mineração**, a equipe pesquisa anúncios na Biblioteca da Meta e verifica para onde cada um leva. Você escolhe o país, o idioma e o canal. Se quiser comparar canais, recebe os resultados separados.

| Canal | Caminho de quem compra |
| --- | --- |
| **TSL** | Lê a oferta em uma página de vendas e segue para o checkout, a tela de pagamento. |
| **VSL** | Assiste ao vídeo de vendas na página e segue para o checkout. |
| **WhatsApp X1** | Abre uma conversa, tira dúvidas e recebe as orientações de pagamento. |

Para encontrar anúncios de X1, a equipe também pesquisa termos como `moldes para perros por solo api` e confere se o botão abre o WhatsApp. Um anúncio ativo há semanas é uma pista para investigar. Só os dados de vendas e custos mostram se ele dá lucro.

### 2. Criar uma oferta própria

Você escolhe uma referência. A equipe faz o **raio-X** usando [seis pilares](referencias/metodo-6-pilares.md) e apresenta **10 modelagens**. Cada uma muda uma decisão importante da oferta original, sem copiar o material do concorrente.

Por exemplo, se os moldes são para costureiras experientes, uma modelagem pode focar em quem vai fazer a primeira peça. Outra pode manter o público e mudar o formato, com moldes organizados por tamanho para imprimir.

Depois da sua escolha, o **GPS do público** pesquisa as dúvidas, os desejos e as palavras que os compradores usam. A **ficha da oferta** reúne promessa, produto, preço, planos, bônus e garantia. Você revisa e aprova a ficha antes da produção.

### 3. Preparar o funil e os criativos

Com a ficha aprovada, a equipe prepara a **copy** (o texto de venda), a página ou o roteiro da conversa e os **criativos** (as imagens e os vídeos dos anúncios).

Na criação de um anúncio novo, o CEO apresenta as escolhas no chat. Você pode comparar dois tons usando o mesmo produto.

| Tom | Exemplo de hook, a primeira frase do anúncio |
| --- | --- |
| **White** · parte de uma dificuldade | “Vai costurar a primeira roupinha do seu cachorro? Comece por estas duas medidas.” |
| **Black** · questiona um hábito | “Você ainda escolhe o molde só pelo peso do cachorro?” |

Esses exemplos estão em português. Para a Argentina, a equipe adapta a copy ao espanhol local e os preços ao peso argentino (ARS). Você pode definir separadamente a moeda da venda e a da conta de anúncios.

**O produto fica com você.** A equipe escreve o pedido para criar o produto digital no Codex. Você produz, confere e envia o link ou as amostras reais para usar na demonstração.

### 4. Revisar a campanha e decidir o próximo teste

O revisor confere preço, links e destino. Você recebe um pacote por anúncio com a mídia, a copy, o título, o botão e o link ou a mensagem inicial do X1. Se pedir e a integração permitir, a equipe prepara um **rascunho na Meta**.

Depois que a campanha rodar, peça uma análise. A equipe consulta a Meta primeiro e cruza os dados disponíveis com UTMify, checkout e atendimento. Ela separa as vendas confirmadas das conversões que cada plataforma atribui aos anúncios.

> **Exemplo de decisão**
>
> Um anúncio gerou 40 conversas e 2 pagamentos. Outro gerou 20 conversas e 4 pagamentos. Com o mesmo gasto e o mesmo ticket, o segundo trouxe o dobro de vendas. Antes de trocar o hook do primeiro, vale conferir em qual parte da conversa as pessoas desistiram.

<a id="pedidos-prontos"></a>

## 💬 Pedidos para copiar no chat

| Quero… | O que dizer ao CEO |
| --- | --- |
| Minerar | “Procure ofertas low ticket de costura no México que vendem pelo WhatsApp.” |
| Modelar | “Faça o raio-X deste anúncio e me mostre 10 modelagens.” |
| Comparar criativos | “Faça 3 hooks para o mesmo body. Mantenha a demonstração e o CTA.” |
| Variar um vencedor | “Estes são os criativos validados. Use as métricas para decidir o que variar.” |
| Retomar | “Abra a oferta de moldes da Argentina e me mostre onde paramos.” |
| Montar a campanha | “Prepare o rascunho na Meta e me mostre como ficou antes de publicar.” |
| Analisar o tráfego | “Compare os últimos 7 dias por criativo. Qual teve o menor CPA em vendas pagas?” |

Para variar um vencedor, basta enviar a peça validada. A equipe procura o histórico e escolhe o que testar. Se faltar uma ligação segura entre o arquivo e o anúncio, ela sinaliza a dúvida.

[Ver mais pedidos prontos](PROMPTS.md) · [Entender as variações](referencias/variacoes.md) · [Ver como a equipe analisa os dados](referencias/analise-integral.md)

<details>
<summary><strong>Guia rápido dos termos de direct response</strong></summary>

| Termo | Em português claro |
| --- | --- |
| **Ticket** | Valor da compra. Low ticket é uma oferta de preço baixo para aquele mercado. |
| **Funil** | Caminho que a pessoa percorre desde o anúncio até a compra. |
| **Hook** | Frase ou cena de abertura que chama a atenção. |
| **Body** | Parte do anúncio que apresenta o produto e mostra como ele resolve o problema. |
| **CTA** | Convite para a próxima ação, como “Ver os moldes” ou “Chamar no WhatsApp”. |
| **CTR de link** | Percentual das impressões do anúncio que geraram cliques no link. |
| **CPA** | Custo por aquisição. Para venda paga, divida o gasto pelos compradores confirmados atribuídos ao anúncio. |
| **ROAS** | Receita atribuída dividida pelo gasto em anúncios. Um ROAS bruto de 2 indica R$ 2 em vendas para cada R$ 1 de mídia, antes de descontar taxas e outros custos. |

</details>

## 🔐 O que depende da sua aprovação

- **Produção paga.** Antes de usar créditos de IA, a equipe apresenta a estimativa e espera seu aval.
- **Produto e checkout.** Cadastro, cobrança real e alterações na conta precisam de autorização específica.
- **Publicação.** Aprovar uma copy ou um rascunho não autoriza ativar uma campanha, publicar um site ou enviar mensagens em seu nome.

<a id="equipe"></a>

## Por dentro da agência

<details>
<summary><strong>Quem faz o quê entre os 21 agentes?</strong></summary>

O **CEO** recebe seu pedido, reúne as escolhas no chat e chama os especialistas necessários para aquela etapa.

| Frente | Quem participa |
| --- | --- |
| Mineração e modelagem | Minerador, validador de oferta, analista de oferta e gerador de ideias |
| Pesquisa | Pesquisador de público, GPS da oferta e pesquisador orgânico |
| Estratégia | Estrategista de oferta, expansão internacional e financeiro |
| Produção | Copywriter de anúncio, copywriter de página, construtor de página e criativos |
| Venda | Cadastro de produto e especialista X1 |
| Revisão e resultados | Revisor, gestor de tráfego, experimentos e curador de aprendizados |

[Ver os agentes](.claude/agents/) · [Ver as 17 skills](.claude/skills/) · [Como o CEO distribui o trabalho](referencias/coordenacao.md)

</details>

<details>
<summary><strong>Quais ferramentas posso conectar?</strong></summary>

Você pode começar com uma ideia e materiais próprios. As conexões entram conforme o trabalho. Se faltar acesso, a equipe indica o que conseguiu verificar e o que ficou pendente.

| Para quê | Ferramentas |
| --- | --- |
| Pesquisar anúncios e ler campanhas | Biblioteca de Anúncios e MCP da Meta Ads conectado à conta |
| Conferir a origem das vendas | UTMify e relatórios do checkout |
| Desenhar o atendimento X1 | WhatsApp e Leona |
| Preparar o pagamento | Plataforma de checkout, como Hotmart ou Wiapy |
| Produzir voz e vídeo | ElevenCreative MCP para voz, HyperFrames para edição e Higgsfield ou Google Flow para geração |
| Consultar materiais próprios | Google Drive ou arquivos locais autorizados |

</details>

<a id="dados"></a>

<details>
<summary><strong>Onde ficam minhas ofertas? Como trago as antigas?</strong></summary>

A equipe guarda cada oferta em uma pasta separada, fora do repositório. O local padrão é `Agencia de Ofertas - Dados` na pasta do seu usuário. Para ver o caminho exato, use este comando no terminal do projeto.

```sh
python ferramentas/dados.py pasta
```

Para escolher outro local, configure `AGENCIA_DADOS` com o caminho completo de uma pasta privada fora do Git, antes de iniciar a agência. Autorize o acesso a essa pasta no Claude Code quando necessário.

**Se você já usava a versão anterior**, faça um backup e revise suas alterações locais antes de atualizar. Na cópia que ainda contém suas ofertas, confira a prévia da migração.

```sh
python ferramentas/dados.py migrar
```

Depois de revisar, use `python ferramentas/dados.py migrar --confirmar` para copiar as ofertas. A origem permanece intacta e as pastas que já existem no destino são preservadas. Confira as cópias e transfira separadamente configurações e históricos privados. Mantenha chaves, dados dos clientes e backups fora do GitHub.

[Guia de portabilidade](referencias/portabilidade.md)

</details>

---

[Histórico de mudanças](CHANGELOG.md) · [Licença MIT](LICENSE)
