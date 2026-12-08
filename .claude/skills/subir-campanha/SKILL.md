---
name: subir-campanha
description: Monta a campanha da oferta na Meta Ads como RASCUNHO, pelo conector da Meta (Meta MCP), usando o pacote 11-campanha/anuncios.json e o padrão que o operador configurou uma vez no chat. Nunca publica nem ativa nada: o operador revisa e publica no Gerenciador. Use para "sobe a campanha pra mim", "deixa a campanha em rascunho na Meta", "monta o rascunho da 1-1-1", "cria o rascunho da escala", "configura meu padrão de campanha".
---
# Subir campanha (só rascunho)

**Regra de ouro: tudo fica em RASCUNHO na Meta.** Nunca chame `ads_activate_entity`, nunca mude status pra ACTIVE, nunca publique, mesmo que o operador peça pelo chat ("publica", "ativa"): responda que publicar é com ele no Gerenciador (Rascunhos → revisar → Publicar). Se uma ferramenta de criação devolver status diferente de `DRAFT` (conta sem modo rascunho, objeto criado ao vivo), pare na hora, não crie mais nada e avise o operador o que foi criado e em que status (ao vivo fica PAUSADO, sem gasto).

## 1. Padrão de campanha (configurado uma vez)
Fica em `privado/config.json > meta_ads.padrao_campanha` (modelo em `config/privado.exemplo.json`). Se estiver vazio ou incompleto, pergunte **tudo numa mensagem só**, sugerindo o padrão da agência (`referencias/trafego.md`), grave a resposta no arquivo e não pergunte de novo. Campos:
- `conta` (apelido e id, ex. CA1 → act_...), `pagina_id`, `instagram_id` (opcional), `pixel_id`
- `estrutura` padrão do teste: `CBO 1-1-1` (padrão) ou `ABO 1-N-1` / outra
- `objetivo`: `OUTCOME_SALES`; `evento`: `PURCHASE` (ou o evento liberado no pixel novo, ex. `INITIATE_CHECKOUT`)
- `orcamento_diario` por campanha (CBO) ou por conjunto (ABO), na moeda da conta
- `paises`, `idade_min`, `genero` (padrão: só país, público aberto, Advantage+ público e posicionamentos)
- `botao` (padrão `LEARN_MORE` ou o da oferta), `utms` (padrão Utmify de `referencias/trafego.md`)
- `nomenclatura` (vazio = a padrão abaixo)
- `ia_divulgacao` (OPT_IN/OPT_OUT: se os criativos usam mídia gerada por IA; decisão do operador)
Por oferta, o que a ficha ou o `11-campanha/plano-de-midia.md` disserem vale sobre o padrão. Mudança pedida no chat ("agora o padrão é ABO 1-5-1, R$30") atualiza o arquivo.

## 2. Nomenclatura
Se o operador não deu nome, use exatamente:
`[conta] - [nome da campanha] - [nº do ad] - [tipo] - [data dd/mm]`
- conta: apelido sem espaço (`CA1`)
- nome da campanha: fácil de identificar, em maiúsculas: `AD TESTE`, `PRE ESCALA`, `ESCALA`, ... (padrão: `AD TESTE` pra teste de criativo)
- nº do ad: `ad01`, `ad02`... na ordem do `anuncios.json` (na 1-1-1, um por campanha; com vários ads na mesma campanha, `ad01-ad05`)
- tipo: `CBO 1-1-1`, `ABO 1-10-1`, `CBO 1-1-5`... (campanha-conjuntos-anúncios)
- data: dia da montagem, `dd/mm`
Exemplo: `CA1 - AD TESTE - ad01 - CBO 1-1-1 - 06/12`.
Conjunto: mesmo nome da campanha + ` - CJ01`. Anúncio: o `id` do pacote (ex.: `A1-G2`), porque é ele que liga a leitura ao criativo e à copy.

## 3. Antes de criar (sem gastar nada)
1. Ache a oferta (`python ferramentas/oferta.py encontrar "<termo>"`) e confira o pacote: `python ferramentas/montagem.py <id>`. Sem `11-campanha/anuncios.json` ou com algo bloqueado (arquivo, link da página, botão), peça ao `gestor-de-trafego` o pacote primeiro.
2. `ads_get_ad_accounts` (moeda, `currency_offset`, `min_daily_budget`), `ads_get_ad_account_pages`, `ads_get_datasets` (pixel). Confira se a conta/página/pixel do padrão existem.
3. Mostre ao operador um resumo curto e espere o "pode": conta, nº de campanhas/conjuntos/anúncios, nomes, orçamento diário de cada e **custo do teste** (nº de campanhas × orçamento × 3 dias), país, evento, e que vai ficar tudo em rascunho.

## 4. Criar o rascunho (conector Meta)
Mesmo `client_conversation_id` em todas as chamadas, `advertiser_job: create_and_launch_new_ads`, `hide_ui: true`.
1. **Mídia:** cada `arquivo` do pacote vai pra conta: `ads_create_upload_url` → enviar o arquivo como a ferramenta descreve → `ads_finalize_upload` (ou `ads_creative_upload_media` com URL pública). Vídeo: espere `ads_get_ad_videos` dizer `ready`. Mídia que já subiu nesta oferta (anotada em `rascunho-meta.json` como `image_hash`/`video_id`) é reaproveitada, não sobe de novo.
2. **Campanha:** `ads_create_campaign` com o nome da nomenclatura, `objective`, `buying_type: AUCTION`, `special_ad_categories: "[]"`; CBO → `campaign_daily_budget` (valor × `currency_offset`); ABO → sem orçamento na campanha.
3. **Conjunto:** `ads_create_ad_set` com `promoted_object` `{"pixel_id": "...", "custom_event_type": "<evento>"}`, `optimization_goal: OFFSITE_CONVERSIONS`, `billing_event: IMPRESSIONS`, `destination_type: WEBSITE`, `targeting` só com `geo_locations` (e idade mínima do padrão; sem interesses inventados). ABO → `daily_budget` aqui.
4. **Criativo:** `ads_create_creative` com `page_id`, `instagram_user_id`, mídia, `primary_texts`/`headlines`/`descriptions` (texto exato do pacote), `link_url` = destino, `call_to_action_type`, `url_tags` = UTMs, `self_ai_disclosure` do padrão.
5. **Anúncio:** `ads_create_ad` com `{"creative_id": "..."}` e o nome = id do pacote.
6. Depois de cada criação confira `status: DRAFT` e `active_errors`. Erro bloqueante: corrija com `ads_update_entity` (continua rascunho). Nunca `ads_activate_entity`.
7. 1-1-1 com N criativos = repita 2 a 5 por anúncio (N campanhas). ABO 1-N-1 = 1 campanha, N conjuntos. 1-1-N = 1 campanha, 1 conjunto, N anúncios.

## 5. Registro e resposta
- Grave em `ofertas/<id>/11-campanha/rascunho-meta.json`: data, conta, e por campanha/conjunto/anúncio o nome, o id e o status (DRAFT), mais `image_hash`/`video_id` usados.
- Vincule cada campanha pra leitura depois: `python ferramentas/oferta.py campanha <id> --id <id da campanha> --nome "<nome>" --conta "<conta>"`.
- `python ferramentas/oferta.py fase <id> montagem concluida --nota "rascunho na Meta: <n> campanhas, aguardando o operador publicar"`.
- Resposta em até 6 linhas: o que ficou em rascunho (nomes), custo do teste, erros que sobraram e: "Está em Rascunhos no Gerenciador. Revise e clique em Publicar quando quiser. Eu não publico."
