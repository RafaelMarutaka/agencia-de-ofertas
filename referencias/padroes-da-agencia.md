# Padrões da agência

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior.


Este arquivo existe pra que qualquer conta, com memória vazia, tome as mesmas decisões que o operador espera. Ele separa três tipos de coisa:

| Tipo | Onde fica | Quem pode mudar | Como muda |
|---|---|---|---|
| **Regra geral da agência** | `CLAUDE.md` (regras numeradas) e as referências citadas lá | só o operador, pra todas as ofertas | skill `/aprender` → edita a fonte da regra e registra em `referencias/registro-de-regras.md` |
| **Preferência padrão** (abaixo, seção A) | este arquivo | a ficha de uma oferta pode trocar só pra ela | `python ferramentas/oferta.py decisao <id> ...` (fica só na pasta da oferta) |
| **Decisão de uma oferta** | `ofertas/<id>/oferta.json` > decisões da oferta, e a ficha | vale só naquela oferta | `oferta.py decisao` |

Ordem de prioridade quando duas coisas conflitam: pedido do operador na conversa → decisão registrada na oferta (`OFERTA.md` > "Decisões desta oferta") → ficha aprovada → preferências padrão (este arquivo) → regras e instruções das skills de produção → padrões gerais do método. As regras gerais do `CLAUDE.md` (nunca inventar, somente rascunhos solicitados na Meta e publicação apenas por ordem explícita, confirmação antes de cobrança real, créditos, humanização) não são sobrescritas por oferta nenhuma.

## A. Preferências padrão (uma oferta pode trocar)

### Criativos
- **Duração:** decidida pela skill de criativo conforme a copy e o criativo, até 3 minutos. Só fixa duração se o operador pedir. Regras de duração, voz, legenda e edição ficam nas skills de produção (`producao-de-criativos`, `producao-de-criativos-latam`), não aqui.
- **Botão e preço:** botão "Saiba mais" (PT) / "Más información" (ES) e sem falar o valor no vídeo, a não ser que a ficha diga outra coisa.
- **Imagens:** mockups saem sempre da capa e das amostras reais que o operador mandou (o produto é ele quem produz). Imagens da página e mockups: ChatGPT no navegador logado do operador (`privado/config.json > operador.navegador_logado`). Imagens complementares de criativo seguem a ordem da skill de produção (`producao-de-criativos*`: Codex CLI e, se falhar, ChatGPT no navegador logado). Sempre mostrar antes quantas imagens serão geradas.
- **Vídeo de IA pago (Higgsfield, Google Flow):** 720p, cenas de até 15 s, modelo potente tipo Seedance só pra UGC, estimativa de créditos antes (regra geral 7).

### Checkout
- A plataforma de checkout é a que o operador configurou em `privado/config.json > checkout` (Hotmart, Kiwify, Eduzz, Wiapy ou outra). A ficha confirma por mercado.
- Garantia: a página e o checkout mostram o mesmo número de dias; a ficha decide.

### Números que a ficha precisa definir
- Preço, CPA máximo e valor de cada bônus pro "De": não há padrão fixo. O estrategista calcula pela margem da oferta e pergunta ao operador; não converta valores entre moedas por conta própria.

### Página
- Gerada pela skill `pagina-de-vendas`. Ponto de partida: dois planos (Básico e Completo com 3 bônus), pop-up de desconto ao clicar no Básico, garantia, mockup do produto, prévias reais do material. Estilo e cores por nicho (tabela da skill) e modelos em `referencias/modelos-de-pagina.md`. Em high ticket, a ficha decide se a página é TSL longa ou VSL.

### Mineração
- A faixa de ticket vem do pedido (baixo, médio, alto ou qualquer um). Marca grande e app de assinatura de software ficam fora.
- Ofertas novas primeiro: olhar sempre a lista dos anúncios mais recentes, além das consolidadas.
- Nichos que o operador já roda entram como "vizinhos" quando ele pedir, não como sugestão repetida.

### Modelagem
- MVP: entregar rápido uma versão boa o bastante pra testar; não lapidar antes do teste. Nem toda oferta escalada valida na mão de outra pessoa.
- Modelar a estrutura, nunca copiar o material (regra geral 6).

### Tráfego
- Critérios em `referencias/trafego.md` (fonte única: teste 1-1-1, leitura no 3º dia, ROAS e CPA, escala).

## B. Aprendizados (evidência das suas ofertas, não regra)
Quando uma oferta sua mostrar algo que vale repetir, registre aqui com a oferta de origem e a evidência (skill `/aprender` ou `aprendizado.py registrar --tipo aprendizado`). Use como ponto de partida e diga de onde veio. Não aplique como regra numa oferta nova sem motivo.
- Exemplos de formato: "criativo em formato de quiz funcionou na oferta X (CTR Y, período Z)"; "duplicar conjunto igual inflou o CPM na oferta W".

## C. O que ficou desatualizado (não usar)
Quando um padrão for substituído, anote aqui o antigo e o que entrou no lugar, pra nenhum agente voltar a usar o velho.
