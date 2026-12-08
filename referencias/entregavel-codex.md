# Entregável: prompt pro Codex gerar o webapp

Depois da ficha aprovada (Parada 3), a agência escreve `ofertas/<id>/06-produto/prompt-codex.md`. O operador cola no Codex e o Codex gera o webapp que é o produto entregue ao comprador. Mira sempre o webapp mais foda possível: nada de PDF virado site, nada de template genérico.

## O prompt sempre tem, nesta ordem
1. **Papel e meta:** "Você é um engenheiro front-end sênior e designer de produto. Construa um webapp de produção que entrega <promessa da ficha> para <público>."
2. **Contexto da ficha:** produto, nicho, mercado e idioma, público (dores e linguagem do GPS), mecanismo, planos (o que cada plano libera), bônus, order bump e upsell como áreas/recursos do app.
3. **Conteúdo real:** a estrutura completa do produto (módulos, ferramentas, itens), escrita no idioma do mercado, humanizada (`referencias/escrita-humanizada.md`). Nada de lorem ipsum nem placeholders; nenhuma promessa de saúde ou renda inventada.
4. **Experiência:** onboarding curto, painel com progresso salvo (localStorage), busca, favoritos, ferramentas interativas no lugar de texto parado (calculadoras, checklists, simuladores, geradores, quizzes, o que o nicho pedir), modo escuro, mobile first (o comprador abre no celular), acessível (WCAG AA).
5. **Visual:** identidade própria pensada pro nicho e pro público (paleta, tipografia, ícones, microanimações suaves), consistente com a página de vendas em `07-pagina/`.
6. **Acesso por plano:** o que cada plano vê; bônus e upsell como áreas destravadas.
7. **Stack e entrega:** Vite + React + TypeScript + Tailwind, sem backend obrigatório, build estático pronto pra Netlify/Vercel, README com como rodar e publicar. Testes básicos do fluxo principal.
8. **Critério de pronto:** `npm run build` sem erro, Lighthouse mobile ≥ 90, todas as telas com conteúdo real, nada quebrado em 375 px.

## Depois
O operador devolve o link publicado com `python ferramentas/oferta.py material <id> --tipo produto --link <url>`. Prints do app viram mockups e demonstrações nos criativos e na página.
