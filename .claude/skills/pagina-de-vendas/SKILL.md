---
name: pagina-de-vendas
description: Cria ou refaz a página de vendas (TSL, com espaço pra VSL quando a ficha pedir) a partir do briefing de oferta (Título, Nicho, Comunicação, Entrega, Público, Mecanismo, Diferencial, Planos, Bônus), com cores e visual pensados pro produto e pro público, e confere no navegador (celular, desktop e botão de cada plano). Sai um index.html pronto pra Netlify. Na agência, lê a ficha aprovada, o GPS, as páginas reais do produto, os mockups e os links de checkout da oferta.
---

Consulte `referencias/cinco-classicos.md` nas seções B e D. Retome a promessa da origem, mostre a prova localizável e revise a continuidade até o checkout.

Siga `referencias/producao-hd.md`. Exija no mínimo 1080p nas fontes e nas entregas de qualquer vídeo, inclusive VSL. Apenas cenas geradas com créditos autorizados podem nascer em 720p. A exportação final continua em 1080p ou superior.

Confira a continuidade com o anúncio em `referencias/copy.md` §§5 e 6. Use a tese da ficha na primeira dobra e identifique onde se vê a prova. Guarde o parecer de revisão fora do JSON e da página pública. Em X1 direto não crie uma página por padrão.


# Página de vendas

No projeto resolva a pasta privada com dados.py pasta. Para X1 direto não construa página sem pedido. Para site use --previa enquanto faltarem links ativos, preços ou cadastro. Revise cada plano, o preço riscado, a garantia e as UTMs. A versão final requer moeda da oferta e preços iguais aos da ficha, incluindo popup quando aplicável. Consulte referencias/mercados.md para idiomas além de PT/ES e parâmetros do catálogo. Só publique com autorização expressa após revisão.

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 3 (Página) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

A página não é um molde fixo. Ela segue **o que funciona e se repete** nas 10 páginas analisadas
(`references/analise-10-paginas.md`) e é montada de novo pra cada produto: cores que o público
reconhece, fonte e layout que combinam com o nicho, e só as seções que fazem sentido pra oferta.
Não precisa sair perfeita: o operador ajusta depois se não gostar. Quem monta o HTML é o script;
você decide o conteúdo e o visual no JSON.

## Onde está a skill
Os comandos abaixo usam `S` = pasta desta skill. No repositório da agência: `S=.claude/skills/pagina-de-vendas`
(rodando da raiz do repositório). Instalada como skill da conta: a pasta onde o SKILL.md está. Nada depende de
caminho do PC de origem: fontes, ícones, estilos e paletas ficam dentro da skill; imagens são caminhos relativos ao JSON.

## Dentro da agência (oferta em `ofertas/<id>/`)
Entradas (todas da pasta da oferta, nunca de memória):
- **Ficha aprovada** `05-ficha/ficha.md`: título, nicho, comunicação, entrega, público, mecanismo, diferencial, planos e preços, 3 bônus. Os preços oficiais também estão em `oferta.json > planos`.
- **GPS** `04-gps/gps.md`: as dores contadas e o banco de frases alimentam a seção de dores, o "pra quem é" e o FAQ (palavras do público, sem copiar citação inteira).
- **Linguagem do público** (a mesma pesquisa do GPS, sem nova coleta): `python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl --para tsl`. Use a expressão pra nomear a dor, explicar o mecanismo, demonstrar o uso ou esclarecer objeção; nunca como depoimento (`referencias/linguagem-do-publico.md`).
- **Páginas reais do produto** `06-produto/amostras/` (e `final/`), produzidas e enviadas pelo operador: viram as prévias "por dentro". Imagem real primeiro; card desenhado (ilustrativo, sem fingir ser página do produto) só se não houver, com pendência registrada.
- **Capa** `06-produto/capa/` (do operador) e **mockups** `06-produto/mockups/` (feitos pela agência a partir da capa real).
- **Modelos de estilo e preço** que o operador gosta: `referencias/modelos-de-pagina.md` (escolha 1 ou 2 parecidos com o nicho; onde divergir desta skill, vale a skill).
- **Links** de checkout de cada plano e do pop-up, e pixel: `OFERTA.md` (links `checkout-basico`, `checkout-completo`, `checkout-popup`; recurso `pixel` meta/utmify).

Fluxo:
1. O `copywriter-pagina` escreve `07-pagina/briefing.json` (este formato de JSON) e `07-pagina/copy.md`.
2. O `construtor-de-pagina` (ou você, chamado direto) roda a ponte, que completa links e pixel, trava preço diferente da ficha, gera e confere:
   ```bash
   python $S/scripts/da_oferta.py <id> --conferir          # na raiz do repositório
   ```
   Saída: `07-pagina/site/index.html` + `img/` + `prints/`. Antes do cadastro, use `--permitir-sem-link`.
3. Registrar: `python ferramentas/oferta.py fase <id> pagina concluida` e, depois de publicar, `python ferramentas/oferta.py link <id> --nome pagina --url <url>`.

**Refazer uma página existente** (ex.: "troca só a imagem do topo"): `python ferramentas/oferta.py versao <id> pagina --motivo "<pedido>"`, mude só o que foi pedido no `briefing.json` e rode a ponte de novo. Revisão de copy também consulta a linguagem do público (`--para tsl`). Não rodar mineração, GPS nem criativos.

## Entrada esperada (uso solto, fora da agência)

```
🏷️ TÍTULO  🧭 NICHO / 🔎 SUBNICHO  💬 COMUNICAÇÃO  📦 ENTREGA  👥 PÚBLICO
⚙️ MECANISMO/PROMESSA  ✨ DIFERENCIAL  💰 PLANOS (Básico / Completo)  🎁 BÔNUS
```
Com o briefing completo, não pergunte nada: gere e avise no fim o que ficou pendente. Se vier só
o nome do produto, peça o resto numa mensagem só.

## O que toda página tem (é o que se repete nas 10)

1. **Hero que explica o produto em 3 segundos:** número grande + o que é + promessa, em letra
   grande e 2 cores; uma linha com formato e onde abre; a dor do briefing; o produto em destaque
   (mockup); botão; selos (acesso imediato, abre no celular, garantia).
2. **Faixa de oferta no topo.**
3. **Dores em cenas reais** do público (5 itens) + "se marcou pelo menos 1…".
4. **O material por dentro** (fichas de exemplo ou prints reais).
5. **O que você vai receber** (itens concretos, com quantidade).
6. **Bônus** com valor riscado e GRÁTIS, só no plano maior.
7. **2 planos:** Básico barato sem bônus x Completo com bônus, "De R$ … por".
8. **Garantia** com selo.
9. **FAQ** (serve pra mim? como recebo? diferença entre planos? substitui o profissional?).
10. **Desconto extra no fim:** pop-up ao clicar no Básico.

## O que muda de produto pra produto (decida você)

**Cores (sempre sob medida).** Use `"cores": {"principal": "#…", "destaque": "#…"}` e, se o nicho
pedir, `"fundo_escuro": "#…"`. O script monta a paleta inteira e corrige o contraste sozinho.
Escolha pelo que o público está acostumado a ver ou pelo que o produto representa, não por gosto:
- solda: laranja da faísca + azul do arco, fundo grafite
- costura: rosa framboesa/coral do tecido + amarelo da fita métrica
- elétrica: amarelo de alerta + azul de cabo, fundo quase preto
- mecânica/carro: vermelho ou laranja de oficina + cinza aço
- veterinária: verde-água ou azul clínico + amarelo de pata/brinquedo
- medicina/enfermagem: azul hospitalar + verde de jaleco
- massoterapia/terapias orientais: verde jade + dourado
- religioso católico: azul mariano + dourado; evangélico: azul-marinho + dourado ou vinho
- concurso: azul-marinho de órgão público + amarelo ou verde da bandeira
- contábil/finanças: verde dinheiro ou azul banco + dourado
- confeitaria: chocolate/caramelo + rosa
- crochê/tricô: terracota, mostarda, lilás de lã
- fitness feminino: rosa/pink + lima ou laranja
- música: preto + dourado; infantil/educação: cores primárias alegres
- público mais velho: contraste alto, cores sóbrias, letra grande
Se o operador mandar paleta, marca ou print de referência, use as cores dele.
(As paletas prontas em `scripts/paletas.py` continuam valendo via `"visual": {"paleta": "jade"}`,
mas o padrão é a sob medida.)

**Visual.** Escolha um estilo de partida em `scripts/estilos.py` (prévia em
`references/estilos.jpg`) e mude o que precisar:

| estilo | cara | puxa pra |
|---|---|---|
| `oficina` | condensada, escuro, dividido, cantos retos, faixa listrada | solda, mecânica, elétrica, obra |
| `atelie` | serifa macia, claro, dividido, arredondado | costura, artesanato, confeitaria |
| `clinico` | sem serifa limpa, claro, centralizado | saúde, vet, fisio, nutrição |
| `estudo` | geométrica, claro, dividido | concurso, contábil, direito |
| `impacto` | pôster com letra gigante | renda extra, consertos que dão dinheiro |
| `acolhedor` | serifa clássica, claro, centralizado | religioso, família |
| `palco` | serifa display, escuro | música, arte, moda |
| `netlify` | Poppins caixa-alta, escuro (o das páginas dele) | terapias, app |
| `moderno` | Montserrat Black, escuro, dividido | coringa |

Ajustes em `"visual"`: `fonte_titulo`, `peso_titulo`, `fonte_corpo`, `caixa_alta`, `tema`
(claro/escuro), `hero` (centro/split/poster), `cantos`, `cantos_botao`, `topo`
(solido/listrado/fino). Fontes disponíveis: chaves de `FONTES`. Varie entre ofertas seguidas.

**Seções e ordem.** Além das fixas, use só o que a oferta pede:
- `metodo`: 3 a 6 passos de como se usa o material (quando o mecanismo é um "jeito de fazer")
- `previas`: fichas por dentro (quase sempre)
- `publico`: perfis do briefing
- `conta`: quanto o problema custa x o preço do produto
- `ganhos`: tabela de quanto dá pra ganhar (só produto de renda extra, sempre com ressalva)
- `compativel`: tipos/marcas compatíveis (com aviso de que não há vínculo)
- `depoimentos` e `autor`: só com dados reais
Mude a ordem com `"ordem": [...]` quando fizer sentido (ex.: método logo depois das dores).
Tom de uma seção: `"tons": {"bonus": "accent"}` (dark, dark2, light, white, accent).

## Passo a passo

1. Mapear o briefing (`references/mapa-briefing.md`).
2. Decidir cores, estilo, seções e ordem (acima). Diga ao operador em 1 linha o que escolheu e por quê.
3. Escrever o JSON. Copy pela `references/copy.md` + escrita humanizada (no repositório da agência,
   `referencias/escrita-humanizada.md`; fora dele, o resumo no fim de `references/copy.md`). Moldes: `exemplos/atlas-costura.json`
   (atelie, claro, método antes das prévias) e `exemplos/guia-mig-mag.json` (oficina, escuro).
4. **Imagens no ChatGPT do operador** (`references/imagens-chatgpt.md`): mockup do produto,
   4 a 6 páginas internas e as capas dos bônus. Mostre a estimativa (quantas imagens, conta no
   limite do plano dele, ~1 min cada) e espere o ok. Gere no ChatGPT do navegador logado do operador
   (`privado/config.json > operador.navegador_logado`; precisa da sessão dele), baixe com
   `scripts/baixar_chatgpt.js`, traga da pasta Downloads com `device_stage_files` e ponha os
   caminhos no JSON. O build converte pro formato mais leve (WebP quase sempre) e salva em `img/`.
   Se ele preferir sem imagens, o script desenha tudo em CSS.
5. Gerar e conferir:
   ```bash
   S=<pasta desta skill>
   python3 $S/scripts/build.py oferta.json saida/<slug>
   python3 $S/scripts/conferir.py saida/<slug>/index.html   # prints + erros + destino de cada botão de plano
   ```
   Olhe os prints (fatie o do celular em pedaços de ~2400px). Confira: dá pra entender o que
   está sendo vendido só pelo hero; mockup aparece no celular; nada cortado; preço igual nos
   3 lugares; contraste ok. O `conferir.py` sai com erro se houver erro de console, rolagem lateral,
   botão de plano sem link de checkout ou pop-up do Básico que não abre.
6. Entregar: a pasta (`index.html` + `img/`) zipada (SendUserFile) + publicar como artifact
   com todos os arquivos pra ele ver. Listar o que falta
   (links do Básico, Completo e pop-up; `rastreio.meta_pixel_id` e `rastreio.utmify_pixel_id`; imagens reais se tiver).
   Subir: arrastar a pasta em app.netlify.com/drop. Se ele pedir mudança, edite o JSON e gere de novo.

## Regras fixas

- **Plano Básico.** O card termina no botão de compra em todas as telas. Depoimentos, contagens e pop-up de vendas exigem dados reais. Simulação de público não é prova de compra.
- **"De R$" honesto:** Básico + soma dos valores dos bônus (padrão R$ 27,00 cada).
- **Pop-up do Básico:** Completo ~R$ 10 mais barato (29,90 → 19,90; 24,90 → 17,90), com link próprio.
- **Garantia** padrão 30 dias; troque `garantia.dias` se o checkout usar 7.
- **Faixa do topo.** Siga a ficha e, no projeto, a seção de escassez de `referencias/laboratorio.md`. Em `topbar.texto` escreva um benefício permanente no idioma da oferta. O legado `data_de_hoje` usa uma faixa neutra. Revise textos manuais, bônus, CTAs, checkout e pop-up para eliminar prazos móveis.
- Apenas com condição real confirmada, acrescente `topbar.prazo` com `aprovado` booleano verdadeiro, `beneficio` (ex.: “Kit extra incluído”), `inicio` e `fim` em ISO 8601 com minutos e deslocamento UTC coerente com `fuso` IANA na raiz, `fonte` (referência privada sem chave) e `apos` (o que muda no provedor). Para idiomas além de pt/es/en, informe também `ate` traduzido. Sem confirmação omita o objeto inteiro. Não preencha aprovação por conta própria.
- A faixa usa o relógio do aparelho entre início inclusivo e fim exclusivo. Sem JavaScript exibe o benefício permanente. Ela não altera preços, estoque ou direitos. Antes de publicar, confira a condição no provedor e o destino após o vencimento. Use algo permanente se a página ou o checkout não puder acompanhar a mudança.
- Não prometer entregável fora do briefing. Nicho técnico/saúde: FAQ diz o que não substitui.
- Imagens: caminho local (do ChatGPT) vira `img/*.webp` otimizado; URL externa passa direto.
  Sem imagem, o script desenha mockup, capas dos bônus e selo em CSS/SVG.
- **UTMs e InitiateCheckout (toda página):** o script passa as UTMs da URL (`utm_*`, `src`, `sck`, `fbclid`) pra todo link de checkout, inclusive o "não, obrigado" do pop-up, que é um link de verdade pro checkout (assim a Utmify em "Contém URL pay.hotmart.com" também pega). O clique pro checkout espera 600 ms antes de abrir, pra o InitiateCheckout (fbq e Utmify) sair no iPhone/Safari. Não troque esses links por botão nem por `location.href` direto.
- **Pixel da Meta:** `"rastreio": {"meta_pixel_id": "…"}` põe PageView e ViewContent na carga e InitiateCheckout
  quando a pessoa vai pro checkout (o clique no Básico só conta depois do pop-up). Utmify: `utmify_pixel_id`.
- **Idioma:** `"idioma": "es-MX"` (ou `"es"`) troca todos os textos fixos da página (selos, garantia, pop-up, data do topo, `lang`) pra espanhol; padrão `pt-BR`. Na agência, a ponte preenche pelo idioma da oferta. Toda copy do JSON vai no idioma do mercado (`referencias/escrita-humanizada.md` > 7).
- **Garantia:** a página e o checkout mostram o mesmo número de dias. Vale o da ficha; sem ficha, `privado/config.json > checkout.garantia_dias`; sem nada, pergunte (os modelos do operador usam selo de 30 dias; o cadastro padrão era 7).
- **Valores fora do Brasil:** o "De" é a soma real (Básico + valor de cada bônus). Em MXN ou US$, o valor de cada bônus vem da ficha; não converta o R$27 por conta própria.
- Mudou esta skill? Se `privado/config.json > google_drive.backup_skills.ativo` for true, suba o .zip da skill na pasta indicada e anote no doc "LEIA PRIMEIRO" (ids no config); senão, pule.
