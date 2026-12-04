# Portabilidade: usar a agência em qualquer conta

A agência não depende da memória pessoal de nenhuma conta do Claude. Tudo que ela precisa pra decidir está no repositório; tudo que é da conta (chaves, ids, Pix, ofertas reais) fica em `privado/` e em `ofertas/`, fora do git público.

## O que vem com o clone (funciona numa conta zerada)
| Parte | Onde | Funciona só com o clone? |
|---|---|---|
| Regras, prioridades e índice | `CLAUDE.md` | sim |
| Método de mineração, raio-X, 10 modelagens, GPS | skills `minerador-de-oferta`, `gps-da-oferta`, `referencias/arquiteto-de-modelagem.md` | sim (buscas reais precisam de navegador ou do conector da Meta) |
| Escrita humanizada, padrões, aprendizados, critérios de tráfego | `referencias/` | sim |
| Copy, VSL, criativos (regras) | skills `arquiteto-*`, `*-gerador-de-criativos*` | sim pra roteiro e texto; voz/vídeo precisam de ElevenLabs/HyperFrames |
| Página de vendas | skill `pagina-low-ticket` | sim (Python, Pillow, Playwright) |
| Estado das ofertas, versões, decisões, retomada, material do Rafael, vínculo da campanha | `ferramentas/oferta.py` | sim |
| Pacote de montagem manual da campanha | `ferramentas/montagem.py` | sim |
| Templates de flow (estrutura e textos) | `referencias/leona/` | sim pra escrever; montar exige a Leona |
| Registro de eventos | `escritorio/evento.py` | sim |

## O que exige conectar alguma coisa
| Etapa | Precisa | Sem isso, a agência… |
|---|---|---|
| Mineração | conector Meta Ads (`ads_library_search`) ou navegador | minera pela Biblioteca pública no navegador |
| Modelagem (PDF dos 6 pilares) | Google Drive + id do PDF no config | segue `arquiteto-de-modelagem.md` e avisa que o PDF não foi lido |
| GPS | navegador (YouTube, TikTok, lojas de app) e Meta Ads | marca a fonte como inacessível e segue |
| Cadastro e checkout | Wiapy ou Hotmart | deixa o rascunho em `08-checkout/` e marca bloqueado |
| Flow X1 | Leona + campos `leona.*` do config | entrega `09-x1/mensagens.md` e `09-x1/flow.md` prontos e marca bloqueado |
| Mockups (a partir da capa e das amostras do Rafael) | ChatGPT no navegador logado | entrega os prompts; a página usa desenho em CSS |
| Voz e vídeo | ElevenLabs, HyperFrames; Higgsfield/Google Flow (pago) | entrega roteiro, cenas e legendas |
| Pacote de montagem da campanha | nada (o Rafael cria a campanha no Gerenciador) | sempre roda: `11-campanha/montagem-manual.md` |
| Leitura de tráfego | Meta Ads, Utmify, Leona, checkout | lê o que tiver e marca a cobertura (null = sem dado) |

Pra saber o que falta numa conta: `python ferramentas/config.py verificar` (ou `--etapa x1`). O agente que travar numa dependência registra exatamente qual (`oferta.py fase <id> <parte> bloqueada --bloqueio "falta leona.pix_br.chave"`) e segue com as etapas independentes.

## Configuração privada
1. `python ferramentas/config.py iniciar` cria `privado/config.json` a partir de `config/privado.exemplo.json`.
2. Preencha: contas e pixels da Meta, Leona (conta, integrações, etiquetas, ids dos templates, Pix), checkout, vozes preferidas, persona da atendente, ids do Drive.
3. `privado/` nunca vai pro repositório público (está no `.gitignore`).

## Ofertas reais
`ofertas/<id>/` também fica fora do git público (dados de cliente, preços, links). Cada pasta é autocontida: `oferta.json`, `OFERTA.md`, `historico.md`, `_versoes/` e todos os arquivos das partes.
Pra levar uma oferta pra outra conta ou outro PC:
- **Zip:** `python ferramentas/oferta.py exportar <id>` → `privado/exportacoes/<id>-<data>.zip`; na outra máquina, com o repo clonado: `python ferramentas/oferta.py importar <zip>` e `python ferramentas/oferta.py estado <id>`.
- **Repositório privado (o jeito em uso):** `RafaelMarutaka/agencia-de-ofertas-dados`, clonado AO LADO deste (`../agencia-de-ofertas-dados`). Guarda as métricas diárias, os IDs operacionais, o histórico financeiro e uma cópia das pastas das ofertas reais.
  - `python ferramentas/dados.py salvar` copia as ofertas, faz commit e push;
  - numa sessão ou conta nova: clone os dois repositórios lado a lado e rode `python ferramentas/dados.py restaurar`;
  - `python ferramentas/dados.py onde` diz se está tudo guardado de vez.
  Ver `referencias/metricas.md` > 1.
- Junto vai o `privado/config.json` da conta, se a outra conta for operar as mesmas plataformas (copie por um canal privado; nunca pelo repo público).

## Legado (ofertas de antes do repositório)
`privado/legado/` guarda o que veio da memória da conta original e é exclusivo de ofertas antigas: `ofertas-antigas.md` (nome, preços, destino, CTA e decisões de cada oferta), `flows-leona.md` (índice dos flows existentes na Leona) e o que mais o operador quiser guardar. Não é lido como regra. `oferta.py encontrar` olha o legado quando a oferta pedida não tem pasta.

## Aprender de forma portátil
- "A partir de agora, em toda oferta do México, faça assim": skill `/aprender` → edita a fonte única daquela regra (tabela em `CLAUDE.md` > Índice) e registra em `referencias/registro-de-regras.md`.
- "Nessa oferta, muda o CTA pra esse": `python ferramentas/oferta.py decisao <id> --tema cta --valor "..."` (fica só na pasta da oferta).
- Nada de salvar conhecimento da agência na memória pessoal do Claude: memória não viaja com o repositório.

## Começar numa conta zerada (passo a passo mínimo)
1. `git clone https://github.com/RafaelMarutaka/agencia-de-ofertas && cd agencia-de-ofertas`
2. `pip install -r requirements.txt && python -m playwright install chromium`
3. `python -m unittest discover -s testes` (tudo ok = ferramentas funcionando)
4. `python ferramentas/config.py iniciar` e preencha `privado/config.json` com o que a conta tem (pode ficar vazio pra começar)
5. Ofertas existentes: `python ferramentas/oferta.py importar <zip>` ou clone o repo privado em `ofertas/`
6. Abra o Claude Code na pasta e rode `/nova-oferta <nicho>` (ou `/nova-oferta continua a oferta X`)
7. Conecte os conectores conforme for precisar (`python ferramentas/config.py verificar` diz quais)
