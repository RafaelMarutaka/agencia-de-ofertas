# Skills à risca e formulários (fonte única)

Usado por: todos os agentes e skills que carregam outra skill. Vale pra `criativos-white`, `criativos-black`, `roteiro-de-vsl`, `minerador-de-oferta` e qualquer skill que tenha formulário.

## 1. Skill puxada = skill cumprida à risca
- Carregue a skill com a ferramenta Skill e leia **inteira** antes de começar, junto com as skills que ela puxa (ex.: `criativos-white` puxa `producao-de-criativos` ou `producao-de-criativos-latam`, e o `copy-de-anuncio` ou o `roteiro-de-vsl`).
- Faça **exatamente** o que ela manda, na ordem dela: formulário, perguntas, paradas pra aprovação, pesquisa, conferências e formato de entrega. Não resuma, não junte etapas, não pule a pergunta "porque já dá pra deduzir".
- Quem delega pra um agente não corta etapas da skill no pedido. O agente que recebe cumpre a skill inteira mesmo assim.
- O que não der pra cumprir: pare, diga qual item e por quê. Nunca pule calado.
- Monte a lista das etapas e exigências da skill e marque uma por uma. A lista vai no relatório da entrega.

## 2. Formulário: as três formas, nesta ordem
A skill diz qual HTML de formulário mostrar. O conteúdo é sempre **o do formulário original**: as mesmas perguntas, as mesmas opções, a mesma ordem e as mesmas condições. Muda só a forma de mostrar.

1. **Formulário visual:** se `mcp__visualize__show_widget` existir na sessão, faça como a skill manda (read_me `elicitation`, depois o HTML exatamente como está).
2. **Perguntas com botões:** se não existir o formulário visual, mas existir `AskUserQuestion`, transforme o HTML em rodadas de perguntas:
   - cada grupo de botões (`elicit-pills`) vira uma pergunta, com o texto do `elicit-question` e os `data-value` como opções;
   - até 4 perguntas por rodada, na ordem do formulário;
   - `data-multi="true"` vira múltipla escolha;
   - a opção "Outro" não entra como botão: a ferramenta já oferece "Outro" com campo de texto;
   - pergunta com mais de 4 opções vai em texto, como lista numerada (forma 3);
   - **perguntas condicionais** (grupos com `style="display:none"` abertos por `mostrar(...)` no script) só aparecem se a resposta anterior abrir aquele grupo. Exemplo: "Qual país da LATAM?" só se Mercado = LATAM.
3. **Passo a passo em texto:** sem nenhuma das duas, mande **uma mensagem só** com as perguntas numeradas, cada uma com as opções escritas, e diga como responder ("responda só com os números e o que for texto"). Os campos de texto livre (`elicit-textarea`) e os de arquivo vão no fim, avisando que arquivo é só anexar na conversa.

Em qualquer forma, monte a resposta no mesmo formato que o formulário visual devolveria (ex.: começando por "Detalhes do criativo") e siga a skill como se o formulário tivesse sido enviado. Campo deixado em branco segue a regra da skill pra campo vazio (ex.: dor vazia = pesquisar). Se o operador pular o formulário, a skill diz o mínimo que precisa ser perguntado.

**Dinâmico:** nunca copie a lista de perguntas daqui. Leia o HTML da skill no momento de usar. Se a skill mudar o formulário, o passo a passo muda junto.

## 3. Exemplo: formulário da `criativos-white`, na forma 3 (texto)
Como ficaria a mensagem pro operador, gerada a partir do HTML atual da skill:

> **Detalhes do criativo.** Responda pelos números. Pode pular o que não souber.
>
> **1. Pra qual mercado vai o criativo?**
> a) Brasil · b) LATAM · c) Outro (qual país e idioma? Ex.: EUA, inglês)
>
> **2. (Só se for LATAM) Qual país?**
> a) México · b) Colômbia · c) Argentina · d) Neutro LATAM · e) Outro
>
> **3. Monto do zero ou edito um vídeo seu?**
> a) Montar do zero · b) Só editar · c) Criativo de IA · d) Variar criativo validado
>
> **4. (Só se for Criativo de IA) Onde gero os vídeos de IA?**
> a) Google Flow · b) Higgsfield
>
> **5. (Só se for Variar criativo validado) Que tipo de variação?** Pode marcar mais de um.
> a) Hook visual (3 a 5) · b) Avatar (2 a 3) · c) Copy do hook (3 a 5) · d) Formato (3 hooks + 1 body) · e) Empilhamento (2 a 5 hooks) · f) Você decide
> E qual criativo validou? (ex.: C1H1; mande o vídeo e, se tiver, CPA, CTR e vendas)
>
> **6. Pra onde o anúncio leva?**
> a) Página de vendas (Saiba mais) · b) Página da VSL (Saiba mais) · c) WhatsApp X1
>
> **7. Quantos criativos?** Cada um com dor ou gancho diferente.
> a) 1 · b) 3 · c) 5 · d) 9 · e) Outro
>
> **8. Qual estrutura de copy?**
> a) 4 blocos · b) AIDA com hook de 10s · c) 7 movimentos · d) Você decide (AIDA, salvo motivo da oferta)
>
> **9. Quanto tempo cada vídeo?**
> a) Você decide · b) 30 s · c) 45 s · d) 60 s · e) Até 3 minutos
>
> **10. Qual é o produto e pra quem?** (nome, o que tem dentro, como a pessoa recebe e quem compra)
>
> **11. Quais subpúblicos e ângulos quer testar?** (um por linha; em branco, uso a pesquisa da oferta)
>
> **12. Já tem uma dor que quer atacar?** (uma cena do dia a dia do público, com lugar, hora e gesto; deixe vazio que eu pesquiso)
>
> **13. Material do entregável:** anexe aqui o vídeo, as telas ou as fotos, ou cole o link do Drive, da página ou do app.
>
> **14. Observações:** o que não tem nas opções (ex.: tela dividida, UGC cortado embaixo e produto em cima; mande a referência anexada).
>
> *Exemplo de resposta:* `1a, 3a, 6b, 7b, 8c, 9a. 10: Planner de casamento em PDF, 120 páginas, chega no e-mail, pra noivas de 25 a 35. 11: vazio. 13: nada.`

Na forma 2 (botões), a mesma coisa vira rodadas: primeiro Mercado, Modo, Destino e Estrutura; depois País, Ferramenta de IA ou Variação, só se a primeira rodada abrir; depois Quantidade e Duração; por fim, os campos de texto numa mensagem.

## 4. White ou black (antes de qualquer criativo)
**Sempre, antes de abrir qualquer skill de criativo, mostre a pergunta com botões acima do chat** (`AskUserQuestion`), com estas duas opções e mais nada. Em variação de criativo validado, a voz do vencedor vira a recomendação, mas a pergunta e o formulário continuam.
- **Criativos white:** voz que acolhe e tira a culpa. Bom pra público afetivo, religioso ou familiar, tema sensível (saúde, corpo, dinheiro, autoestima) e primeira leva de teste. Abre a skill `criativos-white` (copy pelo `copy-de-anuncio`).
- **Criativos black:** voz que confronta o hábito de quem assiste, sem inventar nada. Bom quando a copy ataca um jeito errado de fazer, quando a leva white saturou ou quando ele quer mais agressivo. Abre a skill `criativos-black` (copy pelo `copy-de-anuncio-black`).

Regras:
- Chame a skill do que ele escolheu, e só depois dela abra o formulário dela (seção 2). Escolheu um e depois quer o outro: troque de skill e abra o formulário da outra.
- Quem quiser um de cada usa o campo "Outro" da própria pergunta; rode as duas skills, uma de cada vez, cada uma com o seu formulário.
- Pode recomendar uma das opções com o motivo em meia linha (na descrição da opção), mas quem escolhe é o operador. Nunca escolha sozinho, nem quando o pedido já trouxer texto.
- Registre: `python ferramentas/oferta.py decisao <id> --tema voz-criativos --valor white|black|os-dois`. Numa rodada nova, pergunte de novo e diga a última escolha na descrição.
- Sem `AskUserQuestion` na sessão: pergunte em texto, com as mesmas duas opções, e espere a resposta.
