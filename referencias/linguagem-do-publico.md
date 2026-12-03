# Linguagem do público (fonte única)

Dono: `gps-da-oferta` (com o `pesquisador-de-publico`). Quem consulta: `copywriter-pagina` (TSL), skill `arquiteto-vsl` (roteiro de VSL), `estrategista-de-oferta` (jornada do comprador). Comandos: `ferramentas/gps_contagem.py --linguagem`.

## 1. O que é e quando entra
Durante a coleta normal do GPS, nas **mesmas fontes** (YouTube, comentários em anúncios, TikTok, avaliações de apps), o GPS anota como o público fala: palavras do nicho, verbos, gírias, expressões regionais, comparações e ditados. Não é outra pesquisa: é uma seção a mais do relatório que já existe (`04-gps/gps.md` > "Linguagem do público"), com os trechos em `04-gps/linguagem.jsonl`.

**Reaproveitar antes de coletar.** Se a oferta (ou uma oferta irmã do mesmo país e idioma) já tem `coleta.jsonl` ou `linguagem.jsonl` que atendem ao pedido, extraia a linguagem do que já foi coletado e só complete o que falta. Coleta nova só quando a salva não cobre o público ou o pedido.

## 2. Cada expressão útil (uma linha no `linguagem.jsonl`)
| Campo | O quê |
|---|---|
| `trecho` | redação original, sem corrigir (México: espanhol mexicano como foi escrito) |
| `significado` | o que quer dizer naquele contexto, em português |
| `pais`, `regiao` | quando conhecidos |
| `fonte`, `link`, `data` | de onde veio; sem link não entra |
| `situacao` | em que situação apareceu (comentário num tutorial, avaliação de quem comprou, mensagem ao suporte) |
| `autor` | apelido ou página, só pra contar recorrência (nunca nome, telefone ou e-mail) |
| `perspectiva` | `antes_da_compra` ou `depois_da_compra` |
| `tema` | antes: `problema`, `ja_tentou`, `duvida`, `resultado_desejado`; depois: `percebeu_ao_usar`, `surpresa`, `expectativa_errada`, `dificuldade`, `nova_tarefa`, `pedido` |
| `tipo` | `palavra`, `verbo`, `giria`, `expressao`, `comparacao`, `ditado` |

- **Recorrente x isolada:** a ferramenta conta. Recorrente = a mesma expressão em 2 ou mais fontes ou autores; isolada = 1.
- **Gíria e ditado** só entram quando ajudam a comunicar algo com naturalidade. Isolada fica marcada "usar só se soar natural".
- **México:** busque e preserve em espanhol mexicano; o relatório explica em português.

## 3. Duas perspectivas
- **Antes da compra (lead):** como descreve o problema, o que já tentou, as dúvidas, o resultado que deseja.
- **Depois da compra (cliente):** o que só percebeu ao usar, o que surpreendeu, a expectativa que estava errada, onde teve dificuldade, que tarefa passou a querer fazer, o que pediu.
- Fontes de pós-compra: feedback, avaliações e suporte **que o Rafael autorizou**, e conversas da Leona só leitura. Conversa bruta, comprovante e dado pessoal não entram em arquivo nenhum; o trecho é a expressão, não a conversa. As ofertas reais ficam fora do repositório público (`referencias/portabilidade.md`); a ferramenta recusa linha com telefone ou e-mail.
- **Sem pós-compra:** a ferramenta escreve as perguntas em aberto. Nunca preencha com hipótese nem invente frase de cliente.

## 4. Como gerar
```bash
python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl > ofertas/<id>/04-gps/linguagem.md
```
A seção "Linguagem do público" do `gps.md` resume o `linguagem.md`: as expressões recorrentes de cada perspectiva e as perguntas em aberto.

## 5. Como os autores usam (sem refazer a coleta)
```bash
python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl --para tsl   # copywriter-pagina
python ferramentas/gps_contagem.py --linguagem ofertas/<id>/04-gps/linguagem.jsonl --para vsl   # arquiteto-vsl
```
Mesma evidência, uso do formato:
- **TSL (lida):** a expressão ajuda a nomear a dor, explicar o mecanismo, demonstrar o uso ou esclarecer uma objeção. O que veio do pós-compra ("imprimem só as fichas que usam mais") só entra depois de conferir no material do Rafael que aquilo é possível.
- **VSL (ouvida):** o roteirista escolhe o que soa natural em voz alta e faz a pessoa reconhecer a cena ("o creme pesou" na abertura de uma oferta capilar). Recorrente primeiro; trecho longo vira o sentido, não a frase.
- Vale também quando o pedido é só **revisar** uma página ou um roteiro existente.
- Sem cota de gíria. Fala de pesquisa **não vira depoimento**: não se atribui a "uma cliente", não ganha aspas de prova social e não leva nome.
- Os exemplos acima ilustram o método; cada oferta usa a própria pesquisa.
