# Prompts prontos (na ordem)

Copie e cole um de cada vez. Espere terminar antes de mandar o próximo.

## Etapa 1: configurar (uma vez só)

**Conhecer a base**
```
Leia o CLAUDE.md, o README.md, os agentes em .claude/agents e as referências em referencias/. Depois me diga em poucas linhas: quais agentes você reconhece (são 14), quais skills estão em .claude/skills e quais conectores você enxerga (Meta Ads, checkout, Google Drive, ElevenLabs, Utmify, Higgsfield). Não execute nada ainda.
```

**Instalar as ferramentas**
```
Instale as dependências do repositório (`pip install -r requirements.txt` e `python -m playwright install chromium`) e as ferramentas recomendadas no README: o plugin humanizer, o plugin hyperframes e o playwright-cli. Depois rode `python ferramentas/config.py iniciar` e `python ferramentas/config.py verificar` e me diga o que falta configurar.
```

## Etapa 2: primeiro teste sem gastar nada

**Só minerar** (`/minerar` e `/minerador-de-oferta` são o mesmo comando)
```
/minerar devocional e oração, Brasil, qualquer ticket
```
Ele mostra as melhores ofertas com links e destino (TSL ou VSL) e pergunta qual destrinchar.

## Etapa 3: oferta completa

**Iniciar**
```
/nova-oferta atlas visual de fisioterapia, mercado MX, página com VSL
```
```
/nova-oferta https://www.facebook.com/ads/library/?id=123456 (essa é a oferta que eu quero modelar)
```
```
/nova-oferta vou colar o texto da página do concorrente em partes, espera eu dizer "terminei"
```

**Escolher** (cada escolha é sua)
- Oferta original: `Destrincha a 3.` ou `Escolhe você.` (ele escolhe e registra o motivo)
- Modelagem: `A 4.` ou `Quero a vermelha das impressoras.`
- Ficha: `Ficha aprovada, pode seguir.` ou `Muda o preço do Completo pra R$47 e segue.`
- Cadastro: `Pode cadastrar o produto no checkout.`
- Créditos: `Pode gerar.` ou `Corta as cenas X e Y e gera o resto.`

**Seu material** (depois da ficha aprovada, quando quiser; a agência não espera)
```
/oferta Atlas: já fiz o PDF, usa essa capa e essas três páginas na página de vendas
```
Anexe os arquivos na conversa ou coloque em `ofertas/<id>/06-produto/` (`capa/`, `amostras/`, `final/`, `bonus/`). A agência registra, faz os mockups e troca só as peças que usam esse material.
```
/oferta Atlas: o que ainda falta de material meu?
```

**Retomar**
```
/nova-oferta continua a oferta do Atlas
```
```
/oferta abre minha oferta do Atlas
```

**Refazer só uma parte**
```
/oferta refaz só a página do Atlas, troca a imagem do topo pelo mockup novo
```
```
/oferta troca o preço do Premium do Atlas pra R$97
```
```
/oferta cria outra versão dos anúncios do Atlas com ganchos de dor
```
```
/oferta volta pra modelagem 4 no Atlas
```

**Escada e jornada do comprador**
```
/oferta Atlas: revise a jornada do comprador
```
```
/oferta Atlas: me sugira um upsell
```
Ele olha as ofertas irmãs e o feedback de quem comprou, diz a força da evidência e deixa o checkout como está até você aprovar.

**Linguagem do público na copy**
```
/oferta Atlas: revisa a TSL usando a linguagem que o GPS achou
```

**Subir na Meta (você cria a campanha no Gerenciador)**
```
/oferta Atlas: me mostra tudo que preciso para subir essa oferta na Meta
```
Ele abre `ofertas/<id>/11-campanha/montagem-manual.md`: por anúncio, qual arquivo usar, qual copy, qual botão e pra onde o clique leva (com as UTMs). A agência não cria nada no Gerenciador.

## Etapa 4: depois que você subir a campanha

**Vincular e analisar**
```
/trafego Atlas: já subi a campanha, esse é o ID 120212345678. Analisa os últimos três dias.
```
```
/trafego Atlas: qual anúncio vendeu e a que custo?
```
Ele cruza Meta Ads, Utmify e checkout no mesmo período, separa dado ausente de zero venda e recomenda manter, pausar, retestar ou escalar. Só lê: quem pausa, escala ou muda orçamento é você.

**Contar o que mudou ou o que deu errado** (vai pro histórico da oferta)
```
/aprendizado Atlas: troquei o gancho do A1 hoje, agora abre mostrando o produto no celular
```
```
/aprendizado Atlas: o checkout do Premium estava abrindo o Básico desde terça
```

**Métricas diárias por anúncio**
```
/trafego os dados estão em dia? Qual foi a última sincronização e que dias faltam?
```
```
/trafego Quais foram os quatro melhores criativos por CPA? Compara por gasto, CTR de link, CPC, compras e receita.
```
```
/trafego Esse criativo sempre foi caro ou perdeu desempenho depois? Mostra dia a dia.
```
```
/trafego O problema apareceu no anúncio, no carregamento da página, na VSL ou no checkout?
```

**Perguntar ao histórico**
```
/aprendizado Atlas: mostra o que mudou desde a última rodada
```
```
/aprendizado Atlas: qual versão da TSL e qual checkout estavam no ar quando as vendas caíram dia 12?
```
```
/aprendizado Atlas: em que minuto a VSL mostra o produto e quantas pessoas chegaram até lá?
```
```
/aprendizado já tivemos esse erro em outra oferta? Como resolvemos?
```

**Nova rodada de criativos**
```
/oferta Atlas: gera mais 6 criativos baseados nos 2 anúncios com melhor CPA. Me mostra a estimativa de créditos e me dá um pacote de montagem novo só com eles.
```

**Oferta irmã**
```
/nova-oferta a partir da oferta do Atlas (que está vendendo): gera as 10 modelagens pro mesmo público
```

**GPS solto**
```
/gps-da-oferta acha as dores de quem cuida de idoso em casa, Brasil
```

## Status
```
Como tá a oferta do Atlas? O que já foi feito e o que falta?
```
