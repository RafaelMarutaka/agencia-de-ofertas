# Padrões da agência (o que antes vivia na memória da conta)

Este arquivo existe pra que uma conta nova, com memória vazia, tome as mesmas decisões que o Rafael espera. Ele separa três tipos de coisa:

| Tipo | Onde fica | Quem pode mudar | Como muda |
|---|---|---|---|
| **Regra geral da agência** | `CLAUDE.md` (regras numeradas) e as referências citadas lá | só o Rafael, pra todas as ofertas | skill `/aprender` → edita a fonte da regra e registra em `referencias/registro-de-regras.md` |
| **Preferência padrão** (abaixo, seção A) | este arquivo | a ficha de uma oferta pode trocar só pra ela | `python ferramentas/oferta.py decisao <id> ...` (fica só na pasta da oferta) |
| **Decisão de uma oferta** | `ofertas/<id>/oferta.json` > decisões da oferta, e a ficha | vale só naquela oferta | `oferta.py decisao` |

Ordem de prioridade quando duas coisas conflitam: pedido do Rafael na conversa → decisão registrada na oferta (`OFERTA.md` > "Decisões desta oferta") → ficha aprovada → preferências padrão (este arquivo) → regras e instruções das skills de produção → padrões gerais do método. As regras gerais do `CLAUDE.md` (nunca inventar, nada criado na Meta pela agência, confirmação antes de cobrança real, créditos, humanização) não são sobrescritas por oferta nenhuma.

## A. Preferências padrão (uma oferta pode trocar)

### Criativos
- **Duração:** decidida pela skill de criativo conforme a copy e o criativo, até 3 minutos. Só fixa duração se o Rafael pedir. (Substituiu o padrão antigo de 45 s em 12/11/2026, porque a regra fixa encurtava filmes longos.) Regras de duração, voz, legenda e edição ficam nas skills de produção (`base-gerador-de-criativos`, `base-gerador-de-criativos-latam`, `filmes-em-codigo`), não aqui.
- **Criativo de X1 (WhatsApp):** não fala o preço e não fala que o material é enviado antes de pagar. Decidido em três ofertas seguidas (Moldes Pets BR, Moldes Pets MX, Cocina Pequeña MX), por isso virou padrão.
- **Criativo de Direct (página):** botão "Saiba mais" (PT) / "Más información" (ES) e sem falar o valor no vídeo, a não ser que a ficha diga outra coisa.
- **Imagens:** imagens de flow (WhatsApp) e mockups da página saem do ChatGPT no navegador logado do operador, sempre a partir da capa e das amostras reais que o Rafael mandou (o produto é ele quem produz) (`privado/config.json > operador.navegador_logado`); o Rafael pediu isso em 22/11/2026, no lugar do Codex. Imagens complementares de criativo seguem a ordem da skill de produção (`base-gerador-de-criativos*`: Codex CLI e, se falhar, ChatGPT no navegador logado). Sempre mostrar antes quantas imagens serão geradas.
- **Vídeo de IA pago (Higgsfield, Google Flow):** 720p, cenas de até 15 s (3 s é pouco), modelo potente tipo Seedance só pra UGC, estimativa de créditos antes (regra geral 8).

### X1 (WhatsApp na Leona)
- **Brasil:** funil "envia antes" com Pix, escada de contribuição ("pague o que sentir no coração" com 3 a 4 valores e âncora "as últimas pessoas mandaram R$X"), IA de objeções, IA validadora de comprovante, mensagem de anti-fraude e cobranças dentro das 24 h. Detalhes em `referencias/leona/padroes.md`.
- **México:** "envia antes" com aporte aberto desde MX$100 (escada 100 / 200 / *300* / 500, com "mucha gente me apoya con $X"), SPEI e OXXO pela integração de pagamento, que confirma sozinha: **não pedir comprovante**. Downsell de quem recusa no começo por volta de metade do valor; upsell fixo depois do pagamento e downsell do upsell uma vez.
- **Persona:** uma atendente com nome próprio (campo `persona_atendente_padrao` do config privado) e áudio de abertura curto apresentando o produto. A ficha pode trocar nome e voz.
- **Ticket:** R$10 no Brasil (faixa usual R$10 a R$19,90) e MX$100 no México. Preço se decide por teste A/B (roteador de flows), não por opinião; vence o braço com mais lucro.

### Checkout
- Brasil: Wiapy (padrão do cadastro). México, LATAM e EUA hispano em Direct: Hotmart (usada no Proteína a tu Alcance e no braço B do Atlas 120 MX). A ficha confirma.
- Garantia: a página e o checkout mostram o mesmo número de dias; a ficha decide (modelos de página do Rafael usam 30; o cadastro padrão era 7).

### Valores que a memória não tinha (a ficha precisa definir)
- CPA máximo e valor de cada bônus pro "De" em MXN ou US$: não há padrão registrado. O estrategista calcula pela margem da oferta e pergunta ao Rafael; não converta os valores do Brasil por conta própria.

### Página (Direct)
- Gerada pela skill `pagina-low-ticket`. Dois planos (Básico barato e Completo com 3 bônus), pop-up de desconto ao clicar no Básico, garantia, faixa de data do dia, mockup do produto, prévias reais do material. Estilo e cores por nicho (tabela da skill) e modelos em `referencias/modelos-de-pagina.md`.

### Mineração
- Produto digital low ticket (PDF, kit, guia, fichas, moldes, app simples). Marca grande, app de assinatura e curso caro ficam fora (a não ser que o Rafael peça médio ou high ticket).
- Ofertas novas primeiro: olhar sempre a lista dos anúncios mais recentes, além das consolidadas.
- Nichos que o Rafael já roda entram como "vizinhos" quando ele pedir, não como sugestão repetida.

### Modelagem
- MVP: entregar rápido uma versão boa o bastante pra testar; não lapidar antes do teste. Nem toda oferta escalada valida na mão de outra pessoa.
- Modelar a estrutura, nunca copiar o material (regra geral 7).

### Tráfego
- Critérios em `referencias/trafego.md` (fonte única: teste 1-1-1, leitura no 3º dia, ROAS e CPA, escala).

## B. Aprendizados (evidência de ofertas passadas, não regra)
Use como ponto de partida e diga de onde veio. Não aplique como regra numa oferta nova sem motivo.
- **Criativo em formato de quiz** (pergunta do nicho, 2 s pra pensar, resposta marcada no material) funcionou nas Fichas de Revisão de Medicina Veterinária.
- **Duplicação horizontal** de conjuntos inflou o CPM (Moldes Pets): preferir criativo novo a duplicar conjunto igual.
- **Vídeo x estático:** diferença grande de CTR entre os dois formatos apareceu nas Artes de Canecas; testar os dois.
- **IA de objeções:** quando a IA falha, a pessoa volta pros botões. Antes, a falha mandava o material e um lead que digitou "Não" recebeu os PDFs. A IA responde a dúvida primeiro e só depois chama pros botões.
- **IA validadora de comprovante:** ler o recebedor nas seções Destino / Para / Recebedor / Favorecido e o pagador nas seções Origem / De / Pagador. Um comprovante válido foi recusado porque a pagadora tinha o mesmo primeiro nome da recebedora.
- **API oficial do WhatsApp:** nenhuma mensagem pode sair mais de 24 h depois da última mensagem do lead; lembretes de 2 ou 15 dias que aparecem nos funis de referência não funcionam.

## C. O que ficou desatualizado (não usar)
- "CA 1 é do México, CA 2 é LATAM + EUA": substituído. Hoje todas as contas rodam qualquer país e oferta, e a conta de cada oferta é escolha do Rafael.
- Modelos de IA `gpt-5.4-mini`, `nano`, `4.1-mini`, `5.2` nos flows: substituídos por `gpt-6-luna` (padrão) e `gpt-6.1-sol` (tarefa complexa, ex.: validador de comprovante) desde 17 e 18/10/2026.
- Duração fixa de 45 s nos criativos: substituída (ver A).
- "Salvar o flow na memória da conta" (`/areas/leona-flow-<nome>.md`): substituído por `ofertas/<id>/09-x1/flow.md` + recurso registrado na oferta (ver `referencias/leona/padroes.md`).
- "O produtor-do-material faz estrutura, amostras, produto final e mockups": substituído em 03/12/2026. O Rafael produz o entregável à mão a partir da ficha; mockups ficam com página e criativos, feitos com o material dele.
- "O gestor-de-campanha monta a campanha pausada na Meta" e "campanha em rascunho até o Rafael dizer publica": substituído em 03/12/2026. A agência entrega o pacote de montagem manual e o Rafael cria a campanha no Gerenciador; o gestor de tráfego só lê e recomenda.
- Template "[TEMPLATE] FUNIL PRINCIPAL" (versão sem gatilhos black): não existe mais na Leona; pra versão normal, duplicar o Principal BR e tirar os gatilhos de honestidade e a âncora.

## D. Decisões exclusivas de ofertas antigas
Ficam fora do repositório público, em `privado/legado/` (ver `referencias/portabilidade.md`): nomes, preços, vozes, CTAs, ids de flows e de pixels de cada oferta que o Rafael já rodou. Só são lidas quando ele pedir aquela oferta. Nunca viram padrão das próximas.
