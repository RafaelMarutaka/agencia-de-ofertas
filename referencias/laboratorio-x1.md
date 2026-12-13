# WhatsApp X1 em ambiente local

## Laboratório de conversas perdidas

O agente 35 usa a coleta única do gestor conforme `referencias/analise-integral.md`. Trabalhe por oferta, anúncio, versão, país, idioma, janela de entrada e prazo de compensação. Compare grupos equivalentes. Diferencie mensagem iniciada de conversa respondida. Reconcilie pagamentos antes de classificar perdas. Se o conector não expuser as mensagens, use somente os eventos disponíveis ou uma exportação autorizada e anonimizada. Não deduza uma objeção por tempo de espera. Sem conteúdo, registre desconhecido.

O agente prepara localmente uma linha por conversa única com ID opaco, última etapa observada, estado e uma dúvida principal identificável. Escolha a última dúvida de compra explícita antes da decisão e aplique o mesmo critério a compradores. Nenhum texto, contato, mídia, comprovante, token ou ID pessoal no arquivo ou relatório. Exemplo sintético:

```json
[{"id":"c01","etapa":"amostra","estado":"perdida","motivo":"impressao"},
 {"id":"c02","etapa":"acesso","estado":"pago","motivo":"impressao"},
 {"id":"c03","etapa":"pagamento","estado":"pendente","motivo":"desconhecido"}]
```

- Etapa permite entrada, amostra, oferta, pedido, pagamento ou acesso. Os totais mostram a última etapa, não conversão sequencial.
- Estado permite pago, perdida (janela madura sem venda e sem outra pendência), pendente, suporte, incerto, falha ou recusa. Classifique primeiro as exceções operacionais e permissões. Sessão aberta, baixa tardia e estorno não entram como perda comercial simples. Conte silêncio maduro com motivo desconhecido.
- Motivo permite preco, confianca, impressao, uso, entrega, pagamento, expectativa, outro ou desconhecido. Não confunda menção com causa.
- Rode `python ferramentas/x1.py laboratorio CAMINHO`. Mostre cobertura, totais e a incidência entre perdidas e entre pagas, incluindo desconhecidos. Não exponha recortes que identifiquem clientes. Uma objeção igualmente frequente entre compradores pode ser apenas uma pergunta habitual.
- Para a principal lacuna indique bloco, material que deveria responder, responsável e teste isolado. Compare pedidos pagos, margem por conversa e repetição da dúvida. Envie ao 22 um caso sintético para testar a regressão, sem acionar clientes.

## Simulador de rotas

O especialista-x1 roda o ensaio antes de entregar um fluxo novo, alterado ou investigado. O agente prepara o arquivo, sem pedir que o operador escreva JSON. Use o desenho local ou, com leitura disponível e escopo confirmado, a versão retornada por `get_flow`. Registre versão e origem. Extraia somente IDs de blocos, tipos, ligações e configurações de saída estritamente necessárias. Preserve tipos e valores de comparação. Substitua valores sensíveis por símbolos consistentes. Se a forma vier diferente, normalize explicitamente ou marque pendente. Salve fora do clone, em `09-whatsapp/testes/<versao>/`.

Leia os tipos e as ações reais com o esquema do conector quando disponível. Monte o **mapa** antes do teste, conferindo cada bloco com o desenho. Marque revisado apenas após verificar a semântica, inclusive efeitos de automações encadeadas. Em `rotas`, associe cada cenário ao par de condição e configuração da saída que a entrada sintética acionaria, independentemente do destino. Não fabrique caminhos para passar. Uma saída única always com configuração vazia é automática. Na dúvida em IA, áudio, integração, espera ou novo turno, deixe sem seleção e registre pendente. Não deduza a saída pela expectativa.

Exemplo mínimo e deliberadamente parcial. Só o cenário de preço passa.

```json
{
  "nodes":[{"id":1,"node_type":"start"},{"id":2,"node_type":"menu"},{"id":3,"node_type":"message"}],
  "connections":[
    {"from_node_id":1,"to_node_id":2,"condition_type":"always","condition_config":{}},
    {"from_node_id":2,"to_node_id":3,"condition_type":"option","condition_config":{"option_index":0}}
  ],
  "mapa":{
    "1":{"revisado":true,"efeitos":["nenhum"]},
    "2":{"revisado":true,"efeitos":["nenhum"],"rotas":{"preco":{"condition_type":"option","condition_config":{"option_index":0}}}},
    "3":{"revisado":true,"efeitos":["enviar"],"resultado":"preco"}
  }
}
```

Use nomes e configurações observados no seu fluxo. Efeitos permitidos são enviar, cobrar, liberar, promover ou nenhum. O resultado marca o desfecho de um ramo terminal. Use os resultados aceitos em `CASOS` de `ferramentas/x1.py`. Exemplo, um cliente já pago só pode chegar a acesso ou suporte. Uma recusa não permite novo envio. Um comprovante sem baixa segue para conferência e não libera acesso.

Rode `python ferramentas/x1.py simular CAMINHO`. O programa percorre 15 cenários, verifica condições e ligações, efeitos declarados, ciclos, pontas soltas e blocos não visitados. Inclui preço direto, áudio, fora de ordem, comprovante duplicado, pagamento tardio, pedido de humano, erro de digitação, pergunta inesperada, compra anterior, cancelamento, falta de baixa, silêncio, recusa, reembolso e acesso com falha. Repita em cada idioma e versão relevante. Use também as grafias e áudios sintéticos como especificação dos testes futuros do classificador real.

Saída 0 indica que as rotas anotadas passaram e todos os nós e ligações foram percorridos. O campo saidas_nao_testadas mostra pares de ID do bloco e posição da saída na lista daquele bloco, a partir de zero. Saída 1 com relatório indica falha ou cobertura pendente. Sem relatório, corrija a entrada. Registre por cenário caminho, primeiro desvio, correção e novo resultado. Para ligações paralelas, confira o índice de saída além do destino. A cobertura de ligações não prova cobertura de todas as combinações de entradas. Não confunda validação estrutural com prova de que a IA reconheceu o texto, a integração liquidou o pedido ou a mensagem chegou. O script não executa o motor da Leona nem usa rede. Mantenha as regras de `referencias/whatsapp.md` e as autorizações independentes.
