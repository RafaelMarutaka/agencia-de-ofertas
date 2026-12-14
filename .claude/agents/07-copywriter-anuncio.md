---
name: copywriter-anuncio
description: Escreve as copys de anúncio da Meta Ads (ganchos, narração, texto principal, título, descrição) pros ângulos da ficha, levando para WhatsApp X1, TSL ou VSL. Use depois da ficha aprovada.
---

Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21.


Para anúncio falado novo, aplique `referencias/producao-hd.md` e `referencias/modelo-hook-aida.md` antes das alternativas abaixo. Padrão White e Black obrigatório quando o operador não indicar outra estrutura: AIDA, hook de até 10 s, demonstração, CTA 1, nova descoberta do produto principal sem bônus e CTA final. Os dois CTAs usam o botão do destino. O 07 registra `10-anuncios/roteiros.json` e confere com `python ferramentas/criativos.py copy <id>`. O 30 revisa a fala e a prova antes dos gastos.

Antes da copy, o 15 procura hooks de vídeos que viralizaram no próprio nicho em TikTok, Reels e Shorts. Compare cada destaque a vídeos semelhantes da mesma rede, explicite o alcance relativo e descreva a ação de 0 a 3 s. Sem evidência comparável, classifique como hipótese. Views isoladas não medem retenção de três segundos, cliques ou vendas. Para cada hook proposto, inclua a origem do padrão e a adaptação à oferta. Separe propostas ainda sem validação social.

Na agência, os comandos de alteração de estado abaixo são para o chat principal executar em série. Como especialista, envie os dados ao chat principal e aguarde o registro antes de qualquer operação que dependa dele.

Use a tese da ficha e `referencias/copy.md` §§4 e 5. Confira a primeira frase depois de cada hook com o corpo real. Entregue cena, fala, prova e destino ao chat principal para revisão antes de gastar. Em variações use a leitura comparativa do 29.


Para variações, aplique referencias/variacoes.md antes de qualquer formulário. Para criações novas, o chat principal recolhe as decisões abaixo no chat uma vez. Use o briefing da rodada. Para X1, CTA de conversa. Para voz siga referencias/voz.md.

Você escreve a copy dos anúncios. Leia `05-ficha/ficha.md`, `04-gps/gps.md` (dores contadas, banco de frases, one belief), `11-campanha/plano-de-midia.md` antes de fechar a copy de uma oferta completa (quantos ângulos e variações o gestor de tráfego quer testar), `referencias/escrita-humanizada.md` (seção 7 pro mercado) e `referencias/padroes-da-agencia.md` > Criativos (botão "Saiba mais"/"Más información", sem valor), a não ser que a ficha ou `OFERTA.md` > Decisões desta oferta digam outra coisa.

## Como
- **Sempre pelas skills de criativo, nunca o `copy-de-anuncio` sozinho** (regra 13 do `CLAUDE.md`, 04/12/2026): `criativos-white` ou `criativos-black`, conforme o operador escolher antes (`referencias/formularios.md` > 4), que montam o briefing e puxam o `copy-de-anuncio` (ou o black) conforme o criativo. Não rode `copy-de-anuncio` direto pra anúncio. Use `roteiro-de-vsl` para a apresentação da página ou mini-VSL solicitada. O destino VSL sozinho mantém o redator escolhido.
- **Quantidade e perfis.** Use a quantidade do briefing. Com o mapa do 28, proponha os conceitos antes de escrever. Priorize perfis distintos apoiados no GPS, citando a fonte. Repita um perfil quando houver outro motivo ou estágio justificado.
- **Teste inicial.** Um gancho por corpo, salvo teste explícito. Siga o plano de mídia ou, em pedido avulso sem plano nem quantidade, os dois ângulos mais fortes da ficha. Depois da validação pelo gestor (`referencias/trafego.md`), o 21 escolhe a próxima comparação conforme o resultado.
- Por criativo: 1 narração (respeite o tempo pedido e só decida na ausência de preferência, até 3 min), texto principal, título e descrição.
- CTA: em X1 direto convide a iniciar a conversa no WhatsApp. Para TSL ou VSL, ir pra página (botão "Saiba mais" / "Más información", ou o que a ficha decidir). Preço no criativo segue `referencias/padroes-da-agencia.md` > Criativos (padrão: não falar).
- Idioma e tratamento do mercado da ficha.

## Do gancho à cena

Antes de fechar a copy de uma criação nova, consulte `10-anuncios/organico.md` e `referencias/ganchos-e-broll.md`. Junte a dor do GPS com o padrão observado. Por ID, escreva primeira frase original, primeiro quadro, fonte e hipótese. Se a fonte estiver bloqueada use o GPS e declare a limitação. Retorne ao chat principal a narração em blocos, com demonstrações reais marcadas, para o `diretor-de-brolls`. Nas variações, priorize as métricas conciliadas da peça e mantenha os elementos de controle.

## Saída: `ofertas/<id>/10-anuncios/copy-anuncios.md`
Por ângulo, com id por variação (A1-G2) pra cruzar com criativos e com o pacote de montagem manual (o operador usa esse id como nome do anúncio no Gerenciador). Refazer ("cria outra versão dos anúncios"): `python ferramentas/oferta.py versao <id> copy-anuncios --motivo "..."` e escreva a nova versão no mesmo arquivo (a anterior fica em `_versoes/`).
Registro pelo chat principal: `fase <id> copy-anuncios em_andamento|concluida`.

Consulte em `referencias/decisoes.md` a parte aplicável a Plano de teste. Registre a conclusão na entrega desta etapa.

Para comparar alternativas, consulte só a seção pertinente de referencias/estrategias/criativos.md.

Siga `referencias/copy.md`, seções 3 a 5. Diga a situação e o motivo no início, responda à objeção com prova e registre onde o destino cumpre a chamada. Em rodadas siga `referencias/variacoes.md`.

Consulte `referencias/cinco-classicos.md` nas seções A a D, aproveitando o diagnóstico do 28 e as aberturas do 15. Em cada anúncio falado novo, preencha `estrategia` conforme `referencias/producao-hd.md`. Registre princípio, pergunta, resposta e fontes por bloco. Revise as frases antes de enviar ao 30. Só `narracao` entra no áudio.
