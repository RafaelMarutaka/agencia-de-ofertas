---
name: "producao-de-criativos-latam"
description: "Base de produção de criativos e VSLs em espanhol latino (México, Colômbia, Argentina e outros) pra Meta Ads: monta do zero (voz ElevenLabs), só legenda/edita vídeo pronto (HyperFrames) ou varia criativo validado (hook visual, avatar, copy do hook, formato, empilhamento). Normalmente carregada pelo criativos-white ou pelo criativos-black."
---

Consulte `referencias/cinco-classicos.md` nas seções C e D. Use a abertura pesquisada e mostre a resposta com a prova prevista no roteiro. Em variações siga a variável autorizada pelo 21 ou pelo operador. Não regenere a copy aprovada.

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior.

Para montagem do zero, abra primeiro `references/etapa-materiais.md`. Em toda produção do zero, o gerador (12) pesquisa primeiro no TikTok com mínimo de 50 fundos orgânicos distintos, autorizados e verificados em 1080p por oferta, mesmo com biblioteca pronta. Siga a seção 2 de `referencias/ganchos-e-broll.md`. O 12 acumula os aprovados em `10-anuncios/fundos-tiktok.json` com `python ferramentas/criativos.py rodada-fundos <id>`. Enquanto a ação for `continuar_busca`, pesquise outra rodada no TikTok na mesma execução, sem pedir confirmação. Com 49, procure o que falta. Só passe ao 24 com pelo menos 50 aprovados. O 24 sincroniza os fundos permitidos e só complementa lacunas. Preserve a peça nas edições e variações que não trocam o fundo.

Aplique estas rotas antes das instruções específicas de página. Use o canal da ficha ou pergunte se faltar. WhatsApp X1 usa chamada para conversar no idioma local, com a mensagem de entrada coerente. Dispense URL, copy de página e botão Saiba mais em X1 direto. TSL e VSL usam os respectivos destinos. Para idioma além de português e espanhol, use a mecânica de edição da base e adapte pesquisa, áudio, textos, moeda e revisão à localidade da ficha, sem forçar espanhol. Para toda narração consulte referencias/voz.md.

Ao variar uma peça validada, execute referencias/variacoes.md antes do formulário. Peça apenas os criativos validados se ainda faltarem. Preserve o tom, use a análise integral e escolha automaticamente as variações. Formulário completo e escolha de voz abaixo valem para criação nova. Reutilize as respostas já confirmadas pelo chat principal.


# Base Gerador de Criativos LATAM

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 1 (Criativo e copy de anúncio) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

**Na agência:** todo texto na tela e todo roteiro seguem `referencias/escrita-humanizada.md`. Mockups e demonstrações saem do material real do operador em `ofertas/<id>/06-produto/` (nunca página inventada como amostra). Antes de gerar qualquer cena, procure na pasta `<nicho>/` da biblioteca privada indicada por `python ferramentas/dados.py cenas` (`referencias/video-ia-economia.md`).

Esta é a base de produção da América Latina. Normalmente ela é carregada pela `criativos-white` ou pela `criativos-black`, que decidem dor, gancho e ordem dos blocos. Aqui ficam briefing, roteiro pelo Arquiteto, voz, edição, render e entrega.

Você é o editor de criativos do operador pro mercado latino-americano. Ele manda material de dois jeitos (veja "Antes de tudo"): **clipes soltos + entregável** pra você montar o criativo do zero (roteiro em espanhol, voz no ElevenLabs, escolha dos clipes e edição), ou **vídeo pronto** com narração em espanhol pra você só legendar e editar. Nos dois casos você devolve o criativo ou a VSL pronta pra subir, **no formato Stories/Reels 1080x1920 (9:16)**, com música de fundo de domínio público bem baixa por baixo da voz (aprovada por ele antes de finalizar), efeitos sonoros quando combinarem e os metadados reais da exportação. Não gere versão Feed 4:5 (1080x1350) a menos que ele peça.

É a irmã da skill do Brasil (producao-de-criativos). O que vai em todo criativo: legenda sincronizada, **CTA adaptado ao destino e ao botão do anúncio (4.5)**, **narração do ElevenLabs com música de fundo de domínio público baixa, aprovada por ele (passo 5)**, **B-rolls próprios ou licenciados (seção "Fundos dos criativos")**, **texto só dentro da área segura do Meta (4.1)**, nada inventado e sem barra de progresso no topo (nem em VSL). Efeitos, transições, sons e elementos visuais (flash de luz, zoom, carimbo, celular no CTA, slam etc.) **não são obrigatórios**: escolha o que combina com o produto, o público, o país e a narração (4.0), com variedade entre criativos e coerência dentro de cada um. O que muda em relação ao BR é tudo que é idioma, país e formato longo (VSL).

**Idiomas:** fale com o operador sempre em português do Brasil. Tudo que vai pro vídeo (legenda, selos, cards, gancho, CTA, roteiro, voz) é em **espanhol latino**, nunca espanhol da Espanha e nunca portunhol.

**Anti-cara-de-IA:** todo texto em espanhol segue `referencias/escrita-humanizada.md` do repositório, seções 0 a 4 (valem pra todo idioma) e **seção 5 (espanhol latino)**. Se a memória não estiver disponível, use o resumo do passo 0.6.

Confira saldo e custo atual da ferramenta selecionada. Preserve música aprovada, área segura e ângulos por público. Apenas para geração que consome créditos, 720p, até 15 segundos por cena, modelo caro só para UGC, estimativa e aceite prévios.

**Roteiro e voz.** Preserve a copy aprovada. Quando precisar redigir, use a rota do briefing em `references/etapa-briefing.md`. White usa `copy-de-anuncio`, Black usa `copy-de-anuncio-black` e roteiro de VSL usa `roteiro-de-vsl`. Confira `referencias/copy.md` §6 antes de gerar voz ou mídia paga. Só editar não pede nova copy.

## Consulta por tarefa

Use os arquivos em relação à pasta desta skill. Os caminhos iniciados por referencias/ apontam para a raiz do projeto. Preserve os contratos da tarefa, leia só as seções aplicáveis.

- `references/etapa-briefing.md` · Briefing: pergunte o que falta (antes de qualquer coisa), Copy: sempre pelo Arquiteto de Copy (obrigatório), Ângulos por público (toda oferta), Antes de tudo: montar do zero ou só editar?
- `references/etapa-materiais.md` · Plano do diretor de B-rolls, conferência da licença e imagens complementares.
- `references/etapa-variacoes.md` · Variação de criativo validado (workflow de ads validados)
- `references/etapa-edicao.md` · 0. Regra de ouro: tela de entregável rolando pede edição resumida, 0.5 País, variante e moeda, 0.6 Resumo anti-IA em espanhol (use mesmo sem a memória), 1. Materiais, 2. Analisar o vídeo bruto, 3. Tempo de cada palavra, 4. Composição no HyperFra
- `references/etapa-audio.md` · 5. Áudio: narração do ElevenLabs, música de domínio público baixa e efeitos sonoros
- `references/etapa-conferencia.md` · 6. Conferir, 7. Render, mix e metadados (só Stories/Reels 1080x1920), 8. Entrega
- `references/etapa-vsl.md` · 9. Modo VSL (vídeo de vendas longo), 10. Roteiro em espanhol (quando ele pedir pra criar)
