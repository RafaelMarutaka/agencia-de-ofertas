# Formatos de saída

Tudo em português do Brasil (ver regra 7 do SKILL.md). Zero travessão.

## 1. Onde salvar

- Mineração: `ofertas/_mineracao/<AAAA-MM-DD>-<tema>.md` na área privada indicada por `python ferramentas/dados.py pasta`.
- Evidências e progresso em JSON conforme `referencias/mineracao.md`, junto ao relatório avulso ou em `01-referencia/mineracao.json` quando houver ID.
- Referência escolhida: `ofertas/<id>/01-referencia/referencia.md` (modelo em `ferramentas/modelos/oferta/01-referencia/referencia.md`) + material recebido em `ofertas/<id>/01-referencia/fontes/`. A escolha também vai pro `oferta.json` via `python ferramentas/oferta.py escolha <id> referencia ...`.
- Vídeos baixados: `ofertas/<id>/10-anuncios/referencias-organicas/` (fora do que vai pra anúncio).
- Raio-X, modelagens, GPS e ficha NÃO são desta skill (ver `OFERTA.md` da oferta pra saber onde cada um fica).
- Sem repositório na sessão: salvar no diretório de trabalho com os mesmos nomes e enviar os arquivos ao operador.

## 2. Arquivo de mineração

```
# Mineração <data>: <tema>, <mercados>

Fonte: <Biblioteca de Anúncios via conector | navegador>, só anúncios ativos. <orgânico: TikTok, Shorts, Reels, quais deram certo>.
Faixa de ticket: <faixa pedida>.
Tudo aqui é sinal comercial, não venda confirmada.
Limites: <o que não deu pra ver e por quê; "dias no ar" é mínimo>.

## Ranking por canal

Repetir por canal selecionado. Informar quantidade aprovada, meta e faltantes. Com as três opções, mínimo de 30 linhas qualificadas, 10 por canal. Cada lista traz todas as suas ofertas, mesmo se a nota for baixa.

### <canal> · <aprovadas>/<meta> · <completa ou parcial>

| ID | Produto e anunciante | País e preço | Ativos | Início e dias | Nota /10 e motivo | Biblioteca | Anúncio mais antigo | Destino verificado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <TSL-01> | <nome> | <país e preço> | <n> | <data e dias> | <nota e motivo> | <link> | <link> | <link e prova> |

Por ID, mostre o observado, o argumento do vendedor, a interpretação e o que não conseguiu verificar. Inclua a decomposição da nota, riscos, variações, duplicações, orgânico e as evidências de canal. Em VSL, informe o tempo do pitch e da liberação ao assistir. Em TSL, onde já se compra. Em X1, a confirmação do WhatsApp direto. Separe faixas ou sinais quando solicitado, sem contar linhas duas vezes.

## Sinais de procura no orgânico
| Plataforma | Vídeo (link) | Perfil | Seguidores | Views | Razão | Data | Pede o material nos comentários? |
Comentários pedindo o material (traduzidos pro português, com link):
- "<frase> (tradução)" (<link>)

## Tendência de busca
<tema>: <sobe / estável / cai / sazonal com pico em mês X> (<fonte>) ou "não consegui ver".

## Descartados e por quê
- <anunciante>: <motivo>.

## Buscas usadas
- <termo exato> (<tradução, se ES>) (<país>): <nº de resultados ou "0 resultados">

## Links da Biblioteca de Anúncios
- **<anunciante>**: [página](<link view_all_page_id>) · [anúncio](<link ?id=>)
(um por anunciante citado em qualquer tabela)

## Próximo passo sugerido
<uma linha: qual destrinchar e por quê>
```

## 3. Cartão da referência

Usar o modelo `ferramentas/modelos/oferta/01-referencia/referencia.md`. Um cartão por oferta escolhida, com:
- identificação (anunciante, page_id, produto traduzido, irmãos fora da contagem, mercado, canal);
- fontes com link (Biblioteca da página, anúncio mais antigo ativo do produto, busca que achou, destino, checkout público, arquivos em `fontes/`);
- evidências só do produto, com rótulo (Observado, Alegação do anunciante, Leitura, Não consegui ver);
- o que o raio-X ainda precisa ver.

## 4. Mensagem final no chat

Curta, em português, sem relatório de passos: os rankings completos por canal com links, nota de 0 a 10, ativos e dias (ou a referência gravada), onde salvou, o que não conseguiu ver, o que o operador precisa fazer e, se houver, o achado lateral em uma linha.
