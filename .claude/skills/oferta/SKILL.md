---
name: oferta
description: Abre, retoma ou refaz parte de uma oferta já salva, em linguagem comum - "abre minha oferta do Atlas", "onde parei", "refaz só a página", "troca o preço do Premium", "cria outra versão dos anúncios", "volta pra modelagem 4", "troca a imagem do topo", "já fiz o PDF, usa essa capa e essas três páginas", "o produto está pronto, usa esse link", "me mostra tudo que preciso pra subir na Meta". Lê o estado real em ofertas/<id>/oferta.json e só refaz a parte afetada.
---

Em retomadas de copy, preserve a ficha e a voz. Reutilize a tese ou derive-a do aprovado no briefing. Aplique `referencias/copy.md` §6 só ao trecho alterado e suas ligações. Variação de vencedor segue `referencias/variacoes.md`.

# Oferta (abrir, retomar, refazer)

Tudo passa por `python ferramentas/oferta.py`. Nunca recrie uma oferta que já existe.

## 1. Achar a oferta
`python ferramentas/oferta.py encontrar "<o que o operador disse>"` (procura no id, nome, referência e modelagem escolhida).
Mais de uma: pergunte qual, mostrando id e nome. Pasta antiga sem `oferta.json`: `python ferramentas/oferta.py migrar ofertas/<pasta>` (os arquivos antigos continuam onde estão).
Depois: `python ferramentas/oferta.py atual <id>` (marca como atual) e `python ferramentas/oferta.py estado <id>`.

## 2. Responder
- **"Abre / onde parei / continua"**: resuma o `OFERTA.md` em até 6 linhas (referência, modelagem escolhida, versão aprovada da ficha, material que já chegou e o que falta, pacote de montagem, campanha vinculada, links ativos, pendências) e continue da parte de "De onde continuar", chamando o agente dono (ver `/nova-oferta`). O material e a campanha na Meta são do operador: nunca espere por eles nem tente fazê-los.

## 2b. Material do operador (ele produz o entregável à mão)
- **"Já fiz o PDF, usa essa capa e essas três páginas na página de vendas"**: registre cada arquivo (anexo da conversa, caminho no PC ou arquivo que ele já pôs em `06-produto/`):
  `python ferramentas/oferta.py material <id> --tipo capa --arquivo <capa>` e
  `python ferramentas/oferta.py material <id> --tipo amostra --arquivo <p1> --arquivo <p2> --arquivo <p3>`.
  A ferramenta copia pra `06-produto/capa/` e `06-produto/amostras/`, marca como "revisar" só o que usa aquele material (página, criativos, checkout) e diz o que ainda falta. Depois chame o `construtor-de-pagina` (mockup do hero e galeria com as páginas reais) e o `criativos` (mockups e demonstrações), cada um ajustando só o que muda.
- **"O produto está pronto, usa esse link"**: `python ferramentas/oferta.py material <id> --tipo produto --link <url> --nota "o produto está pronto"`. Isso marca "produto final pronto" e registra o link. O `cadastro-de-produto` usa como entregável (com a Parada 4 se for mudar algo na plataforma), e o `revisor` testa o acesso e marca a entrega verificada (`entrega <id> verificada --link <url> --acesso-testado`). Continue a esteira de onde estava.
- **"O que falta de material?"**: `python ferramentas/oferta.py material <id>`.
- Nunca produza conteúdo do produto, unidades de exemplo, capítulos, moldes, bônus nem o arquivo final; nunca apresente página inventada como amostra real.

## 2c. Campanha na Meta (o operador cria à mão)
- **"Me mostra tudo que preciso pra subir essa oferta na Meta"**: `python ferramentas/montagem.py <id>` (reconfere arquivos e links) e mostre `ofertas/<id>/11-campanha/montagem-manual.md` (por anúncio: arquivo, copy, botão, destino com UTMs). Se ainda não existe `11-campanha/anuncios.json`, chame o `gestor-de-trafego` pra montar o pacote (passo 2 do agente). Resposta curta: onde está o arquivo, quantos anúncios, o que falta.
- **"Já subi a campanha, esse é o ID. Analisa os últimos três dias"**: chame o `gestor-de-trafego` (skill `/trafego`): ele vincula com `oferta.py campanha <id> --id <ID>` e começa pela leitura.
- **"Sobe a campanha pra mim"**: skill `/subir-campanha` (monta em rascunho; ativa só se o operador pedir). Fora dela a agência não cria nem edita nada na Meta.

## 2d. Mudanças, erros e o que aprendemos
"Troquei o gancho", "o checkout do Premium estava abrindo o Básico", "abre o histórico e mostra o que mudou desde a última rodada", "por que abandonamos esse gancho?": siga a skill `/aprendizado`. Tudo vai pro histórico único da oferta (`14-aprendizado/`). A seção "Aprendizado" do `OFERTA.md` mostra os erros abertos e o que está no ar.
Ao refazer uma parte que já foi ao ar (página, VSL, checkout, criativos), registre a versão nova quando ela for publicada (`aprendizado.py componente`). Antes de mudar, rode `aprendizado.py checar <id> "<mudança>"`.

## 2e. Escada e jornada do comprador (estrategista)
- **"Revise a jornada do comprador"**: `python ferramentas/jornada.py analisar <id>`. Mostre só os achados e as lacunas; concepção, planos e bônus aprovados continuam como estão.
- **"Me sugira um upsell"** (ou bump): `python ferramentas/jornada.py sugerir <id> --tipo upsell`. Olha as ofertas irmãs e o feedback antes de propor algo novo; o checkout fica como está até o operador aprovar (`jornada.py decidir <id> <S-id> aprovar`).
- **"O que escolhemos na escada e por quê?"**: `python ferramentas/jornada.py ver <id>`.
Método: `referencias/jornada-do-comprador.md`.

## 3. Refazer só o que foi pedido
| Pedido | Comando | Quem refaz | O que NÃO roda |
|---|---|---|---|
| "refaz só a página", "troca a imagem do topo" | `versao <id> pagina --motivo "..."` | construtor-de-pagina (skill `pagina-de-vendas`, `da_oferta.py <id> --conferir`) | mineração, GPS, criativos |
| "troca o preço do Premium/Completo pra X" | `preco <id> --plano completo --valor "X"` | estrategista confirma a ficha v nova; a ferramenta lista página, checkout e copy com o valor antigo | mineração, modelagem, GPS |
| "pesquisa os ganchos virais" | `versao <id> organico --motivo "..."` se houver relatório anterior | pesquisador-organico | copy já aprovada, clipes |
| "troca só os B-rolls" | `versao <id> broll --motivo "..."` e versionar a edição antes de substituí-la | diretor-de-brolls, criativos | voz, copy, abertura e CTA, salvo pedido |
| "cria outra versão dos anúncios" | `versao <id> copy-anuncios --motivo "..."` e/ou `versao <id> criativos --motivo "..."` | copywriter-anuncio / criativos | página, produto |
| "volta pra modelagem 4" | `escolha <id> modelagem 4 --cor ... --titulo "..."` (titulo e cor da ficha 4 em `modelagens.md`) | após o comando arquivar a versão anterior, o gerador copia a ficha 4 pra `escolhida.md`; GPS e ficha ficam "revisar" | mineração, raio-X |
| "refaz o raio-X com esse texto da página" | salve em `01-referencia/fontes/`, `versao <id> raio-x --motivo "..."` | analista-de-oferta | mineração |
| "outra referência" | `escolha <id> referencia "<link>"` | minerador (cartão) e daí pra frente | — |
| "usa essa capa / essas páginas" | `material <id> --tipo capa` (ou `amostra`) `--arquivo ...` | construtor-de-pagina, criativos (só o que usa o material) | mineração, GPS, copy |
| "refaz o pacote da Meta" | `versao <id> montagem --motivo "..."` e `montagem.py <id> --registrar` | gestor-de-trafego | criativos, página |

Regras:
- `versao` guarda os arquivos anteriores em `ofertas/<id>/_versoes/<parte>/v<n>/` e marca como "revisar" só o que depende daquela parte. Diga ao operador, numa linha, o que vai ser revisado e o que continua igual (a ferramenta imprime as duas listas).
- Partes marcadas "revisar" são **conferidas e ajustadas**, não refeitas do zero.
- Recurso criado (produto, checkout, pixel): reaproveite pelo id (`recursos <id>`), nunca crie outro igual. Campanha da Meta só entra como recurso vinculado (`campanha <id> --id ...`), porque quem cria é o operador.
- Troca de preço depois do cadastro: o checkout precisa ser atualizado na plataforma; isso é ação real, peça confirmação antes.
- Entrega: amostra pronta ≠ produto final pronto ≠ entrega verificada. Só a verificada libera vender (ativar a campanha que o operador criou).

Ao retomar a produção de uma oferta com ficha aprovada, confira `06-produto/prompt-codex.md` conforme `referencias/entregavel-codex.md`. Recupere o prompt ausente e preserve as edições existentes. Consultas de status ou métricas não alteram o produto.

Ao retomar, conferir ou alterar uma oferta, consulte referencias/laboratorio.md para a passagem afetada. Reaproveite as simulações da mesma versão. Não crie previsões retroativas.

Na retomada preserve escolhas e versões. Para queda de conversão acione `especialista-cro`, para ticket, adicionais e recompra `estrategista-de-monetizacao`, para abandono e pagamento pendente `especialista-em-recuperacao`. Siga as passagens em `referencias/coordenacao.md` e consulte apenas o tema aplicável em `referencias/decisoes.md`.
