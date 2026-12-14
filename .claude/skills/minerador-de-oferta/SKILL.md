---
name: minerador-de-oferta
description: "Minera ofertas na Biblioteca de Anúncios da Meta e no orgânico (TikTok, Shorts, Reels), separa cada oferta por produto, valida sinais de procura e escala, ranqueia e para pro operador escolher a oferta original. Da escolhida grava o cartão da referência (fontes, destino e evidências) que a agência usa no raio-X e nas 10 modelagens. É a mesma implementação de /minerar e do agente minerador. Chamada sozinha abre um formulário."
---

Mínimo de **10 ofertas distintas por canal selecionado**, cada uma com nota de **0 a 10** e pelo menos **3 dias** desde o início do anúncio mais antigo ainda ativo da oferta no canal. Exija **10 anúncios ativos para TSL**, **10 para VSL** e **5 para WhatsApp X1**. Com os três canais, entregue 10 + 10 + 10. Se faltar uma, continue pesquisando nesse canal. Siga `referencias/mineracao.md` e rode `python ferramentas/mineracao.py conferir <arquivo.json>` antes de apresentar o ranking. VSL exige vídeo como único argumento de venda inicial e liberação da compra pelo avanço até o pitch. Página de texto com vídeo de apoio e compra já disponível é TSL. **Vá fundo:** no máximo 1/3 das ofertas pode vir de busca de cabeça da lista de palavras-chave, e nada já apresentado antes (`mineracao.py vistas`) volta. Siga `referencias/mineracao.md` > Busca funda.

Siga `referencias/rotas.md`. Não acione o 19 na mineração. Antes da recomendação confira os quatro eixos de saturação com `referencias/oportunidades.md`. Na seleção entre modelagens aplique o contraponto sem mudar a tabela.


No raio-X incorpore a leitura do `analista-de-copy-vencedora` conforme `referencias/copy.md` §1. Antes da escolha, inclua mecanismo e cena proposta em cada uma das dez fichas. Preserve os seis pilares e a tabela.


Em referencias/whatsapp.md consulte a regra por canal antes da pesquisa. Para WhatsApp direto acrescente api uma única vez no final de cada busca na Biblioteca, por exemplo `moldes por apenas api`. Verifique o destino. Para página omita o sufixo. Para comparar, separe os lotes. Os preços BR/MX abaixo são exemplos locais, não limites globais.


# Minerador de oferta (versão da agência)

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 2 (Mineração) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

Implementação única da mineração da agência. `/minerar`, `/minerador-de-oferta`, o agente `minerador` e a fase 1 do `/nova-oferta` chegam todos aqui: **uma coleta compartilhada em rodadas, uma lista por canal e uma escolha**. Não rodar as buscas duas vezes.

O que esta skill faz:
1. Minerar ofertas da faixa pedida que estão rodando agora na Biblioteca de Anúncios da Meta.
2. Procurar sinais de procura e de escala fora da Biblioteca (TikTok, Shorts, Reels, comentários, buscas).
3. Separar cada oferta por produto, validar, ranquear e parar pro operador escolher **a oferta original** (mínimo de dez por canal).
4. Gravar o cartão da referência escolhida (`ofertas/<id>/01-referencia/referencia.md`) com fontes, destino e evidências.

O que vem depois da escolha **não é desta skill**: o raio-X e as 10 modelagens são do `analista-de-oferta` + `gerador-de-ideias` (`referencias/arquiteto-de-modelagem.md`), a pesquisa de público é do `gps-da-oferta`, a escada e os preços confirmados são da ficha do `estrategista-de-oferta`. (A versão antiga desta skill fazia raio-X, público, modelagem vertical/horizontal e oferta sugerida aqui dentro; isso foi unificado com a agência pra não haver dois métodos.)

A faixa de ticket de cada mineração vem do formulário ou do que o operador disser (baixo, médio, alto ou qualquer um). Nunca puxar pra uma faixa que ele não pediu.

## Arquivos de apoio (ler na etapa indicada)

| Arquivo | Quando ler |
|---|---|
| `references/palavras-chave.md` | Etapa 2, plano de busca |
| `references/sinais-e-pontuacao.md` | Etapas 3 a 5, mineração, orgânico, nota |
| `references/links-biblioteca.md` | Etapa 3, antes de citar qualquer anunciante |
| `references/formatos-de-saida.md` | Antes de salvar a mineração e o cartão da referência |
| `referencias/escrita-humanizada.md` (raiz do repositório) | Antes de escrever nomes, resumos e os rankings |

Filtro de concepção (seção logo abaixo): reler nas etapas 3 e 5.

---

## Consulta por tarefa

Use os arquivos em relação à pasta desta skill. Os caminhos iniciados por referencias/ apontam para a raiz do projeto. Preserve os contratos da tarefa, leia só as seções aplicáveis.

- `references/etapa-concepcao.md` · Filtro de concepção (low ticket)
- `references/etapa-formulario.md` · Etapa 1: formulário de mineração
- `references/etapa-pesquisa.md` · Etapa 0: preparação (silenciosa, antes da busca), Etapa 2: plano de busca, Etapa 3: mineração na Biblioteca de Anúncios, Etapa 4: sinais fora da Biblioteca
- `references/etapa-ranking.md` · Etapa 5: validação, ranking e parada da escolha, Etapa 6: cartão da referência escolhida, Mensagem final no chat, Regras fixas (toda etapa), Checklist final (rodar antes de entregar)
