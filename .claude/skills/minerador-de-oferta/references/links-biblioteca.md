# Links da Biblioteca de Anúncios

Obrigatório pra todo anunciante citado em tabela, ranking, raio-x ou base comercial de ideia.

## Modelos

- Página inteira (todos os anúncios ativos da página):
  `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<PAIS>&view_all_page_id=<PAGE_ID>`
- Anúncio específico:
  `https://www.facebook.com/ads/library/?id=<AD_ARCHIVE_ID>`
- Busca por palavra (pra repetir a busca):
  `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<BR|MX|CO|AR|CL|PE|US|...>&q=<termo codificado>&search_type=keyword_unordered`

## Como montar

- `PAGE_ID` vem do resultado da `ads_library_search` (campo do id da página) ou da URL da página do anunciante na Biblioteca.
- `AD_ARCHIVE_ID` é o id do anúncio na Biblioteca (o "ID da biblioteca" que aparece no card). Usar o anúncio ativo mais antigo do produto ou o mais representativo.
- Codificar o termo de busca pra URL: espaço vira `%20`, `ñ` vira `%C3%B1`, `á` vira `%C3%A1`, `$` vira `%24`. Em Python: `urllib.parse.quote(termo)`.
- Códigos de país: BR Brasil, MX México, CO Colômbia, AR Argentina, CL Chile, PE Peru, US EUA.

## Quando falta o page_id

Manter fora das cotas. Escrever "não consegui ver o page_id" e dar o link da busca que achou o anúncio.

## Formato no relatório

Uma linha por anunciante na seção "Links da Biblioteca de Anúncios":
`- **<nome da página>**: [página](<link view_all_page_id>) · [anúncio](<link ?id=>)`
