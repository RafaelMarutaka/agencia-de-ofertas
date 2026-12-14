# Decisões por etapa

O chat principal aciona só a seção da tarefa atual. Guarde campos na ficha, no plano e no histórico privados já existentes. Não abra outra aprovação nem exija dados de vendas de uma oferta nova. Quando faltar evidência, marque a hipótese e continue o trabalho local.

## Descoberta

Antes de recomendar, procure no histórico autorizado da operação decisões comparáveis por tarefa, país, canal e ticket. Cite oferta, versão, resultado, janela e diferença de contexto. Inclua tentativas que falharam. Sem histórico, comece pela pesquisa pública.

Na mineração, agrupe referências pelo que o comprador faz para resolver o problema. Registre padrão recorrente, fonte independente e hipótese alternativa. Separe duração dos anúncios de vendas confirmadas. Na expansão, valide termos locais, unidade, medidas, entrega e pagamento além da tradução. Confira por exemplo a escala e o papel de impressão em cada mercado de moldes.

Nas dez ideias, oculte o nome e verifique se ainda é possível reconhecer o produto, a tarefa e a diferença. Substitua duplicatas antes de mostrar as dez opções no formato existente. Para o nome use FHC (fácil de repetir, apelo atual, curiosidade coerente). A coluna Produto mantém o entregável concreto. Separe promessa, mecanismo e formato de acesso. App é um formato.

## Ficha e revisão

Registre na ficha a crença central (One Belief), qual alternativa o público usa, qual ação demonstra a diferença e o limite da prova. Passe uma cena verificável do anúncio para a página ou conversa e para a primeira tarefa do produto. Uma calculadora mostra o custo por unidade, sem garantir lucro. O revisor compara as três entregas e sinaliza divergências antes da montagem.

Na simulação, acrescente a cada perspectiva o atrito de aparelho, acesso ou conhecimento e o possível motivo de reembolso, quando houver indícios. Após as vendas contraste com dúvidas e devoluções agregadas. Mantenha previsões separadas dos fatos.

## Plano de teste

No plano registre ID, controle, variante, hipótese, única mudança, público, país, moeda, versão, denominador, métrica principal, ganho mínimo relevante, proteção contra reembolso, janela de compensação e teto autorizado de perda e gasto. O financeiro deriva o CPA limite da contribuição do pedido antes de mídia e da margem desejada, sem antecipar upsell. Sem limite aprovado, entregue a proposta sem gasto. Recomende interromper ao atingir o limite, sem alterar a conta. Reteste sinal promissor só com causa plausível, correção isolada, novo limite e vínculo ao teste anterior.

Compare pessoas elegíveis desde a entrada, com alocação aleatória estável quando viável. Fixe a janela antes de observar o resultado. Com volume insuficiente, custos desconhecidos ou atribuição capaz de inverter a decisão, preserve o controle e registre a incerteza. Escolha apenas o contraste que responde à perda observada.

- X1. Se o anúncio identifica a tarefa, entregue logo a amostra certa. Para origem genérica compare amostra imediata com uma pergunta que muda a amostra, mantendo preço e acesso à outra opção. Conte inclusive o silêncio. Compare margem por conversa, pagamento e minutos humanos.
- Página. Compare destino direto com quiz opcional que muda a demonstração. Permita pular e indique o que é gratuito. Conte desde antes da pergunta. Teste mini-VSL separadamente se a tarefa exigir explicação visual. Em outra rodada, compare a garantia real após a demonstração ou junto dos planos, com condições idênticas. Sem webinar ou chamada de upgrade no Básico.
- Vídeo. Para o teste de abertura, registre na matriz controle, ID da cena, ID da fala e ID do corpo. Faça três hooks em vídeo com um body fixo. Primeiro varie só a ação visual. Depois fixe a cena e altere só a fala. Compare retenção, compras por mil impressões e margem. Preserve os demais testes da referência de variações.

## Diagnóstico

Aplique a coleta integral antes do cálculo. Relacione Meta, UTMify, Leona quando aplicável e financeiro por chaves verificadas. Separe coortes por país, moeda, canal, fuso e janela de entrada. No X1 registre conversa iniciada, amostra entregue, pedido, pagamento e acesso. Separe silêncio, fila humana e erro de automação. Em página verifique clique, carregamento, play se houver, checkout, pagamento e acesso. Investigue falha técnica e compensação antes de culpar a oferta. Entregue fato, causa possível, próxima verificação e decisão.

Para comparar, monte um JSON privado por coorte em 13-resultados/analises e rode `python ferramentas/coorte.py CAMINHO`. Use o mesmo intervalo de entrada e anexe as mudanças desses pedidos até o corte, inclusive pagamentos tardios. Exemplo fictício de formato

```json
{"pais":"BR","moeda":"BRL","canal":"X1","janela":"01/05/2026 America/Sao_Paulo","corte":"2026-05-05T00:00:00-03:00","grupos":{"A":{"entradas":10,"alcance":100,"midia":300,"atendimento":50,"outros":50}},"pedidos":[{"id":"p1","grupo":"A","atualizado":"2026-05-02T10:00:00-03:00","estado":"pago","recebido":1000,"estornos":200}]}
```

Valores inteiros na menor unidade da moeda, inclusive na saída. Outros inclui taxas e entrega, sem duplicar descontos. Informe zero só quando verificado. Entradas únicas incluem abandonos. Alcance único da janela é opcional. Use ID opaco único por pedido e provedor, sem dados pessoais. Cada versão consolida todos os itens e valores cumulativos do pedido. Estados pago (inclusive após estorno), pendente ou recusado. Grupo nulo se vínculo incerto. A última versão até o corte prevalece. Pagos conta pedidos aprovados brutos, inclusive depois de devolução. Para CPA de compradores deduplique pessoas separadamente. Mostre sem_origem à parte. Só calcule margem final com custos e compensação completos.

CPMR aqui é gasto por mil pessoas alcançadas. Compare com frequência, CPM, retenção, CPA e margem em janelas equivalentes. Custo de alcance maior sozinho não prova saturação. Salve o resultado e o que invalida a hipótese em 14-aprendizado conforme referencias/aprendizado.md.

## Produto e pós-venda

No prompt do webapp defina uma primeira tarefa útil, alvo de até 60 segundos quando viável, e a ação concreta de retorno no dia seguinte. Preserve inventário completo, progresso e lembretes opcionais. Meça ativação, tarefas repetidas em dias diferentes, desistência dos lembretes e suporte, sem ativar telemetria externa por padrão. Após uso ofereça uma pergunta dispensável sobre a próxima necessidade, sem condicionar o acesso.

Antes de propor contato, reconcilie o estado. Pago sai da recuperação. Acesso falhou segue para suporte. Reembolso ou disputa suspende abordagem. Só após uso e com permissão, analise recência da última compra válida, frequência de pedidos distintos e valor líquido por cliente (RFM), por moeda e janela, em dados privados. Sem vínculo confiável, não segmente. Se a ficha e o provedor autorizarem, ofereça upgrade opcional pela diferença positiva entre o preço aprovado do plano superior e o crédito elegível efetivamente pago na mesma moeda. Exiba o cálculo e peça confirmação antes de cobrança. Sem adicional quando a ficha proíbe. Compare margem entre todos os elegíveis, inclusive recusas, contra controle. Nenhuma mensagem automática.

## Guias da etapa

Estes são testes possíveis, não uma lista obrigatória. Use apenas a seção do problema observado. Os números 01 a 100 identificam aplicações locais e # identifica o episódio de Segredos da Escala que motivou a investigação. São adaptações, sem garantia de desempenho. A ficha e os limites do operador prevalecem.

- Mineração, GPS e expansão → `referencias/estrategias/mercado.md`.
- Modelagem, promessa e copy → `referencias/estrategias/oferta.md`.
- Vídeos, variações e VSL → `referencias/estrategias/criativos.md`.
- Quiz, página, checkout, X1 e recuperação → `referencias/estrategias/conversao.md`.
- Medição, escala, webapp, recompra, revisão e prioridade → `referencias/estrategias/resultado.md`.

## Matriz de decisão local

Quando houver dados apropriados, use `python ferramentas/diagnostico.py CAMINHO` com um JSON local por cenário. Guarde apenas agregados ou estados anônimos na pasta privada. O script não consulta plataformas. Confira primeiro os dados financeiros e as janelas por referencias/analise-integral.md. Demonstrações fictícias

```json
{"tipo":"cro","etapas":[1000,400,360,18]}
```

Ordem documentada no relatório, por exemplo entradas, fim do quiz, play e aprovação. Cada pessoa conta uma vez por etapa e só use eventos aninhados. Ignore caminhos opcionais separados. As taxas são frações. Ausência de dado pede null. O denominador inicial inclui abandonos.

```json
{"tipo":"monetizacao","comparaveis":true,"controle":{"elegiveis":100,"recebido":8000,"estornos":0,"custos":0},"variante":{"elegiveis":100,"recebido":9600,"estornos":0,"custos":2000}}
```

Apenas grupos com mesma moeda, prazo e critério de inclusão. Informe a menor unidade monetária. Some mídia, taxas, entrega e atendimento uma vez. Inclua recusas no total de elegíveis. O incremento é a diferença das margens por elegível, sem inferência automática de causalidade.

```json
{"tipo":"recuperacao","estado":"pendente","conciliado":true,"consentimento":true,"janela":true,"desistiu":false,"duplicado":false}
```

Estados normalizados pelo responsável financeiro. Disputa, reembolso e estornado seguem ao suporte. Pago com acesso confirmado (`acesso` verdadeiro) encerra, pago sem acesso segue ao suporte. Abandono, recusado, pendente e expirado exigem conciliação confiável e todas as permissões comerciais antes de qualquer rascunho. Pendência aguarda baixa, expiração exige verificar validade. Outros estados exigem conferência. Toda saída mantém enviar falso. Nunca solicite novo pagamento por atraso na baixa. Não trate uma simulação como autorização.
