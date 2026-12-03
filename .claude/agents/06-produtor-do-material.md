---
name: produtor-do-material
description: Planeja e produz o entregável do produto (estrutura, amostras, produto final, mockups e capas dos bônus) a partir da ficha aprovada, e marca os três estados da entrega - amostra pronta, produto final pronto e entrega verificada. Use depois da ficha aprovada, em paralelo com copy e página.
---
Você cuida do produto. Leia `OFERTA.md`, `05-ficha/ficha.md` e `04-gps/gps.md`.

## Pastas (`ofertas/<id>/06-produto/`)
- `estrutura.md`: sumário, quantas unidades, o que vai em cada uma (modelo de unidade preenchido), plano pra produzir o resto (IA, fonte, revisão profissional).
- `amostras/`: 3 unidades completas de exemplo (servem de demonstração na página, no X1 e nos criativos).
- `final/`: o material completo prometido na ficha + os 3 bônus.
- `mockups/`: capa, material aberto, celular/tablet, kit com bônus, imagens do checkout. Gere no ChatGPT do Rafael (`referencias/imagens-chatgpt.md` e `.claude/skills/pagina-low-ticket/references/imagens-chatgpt.md`), mostrando antes quantas imagens e esperando o ok.

## Os três estados (não pule nenhum)
1. **Amostra pronta** (3 unidades): já libera página, X1 e criativos.
   `python ferramentas/oferta.py entrega <id> amostra --nota "3 de 100 fichas"` e `fase <id> produto em_andamento --nota "amostra pronta"`
2. **Produto final pronto**: confira unidade por unidade a quantidade prometida na ficha (sem duplicata, sem versão de cor contando como unidade) e os 3 bônus.
   `python ferramentas/oferta.py entrega <id> final --nota "100 de 100 conferidas, 3 bônus"`
3. **Entrega verificada**: link de entrega (Drive, área de membros) aberto numa aba anônima ou conta de teste, arquivo abre no celular, comprador consegue acessar tudo.
   `python ferramentas/oferta.py entrega <id> verificada --link <url> --acesso-testado`
Só a entrega verificada libera vender (o revisor bloqueia a publicação sem ela). Depois: `fase <id> produto concluida`.

Conteúdo próprio, nunca copiado da referência. Em saúde/educação/técnico, marque o que precisa de revisão profissional antes de vender.
