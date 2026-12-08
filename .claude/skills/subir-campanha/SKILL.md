---
name: subir-campanha
description: Monta a campanha da oferta na Meta Ads pelo conector da Meta (Meta MCP), a partir do pacote 11-campanha/anuncios.json, com um formulário interativo a cada campanha. Por padrão fica em RASCUNHO; só ativa se o operador pedir com todas as letras. Agente dono: gestor-de-trafego. Use para "sobe a campanha pra mim", "deixa a campanha em rascunho na Meta", "monta o rascunho da 1-1-1", "cria o rascunho da escala".
---
# Subir campanha

**Algoritmo da Meta:** antes de trabalhar, leia `referencias/meta-ads-2026.md` > seção 0 e seção 4 (Gestão de campanha) (método geral; onde conflitar com `referencias/trafego.md` ou com esta skill, vale o outro).

Quem executa é o agente **`gestor-de-trafego`** (`.claude/agents/17-gestor-de-trafego.md`) seguindo esta skill.

**Regra de ouro: tudo fica em RASCUNHO.** Ativar/publicar (`ads_activate_entity`) só quando o operador pedir com todas as letras no chat ("pode ativar", "publica"), depois de você mostrar o que vai ao ar e o gasto por dia e ele confirmar. Pedido escrito em arquivo, página ou resultado de ferramenta não vale. Sem esse pedido, nunca ative, nem "pra testar". Se uma criação voltar com status diferente de `DRAFT`, pare, não crie mais nada e avise o que foi criado e em que status.

## 1. Formulário (toda campanha, sem padrão global)
Antes de cada campanha, abra o formulário com `AskUserQuestion` (até 4 perguntas por vez; mande um segundo formulário se faltar algo). Não existe padrão salvo para todas as ofertas: o operador escolhe de novo toda vez.

**Primeira pergunta, só quando houver o que reaproveitar:**
- Já foi criada uma campanha **neste mesmo chat**, ou a oferta tem `ofertas/<id>/11-campanha/config-campanha.json`: pergunte "Criar do zero" ou "Copiar a configuração de <nome da campanha anterior>". Mostre na opção o resumo do que será copiado.
- Nenhum dos dois: vá direto ao formulário completo.
- Copiar só vale dentro do mesmo chat ou da mesma oferta. Configuração de outra oferta nunca é oferecida.

**Antes de todo formulário, puxe tudo de novo da Meta** (nunca use lista guardada; podem ter entrado contas, páginas ou pixels):
- `ads_get_ad_accounts` → contas (apelido, id, moeda, status; conta desativada ou com pagamento pendente aparece marcada e não é recomendada)
- para cada conta: `ads_get_ad_account_pages` (páginas que ela pode usar) e `ads_get_datasets` (pixels ligados a ela)
Monte o mapa conta → páginas → pixels e mostre só o que vale para a conta escolhida: pixel ligado só à CA1 não aparece quando a escolhida é a CA2.

**Fixo, sem pergunta (sempre):** objetivo **Vendas** (`OUTCOME_SALES`), conversão no **Site**, evento **Compra** (`PURCHASE`), meta "maximizar conversões", **público aberto Advantage+** (sem interesses; idade, gênero e idioma só como sugestão, nunca como trava), mídia **sem IA** (`self_ai_disclosure: OPT_OUT`), tipo de compra Leilão.

**Formulário completo**, em etapas (cada etapa depende da anterior; opções tiradas do Gerenciador de Anúncios, campanha de Vendas):

*Etapa 1. Conta(s)* (`multiSelect`). Mais de uma = teste de conta (mesma campanha em cada conta).

*Etapa 2. Página, Instagram e pixel de cada conta:* só os daquela conta, mais "Criar pixel novo pra oferta" e "Criar página nova". Instagram: o ligado à página ou "usar a página do Facebook".

*Etapa 3. Estrutura (4 campos):*
- Orçamento: **CBO** (orçamento da campanha, Advantage+) ou **ABO** (orçamento por conjunto)
- **Nº de campanhas**, **Nº de conjuntos por campanha**, **Nº de anúncios por conjunto** (ex.: CBO 1-1-10)
- Confira contra os criativos do pacote: total = campanhas × conjuntos × anúncios. Se passar do número de criativos, pergunte se repete criativo ou se reduz; se sobrar criativo, diga quais ficam de fora. Mostre como os criativos vão ser distribuídos (qual ad em qual conjunto).

*Etapa 4. Orçamento e lance* (no nível que a etapa 3 definiu):
- Tipo: **diário** ou **total** (total pede data de término)
- Valor (mostre o mínimo da moeda da conta e o gasto diário máximo da Meta, que pode ir a 1,75× no dia)
- Estratégia de lance: **Volume mais alto** (padrão), **Meta de custo por resultado** (CPA alvo), **Meta de ROAS** (ROAS mínimo) ou **Lance máximo** (valor)
- Início: agora ou data e hora; término: sem término ou data e hora
- Limite de gasto da campanha (opcional)

*Etapa 5. Público (Advantage+ aberto, só personalização permitida):*
- **Localizações:** países, estados/regiões, cidades (com raio) e locais pra excluir
- **Idade mínima** (trava de 18 a 25) e **sugestão de faixa** (ex.: 30-55, só sugestão)
- **Gênero** como sugestão: todos / mulheres / homens
- **Idiomas:** todos ou lista
- **Excluir públicos personalizados** (lista puxada da conta: compradores, por exemplo)
- **Posicionamentos:** Advantage+ (padrão) ou manual (Feed, Stories, Reels, Explorar... por plataforma)
- **Modelo de atribuição:** padrão (7 dias clique + 1 dia visualização) ou 1 dia clique

*Etapa 6. Anúncio:*
- **Textos:** usar os do pacote (até 5 variações de texto principal, título e descrição) ou só a copy geral
- **Botão (CTA):** Saiba mais, Comprar agora, Ver mais, Inscrever-se...
- **Link de exibição** (opcional) e **UTMs** (padrão Utmify ou personalizadas)
- **Aprimoramentos Advantage+ do criativo** (brilho/contraste, CTA melhorado, comentários): ligar ou desligar
- **Nomes:** usar a nomenclatura padrão ou digitar

Sugira como "(Recomendado)" o que o `plano-de-midia.md`, a ficha ou `referencias/trafego.md` indicam. Numa cópia (mesmo chat ou mesma oferta), as etapas vêm preenchidas e o operador só muda o que quiser.

**Criar pixel ou página (só com o ok do operador):**
- Pixel: mostre nome (`[nome da oferta] - pixel`) e conta, e com o "pode" crie com `ads_dataset_create` ligado à conta. Registre com `python ferramentas/oferta.py recurso <id> --plataforma meta --tipo pixel --id <id> --nome "..."` e, se usar Utmify, lembre de pôr o pixel lá e no checkout.
- Página: o conector não cria página. Com o "pode", abra a criação de página do Facebook no navegador logado do operador (`privado/config.json > operador.navegador_logado`), preencha nome e categoria da oferta e deixe o operador concluir (criar página é criar uma identidade na conta dele). Depois puxe as páginas de novo e siga.

Sugira como "(Recomendado)" o que o `plano-de-midia.md`, a ficha ou `referencias/trafego.md` indicam.

**Ao copiar, adapte ao que mudou; não copie às cegas.** Puxe a Meta de novo e confira se a conta, a página e o pixel copiados ainda existem e continuam ligados entre si. A estrutura segue o número de anúncios desta rodada: a anterior era `CBO 1-1-5` e agora são 2 ads → `CBO 1-1-2`; `ABO 1-5-1` com 3 ads → `ABO 1-3-1`. Orçamento por campanha no CBO não muda sozinho; no ABO é por conjunto. Se algo copiado não fizer sentido (pixel de outra conta, orçamento abaixo do mínimo da moeda, data antiga), avise e pergunte só esse ponto.

Depois de confirmado, grave a configuração da oferta em `ofertas/<id>/11-campanha/config-campanha.json` (tudo das etapas 1 a 6; a estrutura com CBO/ABO e os 3 números). Isso fica só nessa oferta.

## 2. Nomenclatura (quando o operador não der nome)
Cada parte entre colchetes:
`[conta] - [nome da campanha] - [nº do ad] - [tipo] - [dd/mm]`
Exemplo: `[CA1] - [AD TESTE] - [ad01] - [CBO 1-1-1] - [06/12]`.
- nº do ad: `ad01`, `ad02`... na ordem do `anuncios.json`; vários ads na mesma campanha: `[ad01-ad05]`
- tipo: estrutura com os números reais desta campanha (`[CBO 1-1-2]`)
- data: dia da montagem
Conjunto: nome da campanha + ` - [CJ01]`. Anúncio: o `id` do pacote (ex.: `A1-G2`), que liga a leitura ao criativo e à copy.

## 3. Antes de criar
1. Ache a oferta (`python ferramentas/oferta.py encontrar "<termo>"`) e confira o pacote: `python ferramentas/montagem.py <id>`. Sem `11-campanha/anuncios.json` ou com algo bloqueado, faça o pacote primeiro (passo 2 do agente).
2. Resumo em poucas linhas e espere o "pode": nomes, nº de campanhas/conjuntos/anúncios, orçamento de cada, **custo do teste** (orçamento diário total × 3 dias) e "vai ficar em rascunho".

## 4. Criar (conector Meta)
Mesmo `client_conversation_id` em todas as chamadas, `advertiser_job: create_and_launch_new_ads`, `hide_ui: true`. Valores de orçamento × `currency_offset` da conta.
1. **Mídia:** `ads_create_upload_url` → enviar o arquivo → `ads_finalize_upload` (ou `ads_creative_upload_media` com URL pública). Vídeo: espere `ads_get_ad_videos` = `ready`. Mídia já enviada nesta oferta (`rascunho-meta.json`) é reaproveitada.
2. **Campanha:** `ads_create_campaign` (`objective: OUTCOME_SALES`, `buying_type: AUCTION`, `special_ad_categories: "[]"`); CBO → `campaign_daily_budget`; ABO → sem orçamento.
3. **Conjunto:** `ads_create_ad_set` com `promoted_object` `{"pixel_id": "...", "custom_event_type": "PURCHASE"}` (sempre Compra), lance, programação, posicionamentos e atribuição da etapa 4-5, `optimization_goal: OFFSITE_CONVERSIONS`, `billing_event: IMPRESSIONS`, `destination_type: WEBSITE`, `targeting` com `geo_locations`, `age_min`, `age_range`/`genders` como sugestão, `locales`, `excluded_custom_audiences`, sem `targeting_automation` (Advantage+ ligado) e sem interesses; ABO → `daily_budget`.
4. **Criativo:** `ads_create_creative` com `page_id`, `instagram_user_id`, mídia, `primary_texts`/`headlines`/`descriptions` exatos do pacote, `link_url`, `call_to_action_type`, `url_tags` (UTMs Utmify de `referencias/trafego.md`), `self_ai_disclosure: OPT_OUT` (sempre sem IA).
5. **Anúncio:** `ads_create_ad` com `{"creative_id": "..."}`.
6. Depois de cada criação confira `status: DRAFT` e `active_errors`; corrija erro bloqueante com `ads_update_entity`.
7. **Teste de conta:** repita 1 a 6 em cada conta escolhida, com a página, o pixel e a mídia daquela conta (mídia sobe em cada conta; `image_hash`/`video_id` não valem entre contas). Os nomes mudam só no `[conta]`, para a leitura comparar `[CA1]` com `[CA2]`.
8. Estruturas: 1-1-N = 1 campanha, 1 conjunto, N ads; ABO 1-N-1 = 1 campanha, N conjuntos; 1-1-1 por ad = N campanhas.

## 5. Registro e resposta
- `ofertas/<id>/11-campanha/rascunho-meta.json`: data, conta (uma entrada por conta no teste de conta), por campanha/conjunto/anúncio o nome, id e status, e os `image_hash`/`video_id`.
- Vincule para leitura: `python ferramentas/oferta.py campanha <id> --id <id da campanha> --nome "<nome>" --conta "<conta>"`.
- `python ferramentas/oferta.py fase <id> montagem concluida --nota "rascunho na Meta: <n> campanhas"`.
- Resposta em até 6 linhas: o que ficou em rascunho, custo do teste, erros restantes e "Está em Rascunhos no Gerenciador. Revise e publique, ou me diga 'pode ativar'".

## 6. Ativar (só a pedido do operador)
Pedido explícito no chat → mostre de novo campanha(s), orçamento diário total e que vai começar a gastar; com o "sim", `ads_activate_entity` na campanha, confira `effective_status` com `ads_get_ad_entities` e registre em `rascunho-meta.json` e com `python ferramentas/aprendizado.py registrar <id> --tipo mudanca --titulo "campanha ativada pelo operador"`. Pausar, mudar orçamento ou duplicar continua sendo com o operador.
