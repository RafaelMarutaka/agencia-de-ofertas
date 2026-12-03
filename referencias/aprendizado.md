# Aprender com as nossas ofertas (fonte única)

Usado por: `gestor-de-trafego` (dono do histórico e da leitura), `gps-da-oferta`, `criativos`, `copywriter-pagina` (TSL e roteiro de VSL), `construtor-de-pagina`, `cadastro-de-produto`, `montador-x1`, `revisor`, `pesquisador-de-mercado`, `ceo`. Ferramentas: `ferramentas/aprendizado.py`, `ferramentas/trafego.py`, `ferramentas/gps_contagem.py`. Entrada em linguagem comum: skill `/aprendizado`.

O objetivo é abrir qualquer oferta, meses depois, e entender:
- o que fizemos e por que fazia sentido naquele momento;
- que versão o público recebeu;
- o que aconteceu e que decisão tomamos;
- o que vale reaproveitar.

Isso vale com teste A/B ou sem ele, com mudança manual do Rafael e com erro operacional.

## 1. Um histórico por oferta
- Fica em `ofertas/<id>/14-aprendizado/historico.jsonl`, uma linha por registro.
- **Só acrescenta.** Nada é apagado nem reescrito. Correção, verificação e nova leitura entram como registros novos que apontam pro antigo (`ref`).
- O legível é gerado em `14-aprendizado/APRENDIZADO.md`, com âncora por registro (`#a-0007`). O resumo entra no `OFERTA.md` (seção "Aprendizado") e no escritório.
- Cada registro leva canal (`x1` | `direct`) e destino (`x1` | `tsl` | `vsl`). X1 e Direct da mesma oferta ficam no mesmo histórico.
- Fica fora do git público, como toda oferta real. Vai junto no `oferta.py exportar` e no repositório privado de ofertas (`referencias/portabilidade.md`).

| Tipo | Quando | Campos que importam |
|---|---|---|
| `componente` | uma versão entrou no ar: flow, página TSL, VSL, checkout, planos, criativo, copy | chave, versão, desde/até, elementos (primeira tela, onde está a amostra, para onde vai cada botão, tempos da VSL, tipo de flow) |
| `veiculacao` | um anúncio passou a levar a um destino | anúncio e id da Meta, arquivo, copy, destino e versão; no vídeo: primeiro frame, primeira frase, segundo da primeira demonstração, promessa, CTA |
| `mudanca` | "troquei o gancho", "mudei a primeira mensagem do México" | o que mudou, por quê, o que ficou comparável, origem (rafael/agência) |
| `erro` | "o checkout do Premium abria o Básico" | sintoma, causa (confirmada ou investigando), correção, verificação depois, como reconhecer se voltar, condições |
| `leitura` | o resultado de um período (gerado por `trafego.py --registrar`) | indicadores por item, tipo de leitura, gargalos, cobertura, o que estava no ar |
| `decisao` | o que decidimos a partir de uma leitura | decisão, motivo, limitações da época |
| `releitura` | um dado novo muda a leitura antiga (atribuição resolvida, OXXO confirmado) | nova leitura datada e **por que a original parecia razoável** |
| `aprendizado` | algo que vale repetir | o que reaproveitar e em que contexto valeu |
| `teste` | hipótese a testar (quando houver teste) | hipótese, o que observar, esforço e verba |
| `limitacao` | o que não dá pra saber ainda | o que falta e por quê |
| `rodada` | começo de uma rodada nova | marca o "desde a última rodada" |

Ao registrar, a ferramenta guarda sozinha:
- o que estava no ar naquela data;
- as outras mudanças do mesmo período (se o gancho, a página e o preço mudaram juntos, isso aparece);
- se algo parecido já deu errado antes.

## 2. Separar os tipos de leitura
O mesmo "foi pior" pede decisões diferentes. Toda leitura de item recebe um tipo:

| Tipo | Exemplo | Decisão típica |
|---|---|---|
| desempenho | custo por comprador pior, com volume | manter, pausar, retestar ou escalar (`referencias/trafego.md`) |
| pouca-verba | gastou pouco ou teve pouco volume | seguir rodando; nada concluído |
| pagamento-pendente | OXXO ainda dentro da janela | esperar a janela antes de julgar |
| erro-operacional | botão do Premium abre o checkout do Básico | corrigir e conferir no celular; não é teste de copy |
| medicao | venda sem vínculo com o anúncio, etiqueta de pago que não marca | corrigir a medição antes de culpar o criativo |
| inconclusivo | o resto | registrar e seguir |

- **Registro inconclusivo fica.** Pouca verba, pagamento pendente e erro não viram "o criativo é ruim".
- **Atribuição resolvida depois:** `releitura` com a data e o motivo pelo qual a decisão original parecia razoável. A leitura e a decisão antigas continuam no histórico.

## 3. Unidades e indicadores
- Compare sempre o mesmo mercado, a mesma moeda, o mesmo período e a mesma janela de confirmação.
- Unidade de entrada: **conversa** no X1, **visita** no Direct. Diga sempre a definição:
  - conversa iniciada da Meta ou contato identificado na Leona;
  - sessão ou visitante único (e a fonte).

| Indicador | X1 | Direct (TSL ou VSL) |
|---|---|---|
| Custo de entrada | gasto ÷ conversas | gasto ÷ visitas |
| Conversão em comprador | compradores únicos atribuídos ÷ conversas | compradores únicos atribuídos ÷ visitas |
| Custo por comprador | gasto ÷ compradores únicos atribuídos | igual |
| Receita por 100 entradas | receita recebida e vinculada ÷ conversas × 100 | ÷ visitas × 100 |
| Margem de contribuição por 100 entradas | margem do grupo ÷ conversas × 100 | ÷ visitas × 100 |

**Margem do grupo:**
- A conta: receita efetivamente recebida − taxas − reembolsos − mídia − custos variáveis conhecidos (custo por venda da ficha e outros).
- Receita que já veio líquida não perde taxa de novo (`ja_liquida`).
- Bumps e upsells vinculados entram na receita sem contar o comprador duas vezes. Por isso existe `compradores_unicos`; sem ele, a ferramenta avisa que usou vendas.
- O relatório lista o que falta: custo ausente, denominador zero, pagamento pendente, receita de origem desconhecida.

**X1 contra Direct:**
- Compare só por **custo por comprador** e **margem após mídia por comprador atribuído**, sempre com volume e cobertura de atribuição (`aprendizado.py comparar`).
- "Por 100 conversas" e "por 100 visitas" medem etapas diferentes da jornada. Servem só pra diagnosticar cada canal.

**Fontes:**
- Reconcilie Meta, Utmify, Leona, player e checkout. Divergência aparece, nunca some.
- Pagamento confirmado sem anúncio identificado (`vendas_sem_anuncio`) entra no total da oferta e nunca é distribuído entre criativos.

## 4. O percurso de cada canal
Registre o percurso observado (`percursos` na leitura). Cada compra conta uma vez, mesmo quando o caminho foge do padrão:
- quem foi ao checkout sem dar play;
- quem começou no WhatsApp e pagou por link de checkout.

### X1 (anúncio → conversa → etapas do flow → pagamento confirmado)
- **Etapas reais de cada flow**, pela etiqueta da Leona. O tipo do flow (`paga_antes`, `envia_antes`, `previa`) fica no componente `flow`.
- **Três coisas separadas:**
  - instrução de pagamento enviada;
  - material recebido (envia antes, prévia);
  - confirmação financeira.
- **OXXO:** respeite a janela de confirmação (`janela_confirmacao_h`). Pendente dentro da janela não é perda.
- **Contribuição variável:** registre o valor efetivamente recebido, não a faixa escolhida.

### Direct com TSL (anúncio → página em texto → checkout → pagamento confirmado)
- A página no ar é um `componente` com a primeira tela, onde está a demonstração/amostra, os planos e para onde vai cada botão.
- O anúncio liga à versão da página pela `veiculacao`.
- **Etapas observáveis**, cada uma com o seu denominador:
  - visita;
  - exposição à seção (quando medida);
  - clique no CTA, por botão;
  - checkout carregado;
  - pagamento iniciado;
  - compra aprovada.

Três situações que não se confundem:
- **Amostra no fim e pouca gente chega até ela:** hipótese de visibilidade.
- **Muitos clicam no Premium e o checkout abre o Básico:** erro verificável. Corrigir e conferir no celular.
- **Só temos cliques no anúncio:** ainda não sabemos quantos carregaram a página. Ligar a medição antes de culpar a página.

### Direct com VSL (anúncio → página com vídeo → player e página → checkout → pagamento confirmado)
- A VSL publicada é um `componente` com os tempos de abertura, primeira demonstração, oferta, preço e CTA, além do que aparece e do que é dito na abertura. Os tempos vêm do roteiro e do arquivo.
- Use só os eventos que o player der: carregamento, play, alcance por trecho.
- **Diga o denominador de cada leitura.** "Quantos visitantes deram play" (÷ visitas) é outra pergunta que "quantos dos que deram play chegaram à demonstração" (÷ plays).
- Conte as compras de quem não deu play quando houver o vínculo.
- **Queda na curva é um trecho a investigar.** Antes de recomendar edição, confira o que aparece e o que é dito ali, a promessa do anúncio e o histórico de edições (`aprendizado.py vsl`).

### Linguagem e objeções no Direct e no X1
- Fontes:
  - X1: conversas da Leona;
  - Direct: perguntas pré-venda, avaliações e feedback de suporte ou pós-compra já autorizados.
- O GPS registra em `04-gps/objecoes.jsonl`, uma linha por trecho:
  - a conversa vai pseudonimizada;
  - a frase vai resumida;
  - **nada de nome, telefone, e-mail, comprovante ou conversa bruta**.
- **Contagem** (`gps_contagem.py --objecoes` ou `aprendizado.py objecoes`):
  - cada objeção conta uma vez por conversa;
  - os grupos são "pagou", "sem pagamento confirmado na janela" e "desconhecido" (sem vínculo com o pagamento), com o tamanho de cada um;
  - uma dúvida frequente também entre compradores pode pedir explicação mais clara, mesmo sem ser a causa da perda.
- **Abandono de página, saída do player e abandono de checkout não dizem o que a pessoa pensou.** Registre como hipótese (`tipo: hipotese`), separada da objeção expressa.

## 5. Do anúncio ao que acontece depois do clique
- Cada criativo veiculado tem uma `veiculacao`: arquivo, copy, anúncio, destino e versão da oferta.
- Arquivo reutilizado em dois destinos vira duas combinações. Cada uma é lida separada.
- Nos vídeos acessíveis, anote o primeiro frame, a primeira frase, o segundo da primeira demonstração, a promessa e o CTA.

Perguntas que isso responde:
- **X1:** que aberturas trouxeram conversa barata e pouco comprador? O anúncio prometia prévia e o flow começava pedindo pagamento? (`aprendizado.py explicar <oferta> --anuncio A1-G1`)
- **TSL:** qual anúncio prometia mostrar o produto por dentro e pra que versão de página ia? A amostra estava visível no celular? O checkout batia com o plano anunciado? (`no-ar --data`)
- **VSL:** a abertura do anúncio e a da VSL seguiam a mesma ideia? Em que minuto aparecia a demonstração prometida e quanto do público observável chegou lá? (`vsl`)

Mais regras:
- Pra resolver um problema de edição, consulte a inteligência de edição: `pesquisa.py buscar "<problema>" --area edicao`.
- Quando o resultado for bom, registre `aprendizado` com **o que reaproveitar e em que contexto valeu**.

## 6. Transferir entre canais (`aprendizado.py transferir`)
O que muda entre X1 e Direct antes de levar um aprendizado:
- **Entrada:** conversa no X1, visita no Direct.
- **Prova:** no X1 é prévia ou envio na conversa. No Direct a amostra precisa estar visível no celular ou na VSL.
- **Objeção:** no X1 vem escrita na conversa. No Direct quase sempre só vemos a etapa, que é hipótese.
- **Pagamento:** no X1 são instrução, comprovante e confirmação (OXXO demora). No Direct são checkout carregado, pagamento iniciado e aprovado.
- **Preço:** contribuição variável e negociação só no X1. No Direct, planos e checkouts fixos por botão.

Ao testar no outro canal, registre `--origem-aprendizado <oferta>#A-xxxx`, pra saber depois de onde veio.

## 7. Próximos passos (`aprendizado.py proximos`, CEO)
No máximo três, nesta ordem de prioridade:
1. Corrigir um erro confirmado ou uma medição quebrada (sem isso, qualquer conclusão sobre gancho, página ou preço é chute).
2. Verificar uma correção ou recuperar a informação que falta pra confirmar uma causa.
3. Investigar um gargalo observado com o denominador certo (trecho da VSL, seção pouco vista).
4. Repetir o que funcionou, no contexto em que funcionou.
5. Testar uma hipótese registrada.

Cada recomendação traz:
- oferta e canal;
- evidência própria com link pro registro;
- ação e o que observar depois;
- esforço ou verba quando há base.

O CEO soma uma referência externa (`pesquisa.py buscar`) quando ela ajuda a investigar a dúvida. Ela é hipótese, não regra. Não force teste A/B: às vezes a resposta é corrigir.

## 8. Repetir um erro (`aprendizado.py checar`)
Antes de uma rodada nova, quem vai mudar algo roda `checar <oferta> "<o que vai fazer>"`. O `registrar` de mudança, teste ou rodada já faz isso sozinho. A resposta mostra:
- em qual oferta aconteceu e quando;
- a causa e como resolvemos;
- cada condição registrada comparada com a oferta de hoje ("vale de novo", "hoje é ..." ou "não sei hoje").

Erro de outro canal não entra.

## 9. Exemplos e dado fictício
- `ofertas/_exemplo-x1-mx/` e `ofertas/_exemplo-direct-br/` são **exemplos identificados**, com dados fictícios. Servem pra validar o fluxo e ensinar o formato.
- Ficam fora de `buscar`, `checar`, `transferir` e `proximos` entre ofertas, a menos que se peça `--exemplos`.
- Nunca sustentam conclusão comercial nem se misturam com oferta real.
