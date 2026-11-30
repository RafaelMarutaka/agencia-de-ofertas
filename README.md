# Agência de Ofertas

Uma agência de 15 agentes no Claude Code que leva uma oferta low ticket da mineração até a campanha da Meta Ads em rascunho, para X1 (WhatsApp/Leona) e Direct (página + checkout).

## Como usar
1. Suba esta pasta como repositório no seu GitHub (privado).
2. No Claude Code, aba **Projetos** → **Novo projeto** → aponte pra esse repositório.
3. Peça, por exemplo:
   - `/nova-oferta minera atlas visual de fisioterapia pro México, X1 e Direct`
   - `/nova-oferta https://link-do-concorrente`
   - `/minerar devocional e oração, Brasil`
4. Você só é chamado em 3 momentos:
   - **Parada 1:** escolher uma das 3 melhores ideias
   - **Parada 2:** aprovar a ficha da oferta (preço, escada, canal)
   - **Parada 3:** autorizar o cadastro do produto e a criação do flow
   A campanha sai sempre pausada. Você publica quando quiser.

## A equipe
| # | Agente | Faz | Salva em |
|---|---|---|---|
| 1 | minerador | caça ofertas na Biblioteca da Meta com a lista de palavras-chave | `_mineracao/` |
| 2 | analista-de-oferta | raio-x da referência pelos 6 pilares | `raio-x.md` |
| 3 | gerador-de-ideias | 10 propostas modeladas + top 3 | `ideias.md` |
| 4 | pesquisador-de-publico | dores, desejos, linguagem real, objeções | `publico.md` |
| 5 | estrategista-de-oferta | ficha: produto, preço, escada, canal, ângulos | `ficha.md` |
| 6 | produtor-do-material | estrutura, amostras e mockups do produto | `produto/` |
| 7 | copywriter-anuncio | ganchos, narração, texto principal | `copy-anuncios.md` |
| 8 | copywriter-pagina | copy da página e VSL | `pagina-copy.md`, `vsl.md` |
| 9 | construtor-de-pagina | página HTML pronta com pixel | `pagina/` |
| 10 | cadastro-de-produto | produto, bump e upsell na Wiapy/Hotmart | `status.md` |
| 11 | montador-x1 | flow na Leona a partir dos seus templates | `x1-mensagens.md` |
| 12 | criativos | vídeos e imagens pelo método Bia Feldman | `criativos/` |
| 13 | gestor-de-campanha | campanha de teste na Meta Ads, pausada | `campanha.md` |
| 15 | pesquisador-organico | acha vídeos que estouraram no TikTok/Reels, baixa sem marca d'água e extrai os fundos que funcionam | `organico.md` |
| 14 | revisor | confere tudo antes da entrega | `revisao.md` |

Ordem: 1 → 2 → 3 → (você escolhe) → 4 → 5 → (você aprova) → 6, 7, 8, 10, 11, 15 em paralelo → (você autoriza) → 9, 10, 11, 12 em paralelo → 13 → 14.

## Antes de usar, confira
- **Conectores** ligados na sua conta: Meta Ads, Leona, Wiapy, Google Drive, ElevenLabs (voz dos criativos), Utmify, Higgsfield (opcional). Pro ChatGPT, o Google Flow e o TikTok, o agente usa o Brave logado na sua conta, e o yt-dlp (ou o Rafa Downloader) pra baixar sem marca d'água. Sem algum deles, o agente correspondente prepara tudo e te passa o passo a passo.
- **Suas skills** (arquiteto-de-copy, arquiteto-vsl, gerador-de-criativos-bia-feldman, base-gerador-de-criativos, base-gerador-de-criativos-latam, modelador-de-oferta-x1) precisam estar disponíveis no Claude Code. Se não aparecerem nas threads do Projeto, copie as pastas delas pra `.claude/skills/` deste repositório.
- **Templates da Leona** em `referencias/templates-leona.md`: confira se os ids continuam certos.

## Ferramentas extras recomendadas (instalar no Claude Code)
| Repositório | Pra quê | Usado por | Instalar |
|---|---|---|---|
| blader/humanizer | 2ª passada anti "cara de IA" na copy | revisor, copywriters | `/plugin marketplace add blader/humanizer` e `/plugin install humanizer@humanizer` |
| heygen-com/hyperframes | montar e legendar os criativos em vídeo (já é o motor das suas skills base-gerador-de-criativos) | criativos | `claude plugin marketplace add heygen-com/hyperframes` e `claude plugin install hyperframes@hyperframes` |
| microsoft/playwright-cli | navegar sites gastando menos tokens (Biblioteca de Anúncios, páginas de concorrentes, testar a página no celular) | minerador, analista, construtor-de-pagina | `npm install -g @playwright/cli@latest` e `playwright-cli install --skills` |
| googleworkspace/cli | opcional: mexer no Drive/Sheets por linha de comando (entregável no Drive, planilha de testes) | produtor-do-material | `npm install -g @googleworkspace/cli` + login OAuth |

Não incluí `addyosmani/agent-skills`: é pra engenharia de software (testes, deploy, code review), não ajuda na criação de oferta.

## Referências
- `referencias/palavras-chave-mineracao.md`: lista LowSpy (Fernando Oliveira PRO), com equivalentes em espanhol
- `referencias/metodo-6-pilares.md`: aponta pro PDF do Gerador de Ideias PRO no seu Drive (material pago, fica fora do repositório público)
- `referencias/escrita-humanizada.md`: roteiro anti "cara de IA"
- `referencias/templates-leona.md`: templates de flow
- `referencias/modelos-de-pagina.md`: suas 12 páginas de referência, o padrão de estrutura, CTAs, mockups e preços
- `referencias/video-ia-economia.md`: Higgsfield e Google Flow com economia (estimativa de créditos antes de gerar, 720p, até 15 s por cena, cenas coringa, Seedance só pra UGC)
- `referencias/imagens-chatgpt.md`: como gerar mockups e imagens no seu ChatGPT

Skills usadas nos criativos: `filmes-em-codigo` (fundos e cenas animadas) e as de criativos da Bia Feldman.

## Licença
MIT (ver `LICENSE`), válida pro que é do Rafael. `referencias/palavras-chave-mineracao.md` é baseado em material de Fernando Oliveira PRO (LowSpy / LowticketPRO) e continua sendo dele; não entra na licença MIT.
