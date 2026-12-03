# Leona: padrões dos flows de X1

Usado por: `montador-x1` (montagem), `modelador-de-oferta-x1` (etapa 7), `revisor` (conferência), `estrategista-de-oferta` (escada).
Etapa: **antes de duplicar um template e antes de editar qualquer bloco.** Ids e dados da conta vêm de `privado/config.json > leona` (`python ferramentas/config.py pegar leona...`), nunca de cabeça.

## Regras da conta (valem acima do que o concorrente faz)
- **API oficial do WhatsApp:** só dá pra mandar mensagem até 24 h depois da última mensagem do lead. Toda a fila de cobrança cabe nisso. Padrões em uso: 2 h → 3 h → 4 h → 4 h → 4 h (Brasil, templates) ou ~90 min → 4 h → 12 h (funis simples); México: 35 min → lembretes até ~22 h.
- **Não usar bloco de Notificação** (não envia na API oficial).
- Botões de menu com até **20 caracteres**.
- IA: integração OpenAI da conta (`leona.integracao_openai_id`), nunca chave colada no nó. Modelo `gpt-6-luna` em tudo; `gpt-6.1-sol` só onde precisa (validador de comprovante).
- **Duplicar:** o conector não duplica flow; a interface sim (Fluxos > ⋮ na linha do flow > Duplicar), pelo navegador logado. Depois edite a cópia pelo conector. Nunca altere um flow que está em anúncio ou em teste A/B sem o Rafael mandar.
- Recursos (pixel, produto da venda aprovada, etiquetas, integrações de pagamento): sempre pela listagem do conector. A cópia herda pixel e produto do original: **trocar sempre**.
- Mídia: suba imagem e áudio pelo upload do conector; arquivo grande que não sobe vira pendência pra anexar no editor.
- Endereço dos chats ao vivo: https://app.leonasolutions.io/chats

## Esqueleto de duas partes (quase todo X1 low ticket)
```
início → já tem PARTE 1? (sim: pula a apresentação) → etiqueta PARTE 1
 → APRESENTAÇÃO (Distribuidor com 3 a 6 variações de headline, prevent_repeat): saudação + benefícios + preço + "envio antes"
 → PERGUNTA DE CONFIRMAÇÃO (menu "❤️ Pode ser?" ou "¿Te lo mando?")
      sim → PARTE 2 | não → downsell ou "Sem problema" → NÃO COMPROU
      texto livre → IA de objeções → #positivo / #negativo / dúvida (responde e volta pro menu)
      sem resposta → lembrete → NÃO COMPROU
 → já tem PARTE 2? (sim: "seu material já foi enviado" + Pix de novo) → etiqueta PARTE 2
 → ENTREGA (arquivos um por vez, intervalo 2 s, ou link do Drive) → como usar
 → PAGAMENTO: dados do Pix → escada "pague o que sentir no coração" + âncora → chave solta → botão Pix
 → AGUARDA COMPROVANTE → IA validadora
      válido → pagamento_status=pago → pixel Compra → FINAL → venda aprovada → agradecimento → UPSELL
      recebedor errado → pago_recebedor_errado → TENTOU ENGANAR + NÃO COMPROU → aviso de fraude → Pix de novo
      inválido/falha → pede de novo
      sem resposta → COBRANÇAS (CHAMADA1..5) → NÃO COMPROU
```
México: o pagamento é SPEI (valor aberto) ou OXXO (valor fixo ou digitado e validado pela IA) pela integração; a confirmação chega sozinha, **não pedir comprovante**; depois do pago, bônus e upsell.

## Detalhes que fazem diferença
- Entre mensagens, intervalo aleatório curto (0 a 3/4 s).
- O prompt da IA de objeções cita a **pergunta exata** que o lead acabou de receber e reescreve o contexto inteiro do produto (o que tem, pra quem, como recebe, quanto custa, o que NÃO é: vídeo, curso, certificado). Positivo (sim, pode, manda, ok, vou pagar depois, faço o pix) → só `#positivo`; negativo (não, agora não, vou pensar, sem dinheiro, cliquei errado) → só `#negativo`; dúvida → até 3 linhas, **responde a dúvida primeiro**, depois chama pros botões; nunca termina com pergunta. Pedido do que o material não tem ("quero vídeo") é dúvida, mesmo começando com "quero".
- **Falha da IA** → "Desculpa, não consegui entender sua mensagem 😊 É só tocar em uma das opções aqui embaixo 👇" → volta pro menu. Nunca mandar o material na falha.
- **IA validadora** (gpt-6.1-sol, entende imagem e PDF, valida recebedor): 1) só Pix CONCLUÍDO conta (agendado, pendente, cancelado ou print de chave não); 2) recebedor = seções Destino / Para / Recebedor / Quem recebeu / Favorecido; pagador = Origem / De / Pagador; o pagador pode ter o mesmo primeiro nome, nunca usar o pagador como recebedor; 3) correto se o destinatário contiver o nome do recebedor (`leona.pix_br.nome_completo_no_banco`, aceitar abreviado, sem acento ou cortado) OU a chave do destino for a chave da conta (aceitar +55, com parênteses ou mascarada); a instituição não importa; 4) extrair valor e nome do pagador; não inventar.
- Venda aprovada: produto próprio da oferta na Leona (nome da oferta), pra receita sair separada. Utmify pela integração da conta.
- Procure sobras da oferta de origem em todos os blocos (nome, valores, persona, links, prompts). "Te enviei os moldes" num funil de marcenaria entrega que é cópia.
- Cobrança do Brasil com gatilho de honestidade ("Conto com sua honestidade") é a versão BLACK; frases como "até hoje ninguém deixou de pagar" só entram se o Rafael confirmar que é verdade pra aquela oferta (regra geral 6).

## Layout do canvas (organização do Rafael)
Colunas de 320 px; linha principal em y=0 da esquerda pra direita (início, condicional PARTE 1, etiqueta, apresentação, menu, PARTE 2, entrega, pagamento); **em cima**: IA de objeções e suas respostas, condicional PARTE 2, fila de cobranças numa linha; **embaixo**: recusas ("Sem problema", NÃO COMPROU), texto livre dos menus, erros de cobrança, ramos de OXXO.

## Onde registrar cada flow (substitui a memória da conta)
Assim que o flow existir:
1. `python ferramentas/oferta.py recurso <id> --tipo flow --plataforma leona --id <flow_id> --nome "<nome>" --parte x1`
2. `ofertas/<id>/09-x1/flow.md` no formato abaixo. Mudou o flow? Atualize o arquivo e registre (`oferta.py versao <id> x1 --motivo "..."` se for mudança de estrutura).
3. Lista de todos os flows da agência: `python ferramentas/oferta.py flows` (lê os recursos de todas as ofertas). Flows antigos, de antes do repositório, estão em `privado/legado/` (ver `referencias/portabilidade.md`).

```
# Flow <nome> (id <flow_id>)
- Template de origem: <nome do template> · duplicado em <data>
- Mercado / pagamento: <BR Pix | MX SPEI/OXXO> · valores: <principal, escada, downsell, upsell>
- Persona / voz: <nome> · <voz e arquivo de áudio>
- Pixel / produto da venda aprovada: <campos, sem copiar dados sensíveis: use os nomes dos campos do config>
## Estrutura
<blocos na ordem, com ids, condições e tempos>
## Textos
<cada mensagem, exatamente como está no flow>
## IA
<prompt de objeções e de validação, modelo, saídas>
## Etiquetas e conexões
## Pendências
```
