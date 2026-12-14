## Etapa 5. Validação e escolha

Aplique `referencias/mineracao.md` e `references/sinais-e-pontuacao.md`. Refaça a conferência após aplicar os descartes do ticket, do 32 e do 18. Só entregue como completa uma lista com **10 ou mais ofertas distintas por canal**, **3 dias ou mais**, **10 ativos em TSL**, **10 em VSL** e **5 em X1**. Use o mínimo maior se solicitado. Notas de **0 a 10**.

Em low ticket, aplique os sete testes do filtro de concepção. Com três ou mais reprovações, inclua um risco em `riscos` explicando os testes reprovados. Separe Observado, Alegação do anunciante, Leitura e Não consegui ver.

Salve o relatório conforme `references/formatos-de-saida.md`. Rode `python ferramentas/mineracao.py conferir <arquivo.json>`. Se faltar oferta ou houver dúvida sobre um destino, continue no canal deficitário. Registre progresso parcial em interrupção real. Não promova pendências para preencher a meta.

**Escolha da referência.** Mostre todos os resultados classificados em tabelas por canal com os links clicáveis, ativos, dias, nota e justificativa. Identifique as linhas como X1-01, TSL-01, VSL-01 e assim por diante. Pergunte “Qual eu destrincho?”. Se houver delegação, explique em uma linha qual escolheu e por quê, com `--delegada --motivo`. A escolha da modelagem ocorre depois.

### Trava da oferta escolhida

Depois que o operador escolhe (ou manda um link), a oferta original fica travada:
- **Não minerar ofertas novas** nem trazer outras opções. Busca de apoio (comparáveis do mesmo motor, comentários) pode, sempre rotulada **comparável**, nunca como opção nova.
- **Achado lateral:** se a busca de apoio achar algo muito melhor, citar numa linha no fim da entrega, com link da Biblioteca, sem mudar o rumo.
- Trocar de referência depois só se o operador pedir: `python ferramentas/oferta.py escolha <id> referencia "<novo link>"` (a ferramenta marca raio-X e o que vem depois pra revisar).

## Etapa 6: cartão da referência escolhida

Assim que o operador escolher (ID da linha com canal, link, texto da página, prints ou transcrição da VSL):

1. Registrar a escolha: `python ferramentas/oferta.py escolha <id> referencia "<link da Biblioteca ou do destino>" --titulo "<produto traduzido> (<anunciante>)"` (com `--delegada --motivo "<por quê>"` se ele delegou).
2. Preencher `ofertas/<id>/01-referencia/referencia.md` (modelo em `ferramentas/modelos/oferta/01-referencia/`): identificação, **fontes** (Biblioteca da página, anúncio mais antigo ativo, busca que achou, destino, checkout público), **destino** (X1 direto, TSL ou VSL, com link e evidência do percurso), **evidências só deste produto** (ativos, duplicação, dias no ar, variações, espelhos, orgânico, preço visto) com os rótulos Observado / Alegação do anunciante / Leitura / Não consegui ver, e o que o raio-X ainda precisa ver.
3. Material que o operador mandou (texto da página, prints, transcrição da VSL) vai pra `ofertas/<id>/01-referencia/fontes/` sem edição. Se ele estiver mandando em partes, esperar ele dizer que terminou.
4. `python ferramentas/oferta.py fase <id> referencia concluida --nota "<produto> escolhido"` e passar a bola pro analista de oferta (raio-X).

Daqui em diante a esteira segue conforme a profundidade (etapa 1): só a lista para aqui; "+ raio-X" vai até as 10 modelagens; "esteira completa" segue o `/nova-oferta`.

## Mensagem final no chat

Curta, em português: as tabelas por canal (ou a referência gravada), onde salvou, o que não conseguiu ver e o que o operador precisa fazer (escolher a oferta original, abrir tal link no PC). Se houver, a linha de "Achado lateral".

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
- [ ] Conferência aprovada com o mínimo por canal, notas justificadas e a pergunta "Qual eu destrincho?".
- [ ] Depois da escolha: escolha registrada no `oferta.json`, cartão `01-referencia/referencia.md` preenchido, fontes salvas.
- [ ] Zero travessão e nenhum molde de IA.
