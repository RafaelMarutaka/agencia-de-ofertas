# Exemplos de métricas (dados FICTÍCIOS)

Nada aqui vem de conta real. Os IDs começam com 9000, 1200, 1300 e 2380, os compradores são `c001` e `b001`, e os valores são inventados. Os arquivos seguem os formatos reais de exportação, pra validar a importação e as perguntas:

| Arquivo | Formato |
|---|---|
| `entrada/meta/2026-11-10_mx.json`, `2026-11-23_mx.json`, `2026-11-10_br.json` | resposta da API de Insights da Meta (nível anúncio, por dia) e criativos dos anúncios |
| `entrada/meta/2026-11-23_br.csv` | exportação do Gerenciador de Anúncios em pt-BR (nível Anúncio, detalhamento por Dia) |
| `entrada/leona/*.csv` | conversas por anúncio e dia |
| `entrada/checkout/*.csv` | vendas com status, método, valor, taxa, reembolso, anúncio (ou vazio) e comprador (apelido) |
| `entrada/player/2026-11-23_br.json` | player da VSL: visitas, plays, alcance por segundo, por versão do vídeo |
| `pecas/*` | marcadores no lugar dos vídeos (só pra ter um hash por versão de arquivo) |

As ofertas são `_exemplo-x1-mx` (X1 no México) e `_exemplo-direct-br` (TSL e VSL no Brasil). As duas já têm histórico de aprendizado em `ofertas/_exemplo-*`. Há duas coletas:
- **10/11:** dias 3 a 9. Três OXXO ainda pendentes.
- **23/11:** dias 3 a 22, reconsultando a semana 1. Os OXXO aparecem confirmados, há um reembolso e duas conversões atrasadas da Meta.

O que dá pra ver com esses dados:
- **A mesma peça em vários anúncios:** o vídeo do México roda no X1 e na VSL do Brasil, com outro ID de vídeo.
- **Um anúncio dinâmico:** tem só o resultado do anúncio inteiro, que não é dividido entre as peças.
- **Um anúncio de imagem:** as métricas de vídeo ficam inaplicáveis.
- **Um teste curto:** uma compra barata, que fica em 1º lugar com pouca evidência.
- **Um anúncio sem compra:** o gasto aparece e o CPA fica sem valor.
- **O erro do botão Premium:** três dias com o botão abrindo o Básico.
- **Um CPM que sobe com o CTR estável.**
- **Vendas sem anúncio:** duas, com origem desconhecida.

```bash
python exemplos/metricas/gerar_exemplos.py
```
```bash
python exemplos/metricas/montar_demo.py /tmp/dados-demo
```
```bash
python ferramentas/metricas.py --dados /tmp/dados-demo status
```

O primeiro comando regrava estes arquivos. O segundo monta a base de demonstração e importa a coleta de 23/11 duas vezes, pra mostrar que nada duplica.
