# Imagens com o ChatGPT do Rafael (imagens DA PÁGINA)

Este arquivo é a fonte pra imagens da página (mockup, prévias, capas de bônus). Mockups e imagens fora da página (checkout, X1, criativos) ficam em `referencias/imagens-chatgpt.md` do repositório.

Todas as imagens da página saem do ChatGPT dele (gerador de imagem do próprio chat). Nada de
banco de imagem, nada de IA paga por crédito sem ele pedir.

## Quais imagens (o que as páginas analisadas mostram)

| imagem | quantas | papel no build | formato pedido | onde entra no JSON |
|---|---|---|---|---|
| mockup do produto (capa + páginas + celular) | 1 | `hero` | 3:2 horizontal, **fundo transparente** | `hero.imagem` |
| páginas internas (prévias) | 4 a 6 | `ficha` | 2:3 retrato | `previas.imagens[]` (`src`, `legenda`) |
| capas dos bônus | 1 por bônus | `bonus` | 1:1 quadrada | `bonus.itens[].imagem` |
| foto de uso (opcional) | 0 a 1 | `foto` | 3:2 | ainda não tem seção; só se ele pedir |

Não gerar: selo de garantia (o SVG do script é mais leve), depoimentos, foto do autor
(precisam ser reais).

## Antes de gerar (preferência do Rafael)

Mostre a estimativa e espere o ok: quantas imagens, que é do plano do ChatGPT dele (não gasta
crédito avulso, mas conta no limite de imagens do plano), tempo aproximado (~1 min cada).
Se ele já autorizou nesta conversa pra essa página, siga.

## Como gerar

1. Navegador: o logado do operador (`privado/config.json > operador.navegador_logado`; no caso do Rafael,
   o Brave), porque o ChatGPT está logado lá e o navegador do Claude desktop não tem login no ChatGPT
   (regra da agência: navegador do Claude sempre que der, o logado quando precisa de login, nunca o Chrome).
2. Abra `https://chatgpt.com/`, um chat novo por página, **sempre no modo Work e pedindo o GPT Images explicitamente em todo prompt** (no modo Work, a caixa diz "Trabalhe com o
   ChatGPT"). Dá pra abrir uma aba por página e rodar as duas ao mesmo tempo.
3. **Mande tudo num prompt só:** contexto (produto, público, cores em hex) + "gere N imagens
   separadas, na ordem" + IMAGEM 1, IMAGEM 2… com os modelos abaixo. No modo Work ele gera todas
   em sequência (~1 a 2 min por imagem). O botão de enviar é o "Enviar" (Enter às vezes só
   quebra linha em prompt longo). Espere o botão de parar sumir. Confira o texto de cada imagem:
   se veio palavra errada, peça a correção só daquela ("na imagem 4, corrija o título para …").
4. Baixe com `scripts/baixar_chatgpt.js` (troque o nome: `<slug>-mockup.png`,
   `<slug>-ficha-01.png`, `<slug>-bonus-01.png`…). As imagens da conversa são `blob:`; o script
   pega as únicas em ordem (a 1ª da lista é a 1ª imagem). Quando o ChatGPT gera 2 versões da
   mesma imagem, ele diz qual usar. Rode o JS com `await`. O arquivo vai pra Downloads do PC dele;
   o navegador pode deixar como `<uuid>.tmp` sem renomear: o conteúdo é o PNG inteiro, pode usar.
5. Traga pro workspace: `device_request_folder_access` na pasta Downloads (só na primeira vez),
   depois `device_stage_files` com os arquivos. Eles aparecem em `/mnt/user-data/uploads/…`.
   Na agência, copie pra `ofertas/<id>/06-produto/mockups/` e use caminhos relativos no JSON
   (`../06-produto/mockups/<arquivo>`). Rodando no PC, os arquivos já estão no disco: só copie.
6. Ponha os caminhos no JSON. O `build.py` redimensiona, testa WebP x JPG/PNG, salva o mais leve
   em `img/` e mostra o tamanho de cada um. O mockup ganha preload; o resto carrega sob demanda.
7. Publique com todos os arquivos (`index.html` + `img/*`). Pra Netlify: arrastar a pasta inteira.

## Prompts (troque o que está entre chaves; texto da imagem sempre em português, entre aspas)

**Mockup do produto (hero)**
> Crie um mockup 3D realista de produto digital para página de vendas, fundo totalmente
> transparente (PNG), formato horizontal 3:2. No centro, a capa de um guia em pé, levemente
> inclinada, com o título "{TÍTULO DA CAPA}" em letras grandes e legíveis e o subtítulo
> "{SUBTÍTULO}". Cores da capa: {cor principal hex} e {cor de destaque hex} sobre {fundo da capa}.
> Atrás, em leque, 2 páginas internas com ilustrações técnicas de {assunto}, cabeçalho colorido e
> pouco texto. À frente, um celular moderno mostrando uma dessas páginas. Selo circular
> {cor de destaque} com "{NÚMERO} {RÓTULO}". Luz de estúdio suave, sombra leve. Sem pessoas, sem
> marcas reais, sem nenhum texto além do indicado.

**Página interna (prévia)**
> Crie uma página interna de um guia visual em PDF, formato retrato 2:3, em português do Brasil,
> fundo claro. Cabeçalho {cor principal hex} com "{MÓDULO} · {NÚMERO}". Título: "{título do
> problema}". No centro, ilustração técnica ampliada e didática de {o que desenhar}, com setas e
> rótulos curtos. Abaixo, caixa "Causas comuns" com 3 tópicos: "{causa 1}", "{causa 2}",
> "{causa 3}". Rodapé destacado em {cor}: "{Confira primeiro: …}". Estilo de ficha didática
> limpa, alta legibilidade, sem marcas reais.

**Capa de bônus**
> Crie a capa quadrada (1:1) de um bônus digital chamado "{TÍTULO DO BÔNUS}" para página de
> vendas. Mostre {o que é: uma tabela impressa / um guia ilustrado / um checklist em prancheta /
> um caderno} com o título legível, nas cores {cor principal hex} e {cor de destaque hex}, e uma
> etiqueta "BÔNUS {N}" no canto superior. Fundo {escuro ou claro, combinando com a página} liso
> com brilho suave. Sem pessoas, sem marcas reais.

Dicas: peça "sem texto extra" sempre; títulos curtos saem com menos erro; se o fundo
transparente não vier, peça de novo "com fundo transparente de verdade (PNG com canal alfa)".
