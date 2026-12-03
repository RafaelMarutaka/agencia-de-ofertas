---
name: aprender
description: Registra uma regra nova ou mudada de forma portátil (no repositório, não na memória da conta). Use quando o Rafael disser "a partir de agora...", "sempre que...", "em toda oferta do México...", "nunca mais faça X", ou quando disser "nessa oferta, muda Y" (aí vira decisão só daquela oferta).
---
# Aprender (regra geral x decisão de oferta)

1. **Classifique o pedido** e diga numa linha como entendeu:
   - **Vale pra todas as ofertas** (ou pra um mercado/canal: "toda oferta do México", "todo X1") → regra geral ou preferência padrão.
   - **Vale só pra uma oferta** ("nessa oferta", "no Atlas", "só aqui") → decisão da oferta.
   - Ambíguo → pergunte numa frase: "Isso vale pra todas as ofertas do México ou só pra esta?".
2. **Decisão de uma oferta:** `python ferramentas/oferta.py decisao <id> --tema <tema curto: cta, voz, preco-upsell, persona...> --valor "<valor>" --motivo "<o que ele disse>"`. Se mudar algo já produzido, abra versão da parte afetada (`oferta.py versao <id> <parte> --motivo ...`). Nada vai pras referências gerais.
3. **Regra geral:** ache a fonte única no índice do `CLAUDE.md` e edite SÓ ela:
   | Assunto | Fonte única |
   |---|---|
   | regra que vale pra todos os agentes | `CLAUDE.md` > Regras |
   | preferência padrão (oferta pode trocar) | `referencias/padroes-da-agencia.md` > A |
   | escrita, idioma, tratamento, gíria por mercado | `referencias/escrita-humanizada.md` |
   | flows da Leona | `referencias/leona/padroes.md` ou o template em `referencias/leona/templates/` |
   | tráfego e campanha | `referencias/trafego.md` |
   | modelagem | `referencias/arquiteto-de-modelagem.md` |
   | página | `.claude/skills/pagina-low-ticket/` (SKILL.md ou references) |
   | criativo (duração, voz, legenda, edição) | skill de produção correspondente |
   | mineração | `.claude/skills/minerador-de-oferta/` |
   Se a regra contradiz outra em outro arquivo, troque a antiga (não deixe duas versões) e procure com `grep -rn` se algum agente repete a regra antiga.
4. **Registre** uma linha em `referencias/registro-de-regras.md` (data, regra, antes, agora, arquivo, pedido).
5. Dado privado (chave, id, telefone, nome de pessoa) nunca vai pro repositório: vai em `privado/config.json` (`python ferramentas/config.py iniciar` se não existir).
6. Não salve nada disso na memória pessoal da conta: o objetivo é que outra conta, clonando o repositório, aplique a mesma regra.
7. **Leve pra `main`** como o `CLAUDE.md` manda: commit, push, pull request e merge na hora. Depois confira que `origin/main` tem a mudança. Sem permissão de merge, passe o link do pull request ao Rafael.
8. Resposta: uma linha dizendo onde ficou, a partir de quando vale e que já está na `main`.
