<div align="center">

# 🏭 Agência de Ofertas

### 18 agentes de IA que levam uma oferta low ticket da mineração até a campanha no ar, e acompanham o tráfego depois

**Mineração → Referência → Raio-X → 10 modelagens → GPS → Ficha → Produto → Página ou X1 → Criativos → Meta Ads → Tráfego**

<br>

![Claude Code](https://img.shields.io/badge/Claude_Code-Projetos-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
![Agentes](https://img.shields.io/badge/agentes-18-1f6feb?style=for-the-badge)
![Canais](https://img.shields.io/badge/canais-X1_%2B_Direct-2ea043?style=for-the-badge)
![Mercados](https://img.shields.io/badge/mercados-BR_·_MX_·_LATAM-f0b72f?style=for-the-badge)
![Licença](https://img.shields.io/badge/licença-MIT-8b949e?style=for-the-badge)

<br>

```
/nova-oferta atlas visual de fisioterapia pro México, X1 e Direct
```

*Você manda uma linha. O escritório abre no navegador, a agência minera, para pra você escolher a referência e a modelagem, escreve, monta, produz e deixa a campanha pausada esperando seu "publica". Dias depois você volta e refaz só o que quiser.*

</div>

---

## ⚡ Em 30 segundos

| | |
|---|---|
| 🎯 **O que faz** | Pega um nicho ou o link de um concorrente e entrega a oferta pronta: produto, página, checkout, flow de WhatsApp, criativos e campanha. |
| 🛣️ **Dois caminhos** | **X1**: anúncio → WhatsApp → flow na Leona → Pix/SPEI/OXXO<br>**Direct**: anúncio → página → checkout Wiapy/Hotmart |
| 🙋 **Quanto você trabalha** | Escolhe a oferta original, escolhe 1 das 10 modelagens, aprova a ficha e autoriza cadastro e créditos. O resto roda sozinho. |
| 🔁 **Voltar depois** | Cada oferta tem um id e um `OFERTA.md` que diz o que foi escolhido, o que está aprovado, os links ativos e de onde continuar. |
| 🛡️ **O que nunca acontece sem você** | Publicar campanha, cadastrar produto, criar flow, gastar crédito de IA. |

---

## 🏢 O escritório

<div align="center">
<img src="docs/escritorio.png" alt="Escritório 3D da agência" width="900">
</div>

Os agentes trabalham num escritório 3D que você abre no navegador. Cada um tem a sua mesa, o CEO fica na sala de vidro, os balões mostram o que cada um está fazendo e as linhas azuis aparecem quando um passa trabalho pro outro. Verde é trabalhando, amarelo é esperando você.

O `/nova-oferta` abre o escritório sozinho. Pra abrir na mão:
```bash
python escritorio/abrir.py            # agentes rodando no seu PC
python escritorio/abrir.py --github   # agentes rodando no Projeto (nuvem): eventos e ofertas vêm do GitHub
```
Ele reaproveita o servidor se já estiver de pé e, se outro programa estiver na porta 8765, usa a próxima sem mexer no outro. O painel mostra a oferta atual, a fase, quem está com a bola, bloqueios e a última atualização, e o selo do topo diz se é **ao vivo**, **desatualizado** ou **demonstração** (`/?demo`).

Pergunte ao **CEO** a qualquer momento: *"como tá?"*

---

## 🗺️ Como a esteira roda

```mermaid
flowchart LR
    A([🔎 Minerador]) --> P1{{"🙋 1. escolhe a<br/>oferta original"}}
    P1 --> B([🧬 Analista<br/>raio-X + DNA]) --> C([💡 Gerador<br/>10 modelagens])
    C --> P2{{"🙋 2. escolhe 1<br/>das 10"}}
    P2 --> D([🧭 GPS do público]) --> E([📋 Estrategista])
    E --> P3{{"🙋 3. aprova a ficha"}}

    P3 --> F([📦 Produto<br/>amostra → final → verificado])
    P3 --> G([✍️ Copy anúncio])
    P3 --> H([📝 Copy página])
    P3 --> O([🎵 Orgânico])
    P3 --> I([💬 Mensagens X1])
    P3 --> T([📊 Gestor de tráfego<br/>plano de mídia])

    F & H & I --> P4{{"🙋 4. autoriza cadastro + flow"}}
    P4 --> J([🧾 Checkout]) & K([🤖 Flow Leona]) & L([🌐 Página<br/>pagina-low-ticket])
    O & G --> M([🎬 Criativos]) --> P5{{"🙋 5. libera créditos"}}

    T & J & K & L & P5 --> N([📣 Campanha pausada]) --> R([✅ Revisor]) --> T2([📊 Tráfego<br/>lê resultados])

    classDef stop fill:#f0b72f,stroke:#9a6700,color:#000
    class P1,P2,P3,P4,P5 stop
```

---

## 🧳 Numa conta nova (memória vazia)

O repositório é a memória da agência. Numa conta Claude zerada:
```bash
git clone https://github.com/RafaelMarutaka/agencia-de-ofertas && cd agencia-de-ofertas
pip install -r requirements.txt && python -m playwright install chromium
python -m unittest discover -s testes
python ferramentas/config.py iniciar        # cria privado/config.json (fora do git) pra você preencher
python ferramentas/config.py verificar      # o que já dá pra fazer e o que cada etapa precisa
```
Abra o Claude Code na pasta e rode `/nova-oferta`. Ofertas de outra conta: `python ferramentas/oferta.py importar <zip>`. Detalhes em [`referencias/portabilidade.md`](referencias/portabilidade.md).

---

## 🚀 Começando

1. **Projetos** → **Novo projeto** no Claude Code (ou abra a pasta do repositório no Claude Code do PC)
2. Em **Contexto**, adicione este repositório
3. `pip install -r requirements.txt` e `python -m playwright install chromium` (página e conferência no navegador)
4. Mande os prompts de configuração do [`PROMPTS.md`](PROMPTS.md) (1 a 4)
5. Primeiro teste sem gastar nada: `/minerar devocional e oração, Brasil`

### Comandos

| Comando | O que faz |
|---|---|
| `/nova-oferta <nicho \| link \| material>` | Abre o escritório, registra a oferta e roda a esteira |
| `/nova-oferta continua a oferta <nome>` | Acha a oferta salva e retoma da pendência certa |
| `/minerar <nicho>` = `/minerador-de-oferta` | Só mineração (mesma implementação), top 5 e parada pra escolher |
| `/oferta <pedido>` | Abre, retoma ou refaz parte: "refaz só a página", "troca o preço do Premium", "volta pra modelagem 4" |
| `/gps-da-oferta` | GPS do público (dores contadas, one belief), na agência ou solto |
| `/trafego <oferta> <período>` | Plano de mídia ou leitura de resultados (manter, pausar, retestar, escalar) |
| `/aprender <regra>` | Grava uma regra nova no lugar certo do repositório (ou só na oferta, se for decisão dela) |
| `/escritorio` | Abre o escritório 3D |

### As paradas (e o que responder)

| Parada | Quando | Responda |
|:---:|---|---|
| **1** 🔎 | Saiu o top 5 da mineração | `Destrincha a 2.` |
| **2** 💡 | Saíram as 10 modelagens | `A 4.` (ou `escolhe você`) |
| **3** 📋 | Ficha pronta (preços, bônus, escada, canal) | `Ficha aprovada, pode seguir.` |
| **4** 🧾 | Antes de criar produto e flow | `Pode cadastrar o produto e criar o flow.` |
| **5** 🎬 | Antes de gastar crédito de IA | `Pode gerar.` |

> [!IMPORTANT]
> A campanha **sempre** sai pausada. Só vai ao ar quando você escrever **"publica"**. Pausar anúncio ativo e mexer em orçamento também só com o seu ok.

---

## 👥 O time

<table>
<tr><th colspan="3">👔 Diretoria</th></tr>
<tr><td><b>ceo</b></td><td>Coordena a esteira, cobra quem parou e te resume tudo em poucas linhas</td><td><code>OFERTA.md</code> de cada oferta</td></tr>

<tr><th colspan="3">🔎 Inteligência</th></tr>
<tr><td><b>minerador</b></td><td>Roda a skill minerador-de-oferta: Biblioteca + orgânico, uma oferta por linha, top 5</td><td><code>_mineracao/</code> · <code>01-referencia/</code></td></tr>
<tr><td><b>analista-de-oferta</b></td><td>Raio-X da original: o que faz vender e o DNA a preservar</td><td><code>02-raio-x/</code></td></tr>
<tr><td><b>gerador-de-ideias</b></td><td>10 modelagens (🟢 🟡 🔴) com planos, preços sugeridos e 3 bônus</td><td><code>03-modelagens/</code></td></tr>
<tr><td><b>gps-da-oferta</b></td><td>GPS do público: coleta real, dores contadas, inimigo, desejo, one belief</td><td><code>04-gps/</code></td></tr>
<tr><td><b>pesquisador-de-publico</b></td><td>Junta o que já foi achado e entrega uma pesquisa só por oferta, país e idioma</td><td><code>04-gps/</code></td></tr>
<tr><td><b>pesquisador-organico</b></td><td>Vídeos que estouraram no TikTok/Reels e os fundos que funcionam</td><td><code>10-anuncios/organico.md</code></td></tr>

<tr><th colspan="3">📋 Estratégia</th></tr>
<tr><td><b>estrategista-de-oferta</b></td><td>Ficha: preços confirmados, 3 bônus, escada, canal, números de mídia</td><td><code>05-ficha/</code></td></tr>

<tr><th colspan="3">✍️ Produção</th></tr>
<tr><td><b>produtor-do-material</b></td><td>Amostras, produto final, mockups e a entrega verificada</td><td><code>06-produto/</code></td></tr>
<tr><td><b>copywriter-anuncio</b></td><td>Ganchos, narração, texto principal</td><td><code>10-anuncios/copy-anuncios.md</code></td></tr>
<tr><td><b>copywriter-pagina</b></td><td>Briefing da página no formato da skill pagina-low-ticket + VSL</td><td><code>07-pagina/briefing.json</code></td></tr>
<tr><td><b>criativos</b></td><td>Vídeos Bia Feldman + filmes-em-codigo + Higgsfield/Flow</td><td><code>10-anuncios/criativos/</code></td></tr>

<tr><th colspan="3">🔧 Montagem</th></tr>
<tr><td><b>construtor-de-pagina</b></td><td>Gera e confere a página (celular, desktop, botão de cada plano) com pixel</td><td><code>07-pagina/site/</code></td></tr>
<tr><td><b>cadastro-de-produto</b></td><td>Produto, bump e upsell na Wiapy/Hotmart, ids registrados</td><td><code>08-checkout/</code></td></tr>
<tr><td><b>montador-x1</b></td><td>Flow na Leona a partir dos seus templates</td><td><code>09-x1/</code></td></tr>

<tr><th colspan="3">📣 Lançamento e tráfego</th></tr>
<tr><td><b>gestor-de-trafego</b></td><td>Plano de mídia antes; depois lê Meta, Utmify, Leona e checkout e diz o que manter, pausar, retestar ou escalar</td><td><code>11-campanha/plano-de-midia.md</code> · <code>13-resultados/</code></td></tr>
<tr><td><b>gestor-de-campanha</b></td><td>Monta o plano na Meta Ads, tudo pausado</td><td><code>11-campanha/campanha.md</code></td></tr>
<tr><td><b>revisor</b></td><td>Coerência, humanização, links, pixel, entrega verificada e política da Meta</td><td><code>12-revisao/</code></td></tr>
</table>

---

## 🧱 Regras da casa

| | Regra |
|:---:|---|
| ✍️ | Todo texto humanizado: zero travessão, nada de "não é só X, é Y" |
| ⏸️ | Campanha sempre pausada até você mandar publicar |
| 🧾 | Nada que gere cobrança real sem confirmação |
| 💰 | Estimativa de créditos **antes** de qualquer geração de IA · 720p · até 15 s por cena |
| 🎭 | Seedance e modelos potentes só pra UGC |
| 🚫 | Nunca inventar depoimento, número de vendas ou prova social |
| 🧬 | Modelar a lógica do concorrente, nunca copiar o material |
| 🤖 | Leona: integração OpenAI da conta + `gpt-6-luna` |
| 🌎 | Espanhol latino neutro (tú, ustedes), nunca da Espanha; só México: espanhol mexicano |
| 📦 | Amostra pronta ≠ produto final ≠ entrega verificada: só a verificada libera vender |
| 🌐 | Navegador do Claude primeiro; o navegador logado do operador quando precisa de login; nunca o Chrome |
| 🧠 | Nada da memória pessoal da conta: as regras estão no repositório e os dados da conta em `privado/` |

---

## 🗂️ Estrutura

```
agencia-de-ofertas/
├── CLAUDE.md                 ← regras que todo agente segue
├── PROMPTS.md                ← prompts prontos, na ordem
├── .claude/
│   ├── agents/               ← os 18 agentes (CEO + 17 especialistas)
│   └── skills/               ← /nova-oferta, /minerador-de-oferta (/minerar), /pagina-low-ticket,
│                               /oferta, /gps-da-oferta, /trafego, /escritorio + skills de copy e criativos
├── ferramentas/              ← oferta.py (estado, versões, decisões, exportar), config.py, gps_contagem.py, trafego.py
├── config/                   ← privado.exemplo.json (modelo da configuração da conta)
├── privado/                  ← config.json, legado e exportações da sua conta (fora do git)
├── referencias/              ← arquiteto de modelagem, método, modelos de página, Leona, economia de IA
├── escritorio/               ← escritório 3D, abrir.py, servidor e registro de eventos
├── biblioteca-cenas/         ← cenas coringa reaproveitáveis por nicho
├── testes/                   ← python -m unittest discover -s testes
└── ofertas/
    ├── _modelo/              ← modelos de ficha e do cartão da referência (público)
    ├── _mineracao/           ← resultados de mineração
    ├── _indice.json          ← todas as ofertas e a oferta atual (o escritório lê daqui)
    └── <id>/                 ← uma oferta real (fora do git público: zip ou repositório privado)
        ├── OFERTA.md         ← abra este: escolhas, versões aprovadas, links, ids, pendências, de onde continuar
        ├── oferta.json       ← estado (só via ferramentas/oferta.py)
        ├── 01-referencia/ 02-raio-x/ 03-modelagens/ 04-gps/ 05-ficha/ 06-produto/
        ├── 07-pagina/ 08-checkout/ 09-x1/ 10-anuncios/ 11-campanha/ 12-revisao/ 13-resultados/
        ├── _versoes/         ← versões anteriores de cada parte
        └── historico.md
```

---

<details>
<summary><b>🔌 Conectores e ferramentas</b></summary>

<br>

**Conectores da conta:** Meta Ads · Leona · Wiapy · Google Drive · ElevenLabs · Utmify · Higgsfield (opcional)

**Pelo navegador logado do operador:** ChatGPT (imagens e mockups) · Google Flow · TikTok

**Downloads:** yt-dlp ou Rafa Downloader (sem marca d'água)

**Plugins recomendados:**

| Repositório | Pra quê | Instalar |
|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 2ª passada anti "cara de IA" | `/plugin marketplace add blader/humanizer` · `/plugin install humanizer@humanizer` |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Montar e legendar os vídeos | `claude plugin marketplace add heygen-com/hyperframes` · `claude plugin install hyperframes@hyperframes` |
| [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | Navegar gastando menos tokens | `npm install -g @playwright/cli@latest` · `playwright-cli install --skills` |
| [googleworkspace/cli](https://github.com/googleworkspace/cli) | Opcional: Drive/Sheets por terminal | `npm install -g @googleworkspace/cli` |

</details>

<details>
<summary><b>📚 Referências</b></summary>

<br>

| Arquivo | Conteúdo |
|---|---|
| `arquiteto-de-modelagem.md` | Raio-X, 10 modelagens por distância e a escolha (método do Rafael) |
| `palavras-chave-mineracao.md` | Aponta pra lista única dentro da skill minerador-de-oferta |
| `metodo-6-pilares.md` | Aponta pro PDF do Gerador de Ideias PRO no Drive |
| `modelos-de-pagina.md` | 12 páginas de referência, estrutura, CTAs, mockups e preços |
| `escrita-humanizada.md` | Roteiro anti "cara de IA" em PT, ES e EN |
| `templates-leona.md` | Templates de flow com ids |
| `video-ia-economia.md` | Higgsfield e Flow gastando pouco + cenas coringa |
| `imagens-chatgpt.md` | Prompts de mockup e imagem |

</details>

---

<div align="center">

**MIT** © 2026 Rafael Marutaka

<sub>three.js (MIT) incluído em <code>escritorio/vendor</code>. A lista de palavras-chave e o método dos 6 pilares são de Fernando Oliveira PRO (LowSpy / LowticketPRO) e não entram na licença.</sub>

</div>
