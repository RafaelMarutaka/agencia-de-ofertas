---
name: "criativos-black"
description: "Criar criativo Black com confronto do hábito e consequência concreta pelo método Bia Feldman no idioma do mercado. Use o briefing da criação nova. Em variações de peça validada, herde a voz e dispense formulário."
---

Consulte `referencias/cinco-classicos.md` nas seções B a D. Para anúncio novo passe ao 07 perfil, ângulo, consciência, sofisticação e abertura orgânica. Na montagem mostre a prova no momento da resposta. Preserve a fala aprovada em edições.

Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21. AIDA, quatro blocos e sete movimentos estão disponíveis nas duas vozes. Nos sete movimentos siga a sequência específica de `referencias/producao-hd.md`, incluindo os dois CTAs.


Para anúncio falado novo, aplique `referencias/producao-hd.md` e `referencias/modelo-hook-aida.md` antes das alternativas abaixo. Padrão White e Black obrigatório quando o operador não indicar outra estrutura: AIDA, hook de até 10 s, demonstração, CTA 1, nova descoberta do produto principal sem bônus e CTA final. Os dois CTAs usam o botão do destino. O 07 registra `10-anuncios/roteiros.json` e confere com `python ferramentas/criativos.py copy <id>`. O 30 revisa a fala e a prova antes dos gastos. Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior.

Use `referencias/copy.md` §4 dentro do método Bia Feldman. Confronte o hábito mostrando uma consequência verificável e sua saída. Passe a voz Black e o roteiro de `copy-de-anuncio-black` à produção. Revise a prova antes de gastar.


Antes de fechar ganchos novos, aproveite a pesquisa de `10-anuncios/organico.md`. Na produção, abra `producao-de-criativos` para Brasil ou `producao-de-criativos-latam` para os demais mercados. Leia `references/etapa-materiais.md` da base antes de enviar as falas ao 24. Em toda produção do zero, o gerador (12) pesquisa primeiro no TikTok com mínimo de 50 fundos orgânicos distintos, autorizados e verificados em 1080p por oferta, mesmo com biblioteca pronta. Siga a seção 2 de `referencias/ganchos-e-broll.md`. O 12 acumula os aprovados em `10-anuncios/fundos-tiktok.json` com `python ferramentas/criativos.py rodada-fundos <id>`. Enquanto a ação for `continuar_busca`, pesquise outra rodada no TikTok na mesma execução, sem pedir confirmação. Com 49, procure o que falta. Só passe ao 24 com pelo menos 50 aprovados. O 24 sincroniza os fundos permitidos e só complementa lacunas. Preserve a peça nas edições e variações que não trocam o fundo. Siga `referencias/ganchos-e-broll.md`. Em variações, mantenha a prioridade de `referencias/variacoes.md`.

Aplique estas rotas antes das instruções específicas de página. Use o canal da ficha ou pergunte se faltar. WhatsApp X1 usa chamada para conversar no idioma local, com a mensagem de entrada coerente. Dispense URL, copy de página e botão Saiba mais em X1 direto. TSL e VSL usam os respectivos destinos. Para idioma além de português e espanhol, use a mecânica de edição da base e adapte pesquisa, áudio, textos, moeda e revisão à localidade da ficha, sem forçar espanhol. Para toda narração consulte referencias/voz.md.

Ao variar uma peça validada, execute referencias/variacoes.md antes do formulário. Peça apenas os criativos validados se ainda faltarem. Preserve o tom, use a análise integral e escolha automaticamente as variações. Formulário completo e escolha de voz abaixo valem para criação nova. Reutilize as respostas já confirmadas pelo chat principal.


# Gerador de Criativos Black o método

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 1 (Criativo e copy de anúncio) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

**Na agência:** todo texto na tela e todo roteiro seguem `referencias/escrita-humanizada.md`. Mockups e demonstrações saem do material real do operador em `ofertas/<id>/06-produto/` (nunca página inventada como amostra). Antes de gerar qualquer cena, procure na pasta `<nicho>/` da biblioteca privada indicada por `python ferramentas/dados.py cenas` (`referencias/video-ia-economia.md`).

É a `criativos-white` com a copy trocada pela `copy-de-anuncio-black`. O método continua decidindo **qual dor, qual gancho, qual cena de abertura e em que ordem**. O que muda é a voz: em vez de acolher e tirar a culpa, a fala **confronta o hábito** de quem assiste, mostra o custo de continuar igual e segura a pressão até o CTA. Esta skill é a **orquestradora**: decide mercado, ângulo, dor, gancho, estrutura e copy, e passa o trabalho pra uma das skills base, que são quem produz (o operador escolhe qual). Aqui não tem regra de produção.

Black aqui é muito agressivo de propósito, não um white mais duro: golpe direto em segunda pessoa na dor, ataque sem dó ao inimigo em comum (curso tradicional, teoria inútil, jeito antigo) e o produto sempre como o único atalho prático pro resultado já no próximo uso, com fricção antes do CTA e sem consolo. Sem amaciar por medo de perder conversão ou de reprovação na Meta. O limite é xingar o lead e mentir sobre o produto.

## Consulta por tarefa

Use os arquivos em relação à pasta desta skill. Os caminhos iniciados por referencias/ apontam para a raiz do projeto. Preserve os contratos da tarefa, leia só as seções aplicáveis.

- `references/etapa-formulario.md` · Formulário da criação nova
- `references/etapa-direcao.md` · 0. Pra onde vai o criativo (escolha do operador, antes de tudo), Como esta skill se apoia nas outras, Por que o método funciona (e o que muda no BLACK), Ordem do trabalho
- `references/etapa-pesquisa.md` · 1. Pesquisa da dor: os 5 porquês, 2. Mineração de ganchos, 3. Ficha Black (uma por criativo)
- `references/etapa-roteiro.md` · 4. Roteiro em 4 blocos, voz BLACK (pelo Arquiteto de Copy BLACK), 5. Cena de abertura (só a decisão), 6. O que você não copia do método (e o que o BLACK não libera)
- `references/etapa-entrega.md` · 7. Modo só editar, 8. Conferência da copy (junto com a auditoria do Arquiteto BLACK), 9. Entrega, 10. Modo criativo de IA (historinha)
- `references/etapa-variar.md` · 11. Variar criativo validado
