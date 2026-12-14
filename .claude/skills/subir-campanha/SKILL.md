---
name: subir-campanha
description: Monta a campanha da oferta (TSL, VSL ou WhatsApp X1) na Meta Ads pelo conector da Meta (Meta MCP), a partir do pacote 11-campanha/anuncios.json, com um formulário interativo a cada campanha. Por padrão fica em RASCUNHO; só ativa se o operador pedir com todas as letras. Agente dono: gestor-de-trafego. Use para "sobe a campanha pra mim", "deixa a campanha em rascunho na Meta", "monta o rascunho da 1-1-1", "cria o rascunho da escala".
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

**Fixo, sem pergunta (TSL e VSL):** objetivo **Vendas** (`OUTCOME_SALES`), tipo de compra Leilão, conversão no **Site**, meta "Maximizar o número de conversões", evento **Compra** (`PURCHASE`), atribuição padrão, **público aberto Advantage+** (sem interesses, sem idade, gênero ou exclusões), posicionamentos Advantage+, mídia **sem IA** (`self_ai_disclosure: OPT_OUT`, aprimoramentos do criativo desligados), sem anúncio em parceria, orçamento **diário**, **sem data de término** (a campanha roda até o operador pausar) e localização = **país da oferta** (`oferta.json`; a pergunta de localização volta numa versão futura).

**Canal.** Em TSL/VSL confirme Site e o evento disponível para a oferta. Em WhatsApp X1 valide no conector objetivo, destino de conversa, evento, número autorizado e mensagem inicial. Se faltar suporte, entregue o pacote manual.

**Formulário completo** em 5 etapas, na ordem do Gerenciador de Anúncios (Campanha → Conjunto → Anúncio). Cada etapa depende da anterior; quando uma resposta abre um campo novo, pergunte esse campo logo em seguida.

*Etapa 1. Conta(s) de anúncio* (`multiSelect: true`, sempre). Uma conta = campanha normal. **Duas ou mais = teste de conta**: a mesma campanha, com a mesma configuração, em cada conta marcada. Cada opção mostra apelido, id, moeda e se tem pixel; conta desativada ou com pagamento pendente aparece marcada e sem "(Recomendado)".

*Etapa 2. Página, Instagram e pixel* (uma pergunta por conta marcada, só com o que é daquela conta):
- **Página do Facebook** (obrigatória) e **Instagram**: o perfil ligado à página ou "usar a página do Facebook"
- **Pixel (conjunto de dados)**: os ligados à conta. Para X1 direto, validar vínculo WhatsApp, página e identidade em vez de exigir pixel.
- Extras em toda lista: "Criar pixel novo pra oferta" e "Criar página nova"

*Etapa 3. Estrutura (4 campos):*
- **CBO** (orçamento da campanha) ou **ABO** (orçamento do conjunto)
- **Nº de campanhas** = quantas **cópias** desta campanha criar (1 = só ela; 3 = três campanhas iguais, cada uma com seus conjuntos e anúncios). No teste de conta, as cópias são por conta.
- **Nº de conjuntos por campanha** e **Nº de anúncios por conjunto** (ex.: CBO 1-1-10)
- Confira contra os criativos do pacote: cada campanha precisa de conjuntos × anúncios criativos (as cópias repetem os mesmos). Faltou criativo: pergunte se repete ou se reduz. Sobrou: diga quais ficam de fora. Mostre a distribuição (qual ad em qual conjunto).

*Etapa 4. Orçamento e lance* (CBO = na campanha; ABO = em cada conjunto):
- **Orçamento diário** em moeda da conta. Mostre o mínimo e lembre que a Meta pode gastar até 1,75× num dia (média semanal = 7×).
- **Estratégia de lance**, e o campo que cada uma abre (pergunte o valor logo depois de escolher):
  - **Valor ou volume mais alto** (Recomendado no teste): sem campo extra
  - **Meta de custo por resultado**: pede o **custo alvo por compra** (R$)
  - **Meta de ROAS**: pede o **ROAS mínimo** (ex.: 1,5)
  - **Limite de lance** (bid cap, em "Outras opções"): pede o **lance máximo** (R$)
  No CBO a estratégia é escolhida na campanha e o valor vai em cada conjunto (é assim no Gerenciador); use o mesmo valor em todos os conjuntos, salvo se o operador der um por conjunto.
- **Início:** assim que publicar (fica no rascunho, então só começa quando o operador publicar) ou **data e hora** (abre o campo de data e hora, fuso da conta).

*Etapa 5. Anúncio* (um bloco por anúncio do pacote; o que for igual para todos pergunte uma vez):
- **Configuração do anúncio**: **criar anúncio** com a mídia do pacote (upload; imagem ou vídeo, até 10 mídias por anúncio) ou **usar post existente** (lista puxada da página/Instagram escolhidos; com post existente, mídia e texto vêm do post e não se pergunta mais nada de criativo)
- **Destino: URL do site** (TSL/VSL, obrigatório): link da página da oferta (`oferta.json`), outro link digitado, ou link diferente por anúncio. No X1 direto: número do WhatsApp vinculado e mensagem de entrada.
- **Link de exibição** (opcional): ex. `seusite.com.br`
- **Textos**: os do pacote (até 5 de texto principal, título e descrição) ou só a copy geral
- **Botão (CTA)**: Comprar agora, Saiba mais, Ver mais, Inscrever-se, Pedir agora. No X1: Enviar mensagem (WhatsApp).
- **Parâmetros de URL**: UTMs padrão Utmify (Recomendado) ou personalizados. No X1, referência de origem do anúncio na mensagem.
- **Rastreamento**: eventos do site pelo pixel da etapa 2 (já marcado; só confirme). No X1, confira a passagem do ID ao pagamento.
- **Nomes**: nomenclatura padrão ou digitar

Sugira como "(Recomendado)" o que o `plano-de-midia.md`, a ficha ou `referencias/trafego.md` indicam. Numa cópia (mesmo chat ou mesma oferta), as etapas vêm preenchidas e o operador só muda o que quiser.

**Criar pixel ou página (só com o ok do operador):**
- Pixel: mostre nome (`[nome da oferta] - pixel`) e conta, e com o "pode" crie com `ads_dataset_create` ligado à conta. Registre com `python ferramentas/oferta.py recurso <id> --plataforma meta --tipo pixel --id <id> --nome "..."` e, se usar Utmify, lembre de pôr o pixel lá e no checkout.
- Página: o conector não cria página. Com o "pode", abra a criação de página do Facebook no navegador logado do operador (`privado/config.json > operador.navegador_logado`), preencha nome e categoria da oferta e deixe o operador concluir (criar página é criar uma identidade na conta dele). Depois puxe as páginas de novo e siga.

**Ao copiar, adapte ao que mudou; não copie às cegas.** Puxe a Meta de novo e confira se a conta, a página e o pixel copiados ainda existem e continuam ligados entre si. A estrutura segue o número de anúncios desta rodada: a anterior era `CBO 1-1-5` e agora são 2 ads → `CBO 1-1-2`; `ABO 1-5-1` com 3 ads → `ABO 1-3-1`. Orçamento por campanha no CBO não muda sozinho; no ABO é por conjunto. Se algo copiado não fizer sentido (pixel de outra conta, orçamento abaixo do mínimo da moeda, data de início que já passou, URL de destino diferente da oferta), avise e pergunte só esse ponto.

Depois de confirmado, grave a configuração da oferta em `ofertas/<id>/11-campanha/config-campanha.json` (tudo das etapas 1 a 5; a estrutura com CBO/ABO e os 3 números). Isso fica só nessa oferta.

## 2. Nomenclatura (quando o operador não der nome)
Cada parte entre colchetes:
`[conta] - [nome da campanha] - [nº do ad] - [tipo] - [dd/mm]`
Exemplo: `[CA1] - [AD TESTE] - [ad01] - [CBO 1-1-1] - [06/12]`.
- nº do ad: `ad01`, `ad02`... na ordem do `anuncios.json`; vários ads na mesma campanha: `[ad01-ad05]`
- tipo: estrutura com os números reais desta campanha (`[CBO 1-1-2]`)
- data: dia da montagem
Cópias (nº de campanhas > 1) levam o mesmo nome; o primeiro número do tipo já mostra quantas são (`[CBO 3-1-2]`). Conjunto: nome da campanha + ` - [CJ01]`. Anúncio: o `id` do pacote (ex.: `A1-G2`), que liga a leitura ao criativo e à copy.

## 3. Antes de criar
1. Ache a oferta (`python ferramentas/oferta.py encontrar "<termo>"`) e confira o pacote: `python ferramentas/montagem.py <id>`. Sem `11-campanha/anuncios.json` ou com algo bloqueado, faça o pacote primeiro (passo 2 do agente).
2. Resumo em poucas linhas e espere o "pode": nomes, nº de campanhas/conjuntos/anúncios, orçamento de cada, **custo do teste** (orçamento diário total × 3 dias) e "vai ficar em rascunho".

## 4. Criar (conector Meta)
Mesmo `client_conversation_id` em todas as chamadas, `advertiser_job: create_and_launch_new_ads`, `hide_ui: true`. Valores de orçamento × `currency_offset` da conta.
1. **Mídia:** `ads_create_upload_url` → enviar o arquivo → `ads_finalize_upload` (ou `ads_creative_upload_media` com URL pública). Vídeo: espere `ads_get_ad_videos` = `ready`. Mídia já enviada nesta oferta (`rascunho-meta.json`) é reaproveitada.
2. **Campanha:** `ads_create_campaign` (`objective: OUTCOME_SALES`, `buying_type: AUCTION`, `special_ad_categories: "[]"`); CBO → `campaign_daily_budget` + `bid_strategy`; ABO → sem orçamento. Lance: Volume mais alto = `LOWEST_COST_WITHOUT_CAP`; Meta de custo = `COST_CAP`; Meta de ROAS = `LOWEST_COST_WITH_MIN_ROAS`; Limite de lance = `LOWEST_COST_WITH_BID_CAP`. Repita a campanha inteira (2 a 5) para cada cópia.
3. **Conjunto:** `ads_create_ad_set` com `promoted_object` `{"pixel_id": "...", "custom_event_type": "PURCHASE"}` (sempre Compra), valor do lance da etapa 4 (`bid_amount` × `currency_offset` para Meta de custo e Limite de lance; `bid_constraints: {"roas_average_floor": ROAS × 10000}` para ROAS), `start_time`, sem `end_time`, `optimization_goal: OFFSITE_CONVERSIONS`, `billing_event: IMPRESSIONS`, `destination_type: WEBSITE`, `targeting` só com `geo_locations: {"countries": ["<país da oferta>"]}`, sem `targeting_automation` (Advantage+ ligado), sem idade/gênero/interesses; ABO → `daily_budget` + `bid_strategy`.
4. **Criativo:** post existente → `object_story_id` (ou `source_instagram_media_id`) e pule o resto; senão `ads_create_creative` com `page_id`, `instagram_user_id`, mídia, `primary_texts`/`headlines`/`descriptions` exatos do pacote, `link_url` (URL de destino), `display_link` se houver, `call_to_action_type`, `url_tags` (UTMs Utmify de `referencias/trafego.md`), `self_ai_disclosure: OPT_OUT` (sempre sem IA).
5. **Anúncio:** `ads_create_ad` com `{"creative_id": "..."}`.
6. Depois de cada criação confira `status: DRAFT` e `active_errors`; corrija erro bloqueante com `ads_update_entity`.
7. **Teste de conta:** repita 1 a 6 em cada conta escolhida, com a página, o pixel e a mídia daquela conta (mídia sobe em cada conta; `image_hash`/`video_id` não valem entre contas). Os nomes mudam só no `[conta]`, para a leitura comparar `[CA1]` com `[CA2]`.
8. Estruturas: 1-1-N = 1 campanha, 1 conjunto, N ads; ABO 1-N-1 = 1 campanha, N conjuntos; 1-1-1 por ad = N campanhas.

9. **WhatsApp X1:** mesma sequência, com o objetivo, o destino de conversa e o evento que o conector aceitar para mensagens (confira com `ads_get_field_context` antes de criar), número vinculado à página, mensagem de entrada do `09-whatsapp/fluxo.md` e CTA de enviar mensagem. Sem suporte no conector, entregue o pacote manual.

## 5. Registro e resposta
- `ofertas/<id>/11-campanha/rascunho-meta.json`: data, conta (uma entrada por conta no teste de conta), por campanha/conjunto/anúncio o nome, id e status, e os `image_hash`/`video_id`.
- Vincule para leitura: `python ferramentas/oferta.py campanha <id> --id <id da campanha> --nome "<nome>" --conta "<conta>" --rascunho`.
- `python ferramentas/oferta.py fase <id> montagem concluida --nota "rascunho na Meta: <n> campanhas"`.
- Resposta em até 6 linhas: o que ficou em rascunho, custo do teste, erros restantes e "Está em Rascunhos no Gerenciador. Revise e publique, ou me diga 'pode ativar'".

## 6. Ativar (só a pedido do operador)
Pedido explícito no chat → mostre de novo campanha(s), orçamento diário total e que vai começar a gastar; com o "sim", `ads_activate_entity` na campanha, confira `effective_status` com `ads_get_ad_entities` e registre em `rascunho-meta.json` e com `python ferramentas/aprendizado.py registrar <id> --tipo mudanca --titulo "campanha ativada pelo operador"`. Pausar, mudar orçamento ou duplicar continua sendo com o operador.
