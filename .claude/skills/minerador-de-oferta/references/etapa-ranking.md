## Etapa 5: validação, ranking e parada da escolha

Nota de 1 a 5 e checagens que tiram ponto: `references/sinais-e-pontuacao.md`.

Em low ticket, passar cada candidata pelos 7 testes do filtro de concepção. Oferta que reprova 3 ou mais perde ponto e entra com o motivo ("leitura pelo filtro de concepção: reprova em específico, fácil de começar e entrega"). Não descartar só por parecer "mais uma": julgar pela concepção. No top 5, cada linha pode levar a concepção no molde `necessidade + conteúdo organizado + forma de uso` quando couber.

Em todo achado separar com rótulo: **Observado**, **Alegação do anunciante**, **Leitura**, **Não consegui ver**. Sinal comercial não é venda: escrever "sinal" ou "indício", nunca "está vendendo X" ou "fatura Y".

Salvar o arquivo de mineração (formato em `references/formatos-de-saida.md`).

**Parada da escolha:** mostrar o top 5 curto e parar pro operador escolher a **oferta original**. Esta escolha é dele; a da modelagem vem depois e é outra. Se ele delegar ("pode escolher"), seguir com a #1, dizer qual foi e por quê numa linha e registrar com `--delegada --motivo`.

Formato da parada, tudo em português com o nome do produto traduzido, uma linha por achado (um produto por linha, nunca o anunciante inteiro somado):
`1. <anunciante>: <produto traduzido> (<mercado>, <faixa de ticket>), <sinal principal, ex.: 35 ativos, mesmo título, 1,5 dia>, nota <n>. <link da Biblioteca> · destino: <link>`
No fim: "Qual eu destrincho?"

### Trava da oferta escolhida

Depois que o operador escolhe (ou manda um link), a oferta original fica travada:
- **Não minerar ofertas novas** nem trazer outras opções. Busca de apoio (comparáveis do mesmo motor, comentários) pode, sempre rotulada **comparável**, nunca como opção nova.
- **Achado lateral:** se a busca de apoio achar algo muito melhor, citar numa linha no fim da entrega, com link da Biblioteca, sem mudar o rumo.
- Trocar de referência depois só se o operador pedir: `python ferramentas/oferta.py escolha <id> referencia "<novo link>"` (a ferramenta marca raio-X e o que vem depois pra revisar).

## Etapa 6: cartão da referência escolhida

Assim que o operador escolher (número do top 5, link, texto da página, prints ou transcrição da VSL):

1. Registrar a escolha: `python ferramentas/oferta.py escolha <id> referencia "<link da Biblioteca ou do destino>" --titulo "<produto traduzido> (<anunciante>)"` (com `--delegada --motivo "<por quê>"` se ele delegou).
2. Preencher `ofertas/<id>/01-referencia/referencia.md` (modelo em `ferramentas/modelos/oferta/01-referencia/`): identificação, **fontes** (Biblioteca da página, anúncio mais antigo ativo, busca que achou, destino, checkout público), **destino** (página TSL ou VSL, com link), **evidências só deste produto** (ativos, duplicação, dias no ar, variações, espelhos, orgânico, preço visto) com os rótulos Observado / Alegação do anunciante / Leitura / Não consegui ver, e o que o raio-X ainda precisa ver.
3. Material que o operador mandou (texto da página, prints, transcrição da VSL) vai pra `ofertas/<id>/01-referencia/fontes/` sem edição. Se ele estiver mandando em partes, esperar ele dizer que terminou.
4. `python ferramentas/oferta.py fase <id> referencia concluida --nota "<produto> escolhido"` e passar a bola pro analista de oferta (raio-X).

Daqui em diante a esteira segue conforme a profundidade (etapa 1): só a lista para aqui; "+ raio-X" vai até as 10 modelagens; "esteira completa" segue o `/nova-oferta`.

## Mensagem final no chat

Curta, em português: o top 5 (ou a referência gravada), onde salvou, o que não conseguiu ver e o que o operador precisa fazer (escolher a oferta original, abrir tal link no PC). Se houver, a linha de "Achado lateral".

---

## Regras fixas (toda etapa)

1. **Nunca inventar** número de vendas, faturamento, prova social, depoimento, dado de público, tamanho de mercado ou promessa de saúde ou renda. Não verificado vira "não consegui ver". Alegação do anunciante leva "alegação, não verificada".
2. **Link da Biblioteca de todo anunciante citado**, sem exceção (página e, quando der, o anúncio).
3. **Sinal não é venda.** "Sinal", "indício", nunca "está vendendo" ou "fatura".
4. **Uma oferta por linha:** página com vários produtos é separada antes de contar ou recomendar.
5. **Não copiar** material do concorrente. Modelar a lógica, conteúdo próprio.
6. **Não comprar**, não preencher checkout, não iniciar conversa com concorrente ou lead.
7. **Tudo volta em português do Brasil** (nome do produto, promessa, gancho, comentário traduzidos, com "(tradução)"). Fica no original só o termo de busca (com tradução), o nome da página, links e palavras sem tradução boa. Moeda como está, com o valor aproximado em reais quando ajudar.
8. **Texto humanizado** nos nomes e resumos (`referencias/escrita-humanizada.md`).
9. **As duas escolhas são do operador e são separadas:** aqui ele escolhe a oferta original; a modelagem ele escolhe depois, entre as 10. Escolha delegada: fazer, registrar o motivo.
10. **Créditos pagos:** esta skill não gera imagem nem vídeo.
11. **Contas de anúncio:** "a definir pelo operador".
12. **Saúde, educação, técnico:** "precisa revisão profissional". **Religião e temas sensíveis:** nada sobre a fé ou característica pessoal do público.
13. **Repetição:** achado anterior só com "já minerado em <data>" e o que mudou.
14. **Falha de ferramenta:** registrar, seguir, listar no fim.

## Checklist final (rodar antes de entregar)

- [ ] Todo anunciante citado tem link da Biblioteca (página; anúncio quando der) e o destino.
- [ ] Uma linha por produto; irmãos separados; contagens só do produto.
- [ ] Toda frase entre aspas tem link de fonte.
- [ ] Observado, alegação, leitura e "não consegui ver" separados.
- [ ] Buscas usadas listadas, incluindo as de 0 resultado.
- [ ] Mineração na faixa de ticket pedida.
- [ ] Top 5 com o porquê e a pergunta "Qual eu destrincho?".
- [ ] Depois da escolha: escolha registrada no `oferta.json`, cartão `01-referencia/referencia.md` preenchido, fontes salvas.
- [ ] Zero travessão e nenhum molde de IA.
