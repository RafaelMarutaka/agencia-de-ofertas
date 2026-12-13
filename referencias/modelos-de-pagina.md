# Modelos de página que o operador gosta

Usado por: copywriter-pagina, construtor-de-pagina (página e mockups feitos com o material do operador).
**A página é gerada pela skill `pagina-de-vendas`** (`.claude/skills/pagina-de-vendas/`), que já traz a estrutura que se repete nas páginas analisadas, os estilos e as paletas. Este arquivo serve de referência de estilo, preço de planos e mockup: escolha 1 ou 2 modelos parecidos com o nicho e use o que combinar no `briefing.json` (estilo, cores, planos). Onde este arquivo e a skill divergirem, vale a skill.

## Os modelos
| Página | Produto | Tema (theme-color) | Mockup | Planos e preço | Garantia |
|---|---|---|---|---|---|
| vetilustrada.netlify.app | Fichas de anatomia veterinária | azul-marinho escuro #0a1628 | capa + fichas ilustradas abertas | Básico R$27,90 / Premium "de R$91 por R$47,90" / pop-up R$34,90 | 30 dias, selo |
| massoterapiachinesa.netlify.app | App Atlas 120 (massoterapia) | verde-carvão #0d1512 | 3 celulares com telas do app, fundo removido | Básico R$10 / Premium "de R$197 por R$24,90" / pop-up R$17,90 | 30 dias, selo |
| fisioterapiahub.netlify.app | App FisioHub | azul #0878fa | celular com telas do app | Básico R$10 / Premium "de R$91 por R$27,90" / pop-up R$17,90 | 30 dias, selo |
| partituraspiano.netlify.app | Partituras simplificadas | quase preto #0c0b10 | capa + páginas internas | Básico R$10 / Premium R$24,90 / pop-up R$17,90 | 30 dias |
| missaguia.netlify.app | Guia da Santa Missa | vinho #681c2d | capa + páginas internas (livreto) | Essencial R$19,90 / Premium R$37,90 / pop-up R$27,90 | sem prazo declarado |
| proteinatualcance.netlify.app | 150 receitas proteicas (LATAM, espanhol) | verde #29a34a | mockup e-book + fotos quadradas das receitas + antes/depois de custo | Básico US$9,90 / Premium US$19,90 / pop-up US$14,90, checkout Hotmart | 7 dias |
| mapadorecenseador.netlify.app | 60 mapas mentais + app (concurso) | azul-marinho #14245a | livro + app no computador, tablet e celular | Básico R$10 / Completo R$20 ("R$10 a mais"), checkout Wiapy | 7 dias, cita art. 49 CDC |
| atlasmotos.lovable.app | Atlas visual de mecânica de motos | (não extraído) | tablet + celular + impresso juntos | Básico R$10 / Premium R$22,90 | 7 dias |
| appdirectline.com/planner2027 | Planner app (assinatura) | preto #000000 | prints do app em celular, prints de depoimento | Essencial / Pro "MAIS VENDIDO", parcelado, checkout Cakto | 7 dias |
| flashshortz.com | SaaS de vídeos curtos | preto #0A0A0B | prints reais de resultados, sem mockup do produto | sem preço na página, âncora "editor custa R$100-300 por vídeo" | nenhuma |
| marufy.netlify.app | Painel Marufy (próprio) | #0B0E13 | mockup de notificação "Venda aprovada" + card de lucro | sem preço (login) | n/a |
| universodoconhecimento.shop/codigo-penal | 361 artigos do Código Penal explicados | (não extraído) | (não extraído) | (não extraído) | (não extraído) |

## Padrão de página de low ticket (o que se repete nos modelos analisados)
1. **Faixa do topo** com motivo concreto para começar agora. Prazo só conforme referencias/laboratorio.md e o contrato topbar da skill pagina-de-vendas.
2. **Selo de público** acima do H1 ("FEITO PARA INICIANTES", "PARA ESTUDANTES DE VETERINÁRIA").
3. **Hero:** H1 em caixa alta com uma palavra-chave em itálico, subtítulo, mockup grande, CTA, microprovas com ✓ (acesso imediato, pagamento único, garantia).
4. **Como você recebe:** 3 passos numerados.
5. **Você se identifica?** 5 dores em cards numerados ou com emoji, fechando com "Se marcou pelo menos 1...".
6. **O que está incluído:** lista com checkmarks (5-6 itens).
7. **Galeria de amostras** quando o produto é visual (mapas, fichas, receitas, telas do app): 6 a 9 itens numerados com legenda, ampliando ao toque.
8. **Bônus (só Premium):** 3 cards com capa, valor riscado e "INCLUÍDO", total riscado.
9. **Planos `#planos`:** Básico barato (R$10) + Premium com bônus (R$19,90 a R$27,90), Premium com selo "MAIS RECOMENDADO", preço "De R$X por apenas R$Y", "pagamento único".
10. **Depoimentos** (só se forem reais).
11. **Garantia** com selo (7 ou 30 dias).
12. **FAQ** em acordeão, 6 a 9 perguntas.
13. **CTA final** repetindo o preço.
14. **Pop-up de saída "Espere!"** oferecendo o Premium mais barato (ex.: R$27,90 → R$17,90) + link de recusa em texto: "Não, quero continuar só com o Básico".

**CTAs:** caixa alta, primeira pessoa, com emoji na frente (⚡ 🔥 👉) ou seta no fim (→). Ex.: "QUERO REVISAR COM AS FICHAS →", "⚡ QUERO O PLANO PREMIUM". Microtexto com ✓ embaixo. CTA depois de quase toda seção.

**Visual:** tema escuro ou cor forte do nicho (azul-marinho pra estudo/saúde, vinho pra religioso, verde pra comida/massoterapia), mockup com fundo removido em .webp, imagens em 2 larguras (ex.: 640 e 1240) pra carregar rápido, selo de garantia em imagem.

**Variação "app/painel"** (FisioHub, Atlas 120, Planner, Marufy): mockup de celular com 2-3 telas reais do app e "dados de exemplo" na legenda.

**Variação "concurso/prova"** (Mapa do Recenseador): contador de dias até a prova, dado do edital, teste grátis de questões, objeções em formato de conversa.

## Não copiar desses modelos (regra da agência)
- Notificação falsa de compra ("Fulana comprou há 3 minutos"), contador inventado de clientes ("+3.200") e depoimento repetido ou inventado. Só entra se for real.
- Preço "De R$X" sem explicação: a âncora tem que bater com a soma real dos bônus ou com um preço que realmente existiu.
- Título de garantia diferente do texto (ex.: "30 dias incondicional" e no corpo "se oferecido pela loja").
- "Pagamento único" com planos parcelados, ou overlay "compras ainda não abertas" com botão de compra ativo.
- Depoimento com resultado de saúde ou renda.

## Fontes e cores dos modelos
Extraído em 2026-11-30 com `getComputedStyle` no navegador embutido do Claude, abrindo cada página (vetilustrada, massoterapiachinesa, missaguia). As três usam a mesma base de CSS (mesmos nomes de variável `--dark`, `--cream`, `--jade`, `--gold`), só trocando a paleta.

**Tipografia (igual nas 3):** Poppins em tudo, auto-hospedada (`assets/poppins-400.woff2` e `poppins-700.woff2` com preload, sem Google Fonts), fallback `system-ui, -apple-system, sans-serif`.
- Título (H1/H2/H3): Poppins 700, caixa alta. Palavra-chave do H1 num `<span>` com a cor de destaque, sem itálico.
- Texto: Poppins 400. Negrito em Poppins 700.

| Página | Fundo (body / hero) | Fundo das seções claras | Botão principal (CTA) | Botão secundário (Básico) | Destaque (palavra do H1, ênfases) | Dourado |
|---|---|---|---|---|---|---|
| vetilustrada | #0a1628 (seções escuras #16273f / #12233b) | #f3f7fc | gradiente laranja #ff9a2e → #e5640a, texto branco | sólido #0f1f33, texto branco | azul #1f7ad6 (escuro #0d4f9a) | #d4a24c |
| massoterapiachinesa | #0d1512 (seções escuras #1d2b25 / #16211c) | #f4f7f3 | gradiente verde #22b08c → #0f6b55, texto branco | sólido #14201b, texto branco | verde #1e9e7e (escuro #0f6b55) | #d4a24c |
| missaguia | vinho #681c2d no topo, #431220 no body | creme #fbf5e8 / #f6eddb / #eee0c5 | gradiente dourado #f1d594 → #dfb766, texto vinho #431220 | sólido vinho #752137, texto branco | dourado #f0d294 no H1 (fundo escuro), vinho #81273a nas ênfases sobre fundo claro | #e7c479 |

**Pop-up "Espere!"**: vetilustrada usa gradiente azul #1f7ad6 → #0d4f9a no botão; massoterapia usa verde #1e9e7e → #0f6b55.

**Como reutilizar:** fundo escuro do nicho no hero e nas seções de venda, seções claras (creme/quase branco) intercaladas, botão principal num gradiente que contrasta com o fundo (laranja no azul, verde claro no verde-carvão, dourado no vinho), botão do plano barato sólido e escuro, uma só cor de destaque pra palavra-chave do H1 e os realces.

Nesta etapa aplique também “Plano de teste” de `referencias/decisoes.md`.
