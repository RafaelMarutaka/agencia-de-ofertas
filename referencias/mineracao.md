# Mineração de ofertas por canal

Use os filtros escolhidos no briefing. Se houver link ou material já escolhido pelo operador, siga direto para o raio-X. Esta rotina é para descobrir referências.

| Canal | Mínimo de ofertas | Ativos por oferta | Tempo mínimo |
| --- | --- | --- | --- |
| WhatsApp X1 | 10 | 5 | 3 dias |
| TSL | 10 | 10 | 3 dias |
| VSL | 10 | 10 | 3 dias |

Dois canais pedem pelo menos 20 linhas, três pedem 30. Excedente de um canal não cobre falta em outro. Preserve metas maiores. O mínimo vale para qualquer ticket. A idade é a diferença entre a data da coleta e o início do anúncio mais antigo ainda ativo do mesmo produto, país e canal. Não conte a data de início como um dia inteiro. Informe que a Biblioteca não comprova veiculação ininterrupta.

## Buscar até completar

1. Registre os canais pedidos antes da primeira consulta. Com ID use `python ferramentas/oferta.py fase <id> referencia em_andamento --agente minerador --canais-mineracao x1 tsl vsl` com apenas as opções selecionadas. O registro da espera pela escolha confere a lista contra esse briefing. Leia `.claude/skills/minerador-de-oferta/references/palavras-chave.md`. Gere sugestões com `python ferramentas/mineracao.py buscas pt "costura" x1 tsl vsl`. Para espanhol use `es`, para médio ou alto ticket acrescente `--faixa mid-high`. O comando sugere termos. O 01 executa as consultas reais na Biblioteca.
2. Comece com formatos distintos, por exemplo PDF, apostila, guia visual, kit PDF, moldes, material digital, para imprimir. Em espanhol, use também patrones, plantillas, guía e “para imprimir”. Respeite formato, nicho e idioma do pedido. Cruze com dor, tarefa, termos de acesso, preço local e domínios da matriz. Em pesquisa aberta, varie também o nicho. Para X1 use `api` uma vez no fim. Para TSL e VSL compartilhe as consultas de página sem `api`.
3. Pagine os resultados ativos, abra a Biblioteca de cada anunciante e confira os IDs de cada produto. Elimine repetições por ID da Biblioteca. Agrupe URLs de rastreamento e páginas espelho. Registre uma chave estável para o produto, sem sufixos por criativo ou país. Não some canais, países, produtos irmãos ou páginas espelho. Só conte o mesmo produto em outro canal se tiver anúncios e percurso próprios. Mantenha uma aba de resultados e reutilize uma de inspeção.
4. O 32 verifica saturação e o 18 confronta os dados com as fontes. O CEO compara a seleção original com os canais do arquivo. Retire descartes comerciais antes da conferência. Continue nos canais com déficit, inclusive em 9/10. Pagine, varie formatos, países autorizados, termos locais e anunciantes ainda não investigados. Não repita consultas esgotadas. Salve progresso a cada rodada e retome de onde parou.
5. Falha de uma fonte pede outra via disponível. Se o acesso estiver bloqueado ou todas as combinações pertinentes e páginas disponíveis se esgotarem, entregue somente **parcial**, com faltantes por canal, motivo, termos tentados e próximo ponto de retomada. Não reduza os filtros, não invente dados e não gaste créditos sem autorização.

## Qual é o canal?

Verifique o destino real em visita nova. Desconsidere o formato do anúncio, o domínio, o tipo de player e a palavra “vídeo” para classificar. Não compre, não preencha dados e não envie mensagem.

- **X1.** O anúncio abre o WhatsApp direto. Confira o link final ou o botão nativo da Biblioteca. Uma página com botão de atendimento não basta.
- **TSL.** Há argumento de vendas em texto e acesso à compra sem assistir. Role a página antes do play. Um vídeo explicativo no topo, depoimento ou demonstração continua sendo apoio.
- **VSL.** No início, só o vídeo vende. Título, instrução de play e rodapé não são uma carta de vendas. Não há compra disponível, nem ao rolar. Assista até o pitch, registre o segundo da oferta e o da liberação do botão ou checkout. Confirme que depende da reprodução, por exemplo comparando com o player pausado em sessão nova. Um cronômetro que avança sozinho não comprova isso.
- **Pendente.** Página inacessível, botão não observado, vídeo sem pitch confirmado, checkout solto, percurso híbrido ou evidência insuficiente ficam fora das cotas. Guarde a razão para rever.

## Conferência antes de mostrar as opções

Salve os dados privados em `01-referencia/mineracao.json` dentro da oferta. Sem ID, use `ofertas/_mineracao/<data>-<tema>.json`. Exemplo fictício e deliberadamente parcial para testar o limite de entrada.

```json
{
  "data": "2025-12-14",
  "canais": ["x1", "tsl", "vsl"],
  "minimo": 10,
  "buscas": [
    {"pais": "BR", "base": "pdf", "termo": "pdf costura api", "resultados": 5},
    {"pais": "BR", "base": "moldes", "termo": "moldes costura", "resultados": 0}
  ],
  "ofertas": [{
    "chave": "kit-costura-exemplo", "produto": "Kit de costura", "page_id": "100",
    "pais": "BR", "termo": "pdf costura api",
    "ativos": {"101":"2025-12-11", "102":"2025-12-12", "103":null, "104":null, "105":null},
    "destino": {"url":"https://wa.me/00000000000", "direto":true, "evidencia":"Anúncio 101 abriu o WhatsApp."},
    "variacoes": 2, "riscos": []
  }]
}
```

- `ativos` mapeia cada ID ativo confirmado à data de início ou `null` se só a data for desconhecida. Não inclua inativos nem IDs com estado incerto. Não extrapole pelo total da página. Guarde os links de cada anúncio e a fonte de status no relatório. Use `page_id` e IDs como texto. Renove a coleta dos ativos ao retomar em outra data.
- `base` é o termo da matriz usado na busca. Em outros idiomas registre também `traducao` com a expressão localizada usada na consulta. Registre no relatório as consultas adicionais e as que falharam. `resultados` é a quantidade observada na busca, independente da contagem final pela página.
- X1 com botão nativo sem link público do WhatsApp requer `"direto":true, "botao_whatsapp":true`, link da Biblioteca com `?id=` de um ativo em `url` e prova do destino em `evidencia`. Não exponha números privados nem inicie contato.
- TSL com vídeo de apoio usa `"texto_venda":true, "video":true, "compra_inicial":true` dentro de `destino`. VSL exige `"texto_venda":false, "video":true, "compra_inicial":false, "depende_play":true, "pitch_s":185, "liberacao_s":190`. Substitua os exemplos pelos tempos efetivamente observados. Em ambos inclua `url` e `evidencia` com fonte, observações e teste realizado.
- Conte variações reais. Para pontuar prova do conteúdo e sinal externo de procura, informe os links `prova_produto` e `prova_demanda` e descreva o que mostram no relatório. A lista `riscos` contém um motivo por desconto. Siga `references/sinais-e-pontuacao.md` do minerador para a nota de 0 a 10.

Rode `python ferramentas/mineracao.py conferir <arquivo.json>`. Código 0 indica cotas cumpridas, 1 significa parcial, 2 indica arquivo inválido. Revise `excluidas` e `faltam`, confira a origem dos números e mostre as tabelas completas. O programa verifica os registros fornecidos. A inspeção do destino e a confirmação dos anúncios na Biblioteca cabem aos agentes.
