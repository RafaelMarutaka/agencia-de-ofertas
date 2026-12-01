<div align="center">

# 🏭 Agência de Ofertas

### 16 agentes de IA que levam uma oferta low ticket da mineração até a campanha no ar

**Mineração → Ideia → Ficha → Produto → Copy → Página → Checkout → WhatsApp → Criativos → Meta Ads**

<br>

![Claude Code](https://img.shields.io/badge/Claude_Code-Projetos-D97757?style=for-the-badge&logo=anthropic&logoColor=white)
![Agentes](https://img.shields.io/badge/agentes-16-1f6feb?style=for-the-badge)
![Canais](https://img.shields.io/badge/canais-X1_%2B_Direct-2ea043?style=for-the-badge)
![Mercados](https://img.shields.io/badge/mercados-BR_·_MX_·_LATAM-f0b72f?style=for-the-badge)
![Licença](https://img.shields.io/badge/licença-MIT-8b949e?style=for-the-badge)

<br>

```
/nova-oferta atlas visual de fisioterapia pro México, X1 e Direct
```

*Você manda uma linha. A agência minera, modela, escreve, monta, produz e deixa a campanha pausada esperando seu "publica".*

</div>

---

## ⚡ Em 30 segundos

| | |
|---|---|
| 🎯 **O que faz** | Pega um nicho ou o link de um concorrente e entrega a oferta pronta: produto, página, checkout, flow de WhatsApp, criativos e campanha. |
| 🛣️ **Dois caminhos** | **X1**: anúncio → WhatsApp → flow na Leona → Pix/SPEI/OXXO<br>**Direct**: anúncio → página → checkout Wiapy/Hotmart |
| 🙋 **Quanto você trabalha** | Responde 4 perguntas curtas. O resto roda sozinho, em paralelo. |
| 🛡️ **O que nunca acontece sem você** | Publicar campanha, cadastrar produto, criar flow, gastar crédito de IA. |

---

## 🏢 O escritório

<div align="center">
<img src="docs/escritorio.png" alt="Escritório 3D da agência" width="900">
</div>

Os agentes trabalham num escritório 3D que você abre no navegador. Cada um tem a sua mesa, o CEO fica na sala de vidro, os balões mostram o que cada um está fazendo e as linhas azuis aparecem quando um passa trabalho pro outro. Verde é trabalhando, amarelo é esperando você.

```bash
python escritorio/servidor.py            # agentes rodando no seu PC
python escritorio/servidor.py --github   # agentes rodando no Projeto (nuvem)
```
Abra **http://127.0.0.1:8765** · demonstração em **http://127.0.0.1:8765/?demo** · ou peça `/escritorio`.

Pergunte ao **CEO** a qualquer momento: *"como tá?"*

---

## 🗺️ Como a esteira roda

```mermaid
flowchart LR
    A([🔎 Minerador]) --> B([🧬 Analista]) --> C([💡 Gerador de ideias])
    C --> P1{{"🙋 Parada 1<br/>escolhe a ideia"}}
    P1 --> D([👥 Público]) --> E([📋 Estrategista])
    E --> P2{{"🙋 Parada 2<br/>aprova a ficha"}}

    P2 --> F([📦 Produto])
    P2 --> G([✍️ Copy anúncio])
    P2 --> H([📝 Copy página])
    P2 --> O([🎵 Orgânico TikTok])
    P2 --> I([💬 Mensagens X1])

    F & G & H & I --> P3{{"🙋 Parada 3<br/>autoriza cadastro + flow"}}

    P3 --> J([🧾 Cadastro Wiapy])
    P3 --> K([🤖 Flow Leona])
    P3 --> L([🌐 Página])
    O & G --> M([🎬 Criativos])
    M --> P4{{"🙋 Parada 4<br/>libera os créditos"}}

    J & K & L & P4 --> N([📣 Campanha pausada]) --> R([✅ Revisor])

    classDef stop fill:#f0b72f,stroke:#9a6700,color:#000
    class P1,P2,P3,P4 stop
```

---

## 🚀 Começando

1. **Projetos** → **Novo projeto** no Claude Code
2. Em **Contexto**, adicione este repositório
3. Mande os prompts de configuração do [`PROMPTS.md`](PROMPTS.md) (1 a 4)
4. Primeiro teste sem gastar nada: `/minerar devocional e oração, Brasil`

### Comandos

| Comando | O que faz |
|---|---|
| `/nova-oferta <nicho ou link>` | Esteira completa, da mineração à campanha pausada |
| `/minerar <nicho>` | Só mineração (+ raio-x e 10 ideias se você pedir) |
| `/escritorio` | Abre o escritório 3D com os agentes ao vivo |

### As 4 paradas (e o que responder)

| Parada | Quando | Responda |
|:---:|---|---|
| **1** 💡 | Saiu o top 3 de ideias | `Segue com a ideia número 2.` |
| **2** 📋 | Ficha pronta (preço, escada, canal) | `Ficha aprovada, pode seguir.` |
| **3** 🧾 | Antes de criar produto e flow | `Pode cadastrar o produto e criar o flow.` |
| **4** 🎬 | Antes de gastar crédito de IA | `Pode gerar.` |

> [!IMPORTANT]
> A campanha **sempre** sai pausada. Só vai ao ar quando você escrever **"publica"**.

---

## 👥 O time

<table>
<tr><th colspan="3">👔 Diretoria</th></tr>
<tr><td><b>ceo</b></td><td>Coordena a esteira, cobra quem parou e te resume tudo em poucas linhas</td><td><code>eventos.jsonl</code></td></tr>

<tr><th colspan="3">🔎 Inteligência</th></tr>
<tr><td><b>minerador</b></td><td>Caça ofertas na Biblioteca de Anúncios com 106 palavras-chave combinadas</td><td><code>_mineracao/</code></td></tr>
<tr><td><b>analista-de-oferta</b></td><td>Raio-x da referência pelos 6 pilares</td><td><code>raio-x.md</code></td></tr>
<tr><td><b>gerador-de-ideias</b></td><td>10 propostas modeladas + top 3</td><td><code>ideias.md</code></td></tr>
<tr><td><b>pesquisador-de-publico</b></td><td>Dores, desejos, frases reais com fonte, objeções</td><td><code>publico.md</code></td></tr>
<tr><td><b>pesquisador-organico</b></td><td>Vídeos que estouraram no TikTok/Reels e os fundos que funcionam</td><td><code>organico.md</code></td></tr>

<tr><th colspan="3">📋 Estratégia</th></tr>
<tr><td><b>estrategista-de-oferta</b></td><td>Ficha: promessa, entregável, preço, escada, canal, ângulos</td><td><code>ficha.md</code></td></tr>

<tr><th colspan="3">✍️ Produção</th></tr>
<tr><td><b>produtor-do-material</b></td><td>Estrutura, amostras e mockups (via ChatGPT)</td><td><code>produto/</code></td></tr>
<tr><td><b>copywriter-anuncio</b></td><td>Ganchos, narração, texto principal</td><td><code>copy-anuncios.md</code></td></tr>
<tr><td><b>copywriter-pagina</b></td><td>Copy da página no seu padrão + VSL</td><td><code>pagina-copy.md</code></td></tr>
<tr><td><b>criativos</b></td><td>Vídeos Bia Feldman + filmes-em-codigo + Higgsfield/Flow</td><td><code>criativos/</code></td></tr>

<tr><th colspan="3">🔧 Montagem</th></tr>
<tr><td><b>construtor-de-pagina</b></td><td>Página HTML mobile first com pixel</td><td><code>pagina/</code></td></tr>
<tr><td><b>cadastro-de-produto</b></td><td>Produto, bump e upsell na Wiapy/Hotmart</td><td><code>status.md</code></td></tr>
<tr><td><b>montador-x1</b></td><td>Flow na Leona a partir dos seus templates</td><td><code>x1-mensagens.md</code></td></tr>

<tr><th colspan="3">📣 Lançamento</th></tr>
<tr><td><b>gestor-de-campanha</b></td><td>Campanha de teste na Meta Ads, tudo pausado</td><td><code>campanha.md</code></td></tr>
<tr><td><b>revisor</b></td><td>Confere coerência, humanização, links, pixel e política da Meta</td><td><code>revisao.md</code></td></tr>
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
| 🌎 | Espanhol latino neutro (tú, ustedes), nunca da Espanha |

---

## 🗂️ Estrutura

```
agencia-de-ofertas/
├── CLAUDE.md                 ← regras que todo agente segue
├── PROMPTS.md                ← prompts prontos, na ordem
├── .claude/
│   ├── agents/               ← os 16 agentes (CEO + 15 especialistas)
│   └── skills/               ← /nova-oferta, /minerar + suas skills de copy e criativos
├── referencias/              ← palavras-chave, método, modelos de página, Leona, economia de IA
├── escritorio/               ← escritório 3D, servidor e registro de eventos
├── biblioteca-cenas/         ← cenas coringa reaproveitáveis por nicho
└── ofertas/
    ├── _modelo/              ← ficha.md e status.md em branco
    └── <sua-oferta>/         ← tudo de cada oferta num lugar só
```

---

<details>
<summary><b>🔌 Conectores e ferramentas</b></summary>

<br>

**Conectores da conta:** Meta Ads · Leona · Wiapy · Google Drive · ElevenLabs · Utmify · Higgsfield (opcional)

**Pelo Brave logado:** ChatGPT (imagens e mockups) · Google Flow · TikTok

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
| `palavras-chave-mineracao.md` | 106 termos LowSpy + equivalentes em espanhol |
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
