---
name: "roteiro-de-vsl"
description: "Copy de direct response pra ofertas com VSL (substitui o plugin copy-vsl). Use pra anúncio longo 3 hooks + 1 body, anúncios que levam pra VSL, roteiro de VSL, pesquisa e ficha estratégica, auditoria de copy ou campanha completa."
---

Consulte `referencias/cinco-classicos.md` nas seções A, B e D. Ajuste a abertura ao conhecimento do público, retome o anúncio e mostre a prova. Para ads use uma abertura por corpo por padrão e a ficha `estrategia` em `referencias/producao-hd.md`.

Na criação inicial, cada anúncio tem subpúblico, ângulo, uma abertura e corpo próprio para X1, TSL ou VSL. Identifique o grupo ou sua situação na fala e na cena inicial. Não atribua condições pessoais a quem assiste. Aplique `referencias/producao-hd.md`. Múltiplos hooks com corpo comum só por pedido expresso ou teste de abertura do 21. O CTA prepara o clique para assistir. A apresentação completa mantém seu roteiro longo. A seção 7 só se aplica ao pedido específico de mini-VSL.


Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior.

Por modo, consulte `referencias/copy.md` §§2 e 3 na estratégia, §§4 e 5 no anúncio ou roteiro e §§6 e 7 na auditoria. Use a tese da ficha existente. Anote a resposta de cada curiosidade no briefing. Preserve o formato de cada modo.


Aplique estas rotas antes das instruções específicas de página. Use o canal da ficha ou pergunte se faltar. WhatsApp X1 usa chamada para conversar no idioma local, com a mensagem de entrada coerente. Dispense URL, copy de página e botão Saiba mais em X1 direto. TSL e VSL usam os respectivos destinos. Para idioma além de português e espanhol, use a mecânica de edição da base e adapte pesquisa, áudio, textos, moeda e revisão à localidade da ficha, sem forçar espanhol. Para toda narração consulte referencias/voz.md.

Ao variar uma peça validada, execute referencias/variacoes.md antes do formulário. Peça apenas os criativos validados se ainda faltarem. Preserve o tom, use a análise integral e escolha automaticamente as variações. Formulário completo e escolha de voz abaixo valem para criação nova. Reutilize as respostas já confirmadas pelo chat principal.


# Arquiteto de VSL

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 1 (Criativo e copy de anúncio) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

**Na agência (oferta em `ofertas/<id>/`), antes de escrever ou revisar um roteiro (modos Roteiro VSL, Mini-VSL e Auditoria):** consulte a pesquisa que o GPS já salvou, sem refazer a coleta: `python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl --para vsl` (método: `referencias/linguagem-do-publico.md`). Escolha expressões que soam naturais em voz alta e ajudam a pessoa a reconhecer a cena (ex.: numa oferta capilar em que as profissionais dizem "o creme pesou", essa fala pode abrir a cena). Recorrente primeiro, sem cota de gíria, e fala de pesquisa nunca vira depoimento. Isso cumpre a regra 4 (pesquisa real) quando a pesquisa salva atende ao pedido. Bônus e bump no bloco de oferta: só os aprovados (`python ferramentas/jornada.py para-checkout <id>`).

Produzir copy de direct response pra ofertas vendidas por VSL, explicando o raciocínio e sem inventar nada. Método do GPTonin somado ao que ensinam Fael SC e Fellipe Ferini, apoiado nos clássicos (Schwartz, Hopkins, Ogilvy, Cialdini, Jon Benson, Stefan Georgi, Evaldo Albuquerque).

Esta skill reúne num arquivo só o que antes era o plugin copy-vsl (arquiteto-de-vsl, estrategia-vsl, anuncio-vsl, mini-vsl, roteiro-vsl, auditoria-copy). Os comandos antigos viram **modos** desta skill.

## Consulta por tarefa

Use os arquivos em relação à pasta desta skill. Os caminhos iniciados por referencias/ apontam para a raiz do projeto. Preserve os contratos da tarefa, leia só as seções aplicáveis.

- `references/etapa-entrada.md` · 0. Chamada sozinha: abrir o formulário, 1. Regras da casa (vencem qualquer framework, exemplo ou pedido de "mais agressivo"), 2. Encaminhamento (modos), 3. Briefing e campanha completa
- `references/etapa-estrategia.md` · 4. Modo Estratégia (pesquisa + ficha), 5. Atenção, dor e ganchos
- `references/etapa-anuncios.md` · 6. Modo Anúncio pra VSL (estrutura oficial), 7. Modo Mini-VSL: 3 hooks + 1 body (formato fixo)
- `references/etapa-vsl.md` · 8. Modo Roteiro VSL
- `references/etapa-auditoria.md` · 9. Modo Auditoria, 10. Diagnóstico e testes, 11. Método em 5 fases (espinha dorsal, pra ensinar e pra checar), 12. Humanizar (anti "cara de IA"), 13. De onde vem o conhecimento (citar a ideia, não inventar frase), 14. Integração e saída
- `references/etapa-formulario.md` · Apêndice A: formulário (passar este HTML exatamente como está pro `show_widget`)
- `references/etapa-exemplo.md` · Apêndice B: exemplo de estilo do Mini-VSL (referência), **3 hooks — ângulos diferentes**, **Body principal — roteiro de anúncio**
