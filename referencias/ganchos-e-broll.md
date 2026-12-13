# Da pesquisa viral à edição

O CEO coordena. Na criação nova, a pesquisa começa com a ficha aprovada e corre em paralelo com o briefing e o plano de mídia. O copywriter lê o resultado antes de fechar os hooks. Na edição avulsa preserve os originais e aplique a regra de vídeo à nova versão. Na variação de peça validada prevalece `referencias/variacoes.md`. Só pesquise outra abertura ou outro fundo se essa for a variável em teste.

## Regra de vídeo para toda peça

Vale para criação, edição, variações, cada hook de VSL, White, Black e todos os mercados. Dê prioridade a esta regra sobre sugestões de cenas ou imagens nas referências de produção.

- **Abertura em movimento desde 0 s.** Escolha um trecho que já comece com ação visível do nicho. Exemplo para costura pet, uma tesoura já cortando o tecido na curva do molde. Corte qualquer pausa inicial. Não abra com capa, foto, cartela, tela parada, mockup, fade do preto, montagem de imagens ou animação de foto. Legendas sobre a ação são permitidas.
- **Vídeo é a base da peça inteira.** Use ação também no corpo e mantenha a demonstração ou o contexto visual até o CTA. Um clipe curto seguido de slides não atende. Imagens servem só de apoio após o gancho, como uma prévia do produto sobre vídeo. Zoom, transição, música, legenda ou exportar fotos em MP4 não criam ação. Não gere anúncio só de imagens nem entregue um anúncio estático para completar o lote.
- **Se faltarem vídeos, faça a busca online da seção 2 antes de propor IA.** Se não houver material autorizado, avance no roteiro e na seleção, registre as falas descobertas e deixe a peça pendente. Não feche o vídeo com imagens substitutas. Sem mudar o original, ajuste aberturas paradas nas variações e anote a mudança para preservar a interpretação do teste.
- **Revisão por ID.** Antes da entrega, assista à abertura no mudo desde 0 s e ao corte completo. Em `criativos.md`, registre a ação de abertura e os clipes usados no corpo com seus tempos. O revisor devolve qualquer peça fora da regra ao diretor e ao editor. Sem reprodução ou evidência de movimento, marque a conferência como pendente.

## 1. O que prende a atenção

O pesquisador salva a amostra em `10-anuncios/organico.json` na pasta privada da oferta. Use uma lista de objetos como o esquema abaixo. Preencha o link com a página real do vídeo e os campos com o que conseguiu verificar.

```json
[{
  "plataforma": "TikTok", "url": "<link direto>", "autor": "<perfil>",
  "mercado": "<mercado>", "publicado": null, "consultado": "<data ISO>",
  "views": null, "likes": null, "comentarios": null, "compartilhamentos": null,
  "seguidores": null, "retencao": null, "duracao_s": null,
  "abertura": "<ação vista nos primeiros três segundos>"
}]
```

Use contagens inteiras sem separadores, null para números ocultos e um campo de observações para estimativas. Execute `python ferramentas/criativos.py ranking <id>`. O comando lê o arquivo local e separa as plataformas, com até dez líderes por visualizações e dez por curtidas. Remove links repetidos, calcula curtidas por visualização, visualizações por seguidor e interação observável quando há dados completos. Um vídeo sem métricas suficientes fica fora do respectivo ranking. Não misture percentuais calculados com conjuntos diferentes de métricas.

Para o relatório final `10-anuncios/organico.md`, compare as duas listas. Priorize coincidências, exemplos pertinentes à oferta e padrões recorrentes em perfis distintos. Mostre também um destaque relativo ao tamanho do perfil sempre que relevante. Informe o tamanho da amostra e as fontes inacessíveis. Um top da amostra não representa toda a plataforma.

Para cada referência selecionada, descreva o primeiro quadro, o movimento, o sentido da primeira frase, o texto em tela, a virada até 3 s, a curiosidade aberta e como ela é resolvida. Separe observação de interpretação. O copywriter transforma a hipótese em abertura própria para o idioma, o canal e o ângulo escolhidos. Registre no ID do anúncio o link de inspiração e o que foi adaptado. Preserve um hook por ângulo no primeiro teste, salvo formato solicitado. Para decidir escala, confronte retenção, custo e compras conciliadas conforme `referencias/analise-integral.md`.

Exemplo de adaptação para moldes de roupa pet. Se a referência começa comparando dois tamanhos, abra com uma mão puxando a fita métrica sobre dois moldes próprios. Pergunte “Qual medida muda o tamanho da roupa do seu cachorro?”. Mostre a resposta usando o produto real. A narração, o texto e o vídeo de terceiros ficam fora do anúncio.

## 2. Onde conseguir a cena

- Use o produto e os arquivos autorizados do operador para demonstrações. Para cenas de apoio, consulte o índice do nicho em `python ferramentas/dados.py cenas`. Reutilize o que combina e cuja permissão continua válida.
- Para cada lacuna, pesquise na internet. **TikTok primeiro**. Use a ação, o objeto e o contexto do nicho no idioma do mercado. Exemplo de consulta para a Argentina, `cortando molde ropa para perro`. `python ferramentas/criativos.py buscar "cortando molde ropa para perro"` gera os links em ordem de busca, sem chave. Abra os resultados no navegador. Aproveite a pesquisa do agente 15 quando já cobrir a cena.
- Prefira vídeos relevantes com bom desempenho observável na amostra da seção 1. Confira a ação no vídeo e anote link, métricas visíveis, data, trecho e situação da autorização. Um viral é pista de atenção. Não comprova vendas nem concede licença. Use o próprio clipe somente se houver autorização comercial documentada que cubra o anúncio, a edição e o mercado. Material de concorrente fica fora. Sem autorização, reproduza a lógica da cena com outra gravação autorizada.
- Se o TikTok bloquear o acesso, faltar permissão ou a ação não aparecer, registre a lacuna e siga com Reels, Shorts, Pexels, Pixabay e Mixkit. Respeite as mesmas condições de uso. Não dependa de login para avançar nas outras fontes. Pesquise por ação, objeto e enquadramento em inglês e no idioma do mercado. Se a página mudar, use a busca do próprio site. Confira a página individual, o crédito exigido, a licença aplicável ao ativo e o uso comercial pretendido antes de baixar. Não presuma que todo item de um banco é livre. Descarte itens editoriais, patrocínios, marcas destacadas, falsa recomendação pessoal ou restrições incompatíveis. Registre dúvidas como pendências.
- Exemplo de busca para “costure a primeira peça” com `sewing machine needle close up`. Para “veja o caimento”, use `dog wearing sweater walking`. Uma foto genérica de um cachorro não demonstra o caimento do molde vendido.
- Para um banco completo do nicho, tente reunir 30 a 50 clipes aprovados entre 60 a 80 candidatos quando houver variedade útil. Para uma peça, cubra as falas e evite baixar material sem uso. Prefira vertical 9:16, nítido, iluminado e com espaço para legenda. Confira o trecho inteiro e os cortes. Rejeite texto, marca d’água, logos, baixa resolução e duplicatas visuais. Use uma prancha a 1 quadro/s para triagem. Retire o áudio original e use trechos de 1,5 a 3,5 s conforme a fala. Em horizontal, preserve a ação e use fundo desfocado quando necessário.
- Se ainda faltar um clipe, proponha uma gravação própria ou vídeo gerado com ação visível. Só gere mídia paga após estimativa por lote e aceite, conforme `referencias/video-ia-economia.md`. Mantenha 720p, até 15 s por cena e modelo caro só para UGC.

## 3. Entrega e conferência

Mantenha os arquivos na biblioteca privada por nicho ou na oferta. Atualize o `indice.md` do nicho com descrição, origem, licença, hash, duração e usos. Em `10-anuncios/broll/plano.md` associe ID, frase, tempo na narração, ação, fonte, corte, qualidade, aprovação e eventuais lacunas. Pré-seleção, descarte e mídia gerada ficam separados dos clipes de banco ou próprios aprovados.

Em `10-anuncios/broll/manifesto.json` salve uma lista dos clipes próprios, de banco ou de redes sociais com permissão verificada. Use caminhos relativos à raiz de dados privados. Exemplo de estrutura para substituir pelos metadados reais:

```json
[{
  "peca": "A1-G1", "fala": "Costure a primeira peça",
  "arquivo": "biblioteca-cenas/costura/agulha.mp4",
  "origem": "<página individual ou material próprio>",
  "autor": "<autor>", "licenca": "<link da licença ou autorização registrada>",
  "conferido_em": "<AAAA-MM-DD>", "uso_comercial": true,
  "inicio_s": 1.5, "fim_s": 4.0
}]
```

Rode `python ferramentas/criativos.py conferir <id>` antes de editar. O comando usa ffprobe para conferir vídeo, dimensões e intervalos. O SHA-256 identifica arquivos idênticos. Reuso entre peças é permitido e deve aparecer no plano. A autorização e a correspondência visual são verificadas pelo diretor e pelo revisor. Sem ffprobe, confira os tempos manualmente e declare a limitação. Não inclua mídia duvidosa.

O CEO registra com `python ferramentas/oferta.py fase <id> organico concluida` após conferir o relatório, inclusive se parcial com lacunas descritas. Para B-roll, use `fase <id> broll em_andamento` e depois `concluida` quando o plano cobrir as cenas. Em edição com vídeo suficiente e sem novos fundos ou quando a etapa for dispensada, use `nao_se_aplica --nota "motivo"` na etapa correspondente. Para entregas incompletas registre o que falta. Nenhum bloqueio de rede autoriza inventar dados ou gastar créditos.
