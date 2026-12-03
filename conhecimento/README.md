# Conhecimento da agência (pesquisador de mercado)

Aqui fica o que a agência aprendeu estudando quem faz bom trabalho em marketing digital e em edição de vídeo com código e IA. O dono é o agente `pesquisador-de-mercado` (`.claude/agents/18-pesquisador-de-mercado.md`). Todos os agentes consultam.

## Achar uma nota pela tarefa
Não precisa lembrar autor nem nome de arquivo: descreva o que quer fazer.
```
python ferramentas/pesquisa.py buscar "mostrar ficha no celular"
python ferramentas/pesquisa.py buscar "legenda sincronizada palavra" --area edicao
python ferramentas/pesquisa.py buscar "muita conversa no WhatsApp e pouco pagamento" --area marketing
```
A busca usa o campo `tarefas:` do cabeçalho de cada nota, o título e o texto, com sinônimos em PT, ES e EN. Por exemplo, celular também acha phone, tablet e mockup; ficha também acha pdf, molde e apostila.

## Organização
| Pasta ou arquivo | O que tem |
|---|---|
| `marketing/` | Uma nota por ideia: procedimento, contexto, evidência (opinião, experiência relatada, demonstração ou teste com dados), resultado, limitações, divergências e aplicação. Cabeçalho com tema, mercado, canal e etapa da oferta |
| `edicao-de-video/` | Uma nota por técnica: efeito observado (com segundo), problema que resolve, ferramenta e método, insumos, grau de verificação, aplicação, limitações e fonte |
| `edicao-de-video/palavras-chave.json` | Banco de buscas em rodízio (`pesquisa.py termos`): Claude em geral, Remotion, HyperFrames, ferramentas da comunidade, formatos de anúncio, problema de edição, PT, ES e hashtags. Cresce com o que aparece nas buscas |
| `edicao-de-video/referencias.jsonl` | Todas as referências de edição com Claude, de qualquer tamanho (dedupe pelo link), "a examinar" ou "examinada", com o efeito e o segundo |
| `provas/` | Provas pequenas da agência com material fictício (o que foi reproduzido de verdade) |
| `propostas/` | Mudanças de regra sugeridas pela pesquisa, cada uma com plano de teste. Só viram regra com o ok do Rafael (skill `/aprender`) |
| `fontes.json` | Quem é cada fonte: perfil original, mercado ou especialidade, como foi descoberta, o conteúdo concreto que justificou, se é acompanhada sempre ou foi um post só, e se a identidade foi confirmada |
| `vturb/inventario.json` | Inventário do canal da VTurb (dedupe pelo id do YouTube), com status, blocos estudados, lacunas e ponto de retomada de cada episódio |
| `vturb/COBERTURA.md` | Cobertura, qualidade e lacunas, separados (gerado) |
| `rotinas.json` | Frequência das quatro rotinas e onde rodam (editável) |
| `estado/` | Cursores por fonte, execuções, registro de navegador (sem dado de sessão), alertas enviados, pendências (só pela ferramenta) |
| `PAINEL.md`, `painel.json` | Resumo pro Rafael e pro escritório (gerado) |

## Regras
- Todo aprendizado aponta pra fonte, com link e minuto. A citação é curta; a análise é nossa.
- Ideia repetida entra na nota que já existe, como exemplo novo ou divergência. Não se cria nota duplicada.
- Número de dinheiro sempre diz se é faturamento, lucro ou investimento.
- Nota não é regra. Regra muda só por proposta aprovada.
