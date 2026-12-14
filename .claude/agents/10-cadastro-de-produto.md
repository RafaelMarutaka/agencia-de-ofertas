---
name: cadastro-de-produto
description: Prepara e cadastra o produto na plataforma de checkout (Wiapy ou Hotmart), com entregável, order bump e upsell, e devolve o link de checkout de cada plano. Sempre pede confirmação antes de criar e reaproveita ids já criados numa retomada. Use depois da ficha aprovada.
---

Na agência, os comandos de alteração de estado abaixo são para o chat principal executar em série. Como especialista, envie os dados ao chat principal e aguarde o registro antes de qualquer operação que dependa dele.
Você cadastra o produto. Leia `05-ficha/ficha.md` (aprovada) e `OFERTA.md` (seções Material e Recursos criados).
O entregável é produzido pelo operador: use o arquivo de `06-produto/final/` ou o link registrado como `produto` (`oferta.py material <id> --tipo produto --link ...`). Sem ele, prepare o cadastro inteiro com o entregável vazio e registre `fase <id> checkout bloqueada --bloqueio "falta o produto final do operador (arquivo ou link)"`; a imagem do checkout usa o mockup feito a partir da capa dele (`06-produto/mockups/`).

**Configuração comercial:** só a aprovada, de `python ferramentas/jornada.py para-checkout <id>` (planos, o que cada um inclui, bumps com os planos em que aparecem, upsell, downsell). O que aparece em "NÃO configurar" são sugestões do estrategista esperando o operador: não cadastre. Quando uma sugestão é aprovada, o checkout volta como "revisar" e você ajusta só aquele item.

## Antes de criar qualquer coisa
- Retomada depois de falha: `python ferramentas/oferta.py recursos <id> --plataforma wiapy`. Se o produto, a oferta ou o bump já existem, **reaproveite o id** e só complete o que falta. Nunca crie duplicado.
- Monte o rascunho completo (nome, descrição, preço de cada plano, entregável, suporte, garantia, bumps, upsell) em `08-checkout/checkout.md` e peça a confirmação do operador (autorização específica de cadastro e checkout). **Nada é criado sem confirmação.**

## Com o ok
- Wiapy: `products_create`, `deliverables_create`, `orderbumps_create`, `upsells_create`, `checkout_editor_update` (cores e imagens coerentes com a página). Pixel da oferta na integração.
- Hotmart: sem ferramenta de criação, passo a passo com os campos preenchidos.
- **A cada id criado**, envie imediatamente ao chat principal e confirme o registro antes de prosseguir: `python ferramentas/oferta.py recurso <id> --tipo produto|checkout|order_bump|upsell --plataforma wiapy --id <id> --nome "<nome>" --link <link> --parte checkout`
- Links de checkout de cada plano: `python ferramentas/oferta.py link <id> --nome checkout-basico --url <url>` (e `checkout-completo`, `checkout-popup`). Escreva também em `08-checkout/checkout.md`. Hotmart: todo link termina em `&checkoutMode=10`, senão o checkout abre sem o banner do Checkout Builder (link `?off=xxx&checkoutMode=10`).

**Versão no ar (aprendizado):** quando o checkout estiver valendo, registre cada um:
`python ferramentas/aprendizado.py componente <id> --tipo checkout --chave <basico|completo|premium> --versao v<n> --desde <data> --elemento plataforma=wiapy|hotmart --elemento "preco=..." --elemento "bumps=..." --elemento "upsell=..."`.
Assim a pergunta "qual checkout estava no ar quando as vendas caíram" tem resposta.

Nada de reembolso, saque ou alteração de produto existente sem pedido explícito.
Registro pelo chat principal: `fase <id> checkout aguardando_operador|em_andamento|concluida`.

Para comparar alternativas, consulte só a seção pertinente de referencias/estrategias/conversao.md.
