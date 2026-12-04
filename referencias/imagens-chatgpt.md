# Gerar imagens no ChatGPT do Rafael

Escopo: mockups do produto (sempre a partir da capa e das amostras reais que o Rafael mandou em `06-produto/`), imagens do checkout, do X1 e de apoio aos criativos. Imagens que vão DENTRO da página de vendas (mockup do hero, prévias, capas de bônus) seguem `.claude/skills/pagina-low-ticket/references/imagens-chatgpt.md`.

Usado por: construtor-de-pagina (mockups e imagens da página), criativos (mockups, cenas e fundos estáticos), cadastro-de-produto (imagem do checkout a partir do mockup). Mockups vão pra `06-produto/mockups/` e são listados em `06-produto/mockups/mockups.md` (arquivo, de qual material saiu, onde é usado), pra um agente reaproveitar o do outro.

## Como
**Sempre no modo Work do ChatGPT** (seletor "Chat / Work" no topo). Se o Work não gerar a imagem ou não aceitar o anexo, pare e avise; não troque pro Chat por conta própria.
**Todo prompt pede o GPT Images explicitamente** (comece com "Use o GPT Images para gerar esta imagem. Não monte por código, canvas ou colagem.").

1. Abra o navegador logado do operador (`privado/config.json > operador.navegador_logado`; no caso do Rafael, o Brave) em chatgpt.com, já logado na conta dele. Se não estiver logado, peça pro Rafael entrar; nunca digite senha.
2. Abra uma conversa nova por oferta, chamada `<OFERTA> - imagens`, e reaproveite ela pra manter o estilo consistente.
3. Mande um prompt por imagem, no formato abaixo. Baixe a imagem e salve com nome descritivo na pasta da oferta.

## Prompt base
"Crie uma imagem <formato: quadrada 1:1 | vertical 9:16 | horizontal 16:9>.
Cena: <o que aparece, onde, luz>.
Produto: <capa/material aberto/tablet com o PDF>, com o título '<nome exato do produto>' legível.
Estilo: foto realista de produto, fundo <cor/ambiente do nicho>, sem marca d'água, sem logos de terceiros.
Texto na imagem: <só se precisar, curto, em PT-BR/espanhol>."

## Lista mínima por oferta
- Capa do produto: **é a do Rafael** (`06-produto/capa/`). Não gere capa nova; sem ela, o mockup fica pendente.
- Mockup "material aberto" mostrando uma página de amostra real do Rafael (nunca uma página inventada)
- Mockup em celular/tablet
- Kit completo (produto + bônus)
- Imagem do checkout (1:1) e banner do topo do checkout
- 3 imagens 9:16 de cena de uso (pessoa do público usando o material) pra página e criativos estáticos

## Cuidados
- Sem rosto de pessoa real conhecida, sem marca de terceiros, sem "antes e depois" de corpo.
- Conferir o texto da imagem: IA erra letra. Se errar, pedir correção ou colocar o texto depois no editor.
- Mande a capa e as páginas reais como anexo no ChatGPT e peça pra compor o mockup com elas, sem redesenhar o conteúdo das páginas.
