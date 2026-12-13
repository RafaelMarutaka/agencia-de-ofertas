# Jornada do comprador (fonte única)

Dono: `estrategista-de-oferta`, **dentro da etapa em que ele já fecha a ficha**. Comandos: `ferramentas/jornada.py`. Quem só lê o resultado: `cadastro-de-produto` (só o aprovado), `revisor`.

## 1. O que não muda
- O **Arquiteto de Modelagem** (`gerador-de-ideias` + `analista-de-oferta`, `referencias/arquiteto-de-modelagem.md`) continua criando as concepções e os 3 bônus do Completo.
- O **estrategista** continua dono da escada comercial e da ficha.
- A **escolha do operador** e a **ficha aprovada** continuam valendo. Uma modelagem escolhida produz **uma** ficha comercial e **uma** escada comercial.
- Não há segunda rodada de dez ideias, nova lista de bônus nem outra parada de aprovação só pra jornada. Os achados entram na ficha que o operador já aprova; depois da aprovação, viram sugestão pendente.

## 2. Ponto de entrada
A concepção escolhida (`03-modelagens/escolhida.md`): título, promessa, planos, preços sugeridos, os 3 bônus do Completo e qualquer bump ou upsell já definido. Mais a versão atual da ficha, o GPS (`04-gps/gps.md`, `linguagem.jsonl`, `objecoes.jsonl`) e os resultados que o gestor de tráfego já mantém.
```bash
python ferramentas/jornada.py carregar <id>     # traz os itens da escolhida e da ficha, redação preservada; repetir não duplica
python ferramentas/jornada.py item <id> --tipo bonus|bump|upsell|downsell --nome "..." [--planos ...] [--momento ...] [--necessidade ...]
python ferramentas/jornada.py analisar <id>     # = "revise a jornada do comprador"
```
Fora do formato padrão (ofertas antigas), registre os itens com `item`, copiando a redação da ficha.

## 3. Três situações
| Estado atual | O estrategista |
|---|---|
| A modelagem já trouxe planos e bônus | Preserva os itens e a redação. Diz quando cada bônus é usado (`--momento`), que necessidade da promessa cobre (`--necessidade`) e o que cada plano já inclui (a escada é cumulativa: `planos <id> basico completo`). |
| Bump ou upsell em aberto | Usa a jornada pra propor um complemento: quem compraria, em que momento, pra fazer o quê, com qual evidência. Sem ideia convincente, o campo **fica em aberto**. |
| Escada já aprovada | Avalia os itens. Duplicidade ou oportunidade melhor vira **sugestão pontual com o motivo** (`S-xxxxxx`). Só substitui a escolha anterior com o ok do operador (`decidir <id> <S> aprovar`). |

## 4. Como avaliar cada item
- **Bônus:** que tarefa ligada à promessa principal ele facilita, e quando. O Básico precisa cumprir a promessa sozinho.
- **Order bump:** complemento opcional que se entende rápido no checkout. Antes de recomendar, a ferramenta confere se quem escolheu aquele plano **já recebe** o mesmo item (ex.: a lista de compras já está no Completo → não oferecer como bump pra quem escolheu o Completo).
- **Upsell:** que projeto, aplicação ou objetivo aparece depois da compra. **Consulte as ofertas irmãs** (`sugerir <id> --tipo upsell`) antes de sugerir produzir algo novo.
- **Problema do produto:** se o cliente só precisa de algo porque faltou uma instrução essencial, é **melhoria do produto** (pendência pro operador), não bônus nem bump. Marque com `--essencial` o bônus sem o qual o Básico não se sustenta.
- **Força da recomendação**, sempre declarada: `pedido_de_cliente` (pedido ou relato real de quem comprou), `comportamento_de_compra` (o que as vendas mostram, como comprador desta oferta que também comprou a irmã) e `hipotese` (do estrategista).

## 5. Resultados (sem outra análise de vendas)
Usa o histórico de vendas que o gestor de tráfego já importa (`metricas.py importar checkout`, linhas com `item` e `plano`). Se o checkout trouxer exposição (linha `status=exibida` pra quem viu o bump), a ferramenta mostra a adesão entre os compradores elegíveis que viram. Só com pedidos, mostra a contagem, sem chamar de taxa.

## 6. Onde fica a justificativa (retomada)
- `oferta.json > escada`: cada item com estado (aprovado, proposto, aberto, recusado), origem (modelagem, ficha, operador, sugestão), planos, momento, necessidade e a lista de justificativas com evidência e força.
- `05-ficha/jornada.md` (gerado): o que foi escolhido, por quê, a última análise, as sugestões pendentes e as decididas.
- `OFERTA.md` > "Escada comercial e jornada do comprador": o resumo e as sugestões pendentes.
- `jornada.py ver <id>`: tudo isso numa retomada. Rodar `analisar` de novo com os mesmos dados não cria item, sugestão nem ficha nova.

## 7. Depois da decisão
- `decidir <id> <S> aprovar` (com o ok do operador) aplica a mudança na escada e marca checkout e página pra revisar.
- `decidir <id> <S> aplicar`: só antes da ficha aprovada, quando o estrategista incorpora o achado no rascunho que o operador vai aprovar.
- `decidir <id> <S> recusar --motivo "..."`: fica registrado e não volta a ser proposto com os mesmos dados.
- O checkout recebe só `jornada.py para-checkout <id>`: a configuração aprovada, com a lista do que **não** configurar.

Nesta etapa aplique também “Ficha e revisão” de `referencias/decisoes.md`.
