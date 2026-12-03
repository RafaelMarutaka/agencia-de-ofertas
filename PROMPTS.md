# Prompts pra usar no Projeto (na ordem)

Copie e cole um de cada vez. Espere ele terminar antes de mandar o próximo.

## Etapa 1: configurar (uma vez só)

**Prompt 1: conhecer a base**
```
Leia o CLAUDE.md, o README.md, todos os agentes em .claude/agents e as referências em referencias/. Depois me diga em poucas linhas: quais agentes você reconhece (são 17), quais skills estão disponíveis pra você agora (liste as que estão em .claude/skills e as da minha conta) e quais conectores você enxerga (Meta Ads, Leona, Wiapy, Higgsfield, Google Drive, ElevenLabs, Utmify). Não execute nada ainda.
```

**Prompt 2: instalar as ferramentas**
```
Instale as dependências do repositório (`pip install -r requirements.txt` e `python -m playwright install chromium`) e as ferramentas recomendadas no README: o plugin humanizer (blader/humanizer), o plugin hyperframes (heygen-com/hyperframes) e o playwright-cli com as skills dele. Rode `python -m unittest discover -s testes`. Depois confirme que cada um está funcionando com um teste rápido e me diga o que não deu certo.
```

**Prompt 3: fontes das páginas modelo**
```
Siga a seção "Fontes (tipografia): a preencher" de referencias/modelos-de-pagina.md: abra vetilustrada.netlify.app, massoterapiachinesa.netlify.app e missaguia.netlify.app com o playwright-cli, extraia fonte de título, fonte de texto, cor do botão principal, cor de destaque e cor de fundo de cada uma, preencha o arquivo e faça commit.
```

**Prompt 4: conferir os templates da Leona**
```
Liste os flows da Leona e confira se os ids em referencias/templates-leona.md ainda existem e batem com os nomes. Corrija o arquivo se algo mudou e faça commit. Não altere nenhum flow.
```

## Etapa 2: primeiro teste sem gastar nada

**Prompt 5: só minerar** (`/minerar` e `/minerador-de-oferta` são o mesmo comando)
```
/minerar devocional e oração, Brasil, X1 e Direct
```
Ele mostra o top 5 com links e destino e pergunta "Qual eu destrincho?".

## Etapa 3: oferta completa

**Iniciar**
```
/nova-oferta atlas visual de fisioterapia, mercado MX, canal os dois
```
```
/nova-oferta https://www.facebook.com/ads/library/?id=123456 (essa é a oferta que eu quero modelar)
```
```
/nova-oferta vou colar o texto da página do concorrente em partes, espera eu dizer "terminei"
```
O escritório abre sozinho no navegador (ou ele te diz como abrir, se estiver na nuvem).

**Escolher** (duas escolhas separadas)
- Oferta original: `Destrincha a 3.` ou `Escolhe você.` (ele escolhe e registra o motivo)
- Modelagem: `A 4.` ou `Quero a vermelha das impressoras.`
- Ficha: `Ficha aprovada, pode seguir.` ou `Muda o preço do Completo pra R$24,90 e segue.`
- Cadastro e flow: `Pode cadastrar o produto e criar o flow.`
- Créditos: `Pode gerar.` ou `Corta as cenas X e Y e gera o resto.`

**Seu material** (depois da ficha aprovada, quando quiser; a agência não espera)
```
/oferta Atlas: já fiz o PDF, usa essa capa e essas três páginas na página de vendas
```
Anexe os arquivos na conversa ou coloque em `ofertas/<id>/06-produto/` (`capa/`, `amostras/`, `final/`, `bonus/`). A agência registra, faz os mockups e troca só as peças que usam esse material.
```
/oferta Atlas: o produto está pronto, usa esse link https://drive.google.com/...
```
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
/oferta troca o preço do Premium do Atlas pra R$27,90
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
Preserva a concepção, os planos e os bônus aprovados e mostra só os achados e as lacunas (bônus sem momento de uso, bump que repete o que o plano já inclui, upsell em aberto).
```
/oferta Atlas: me sugira um upsell
```
Olha as ofertas irmãs e o feedback de quem comprou, diz a força da evidência e deixa o checkout como está até você aprovar ("aprova a S-xxxxxx").
```
/oferta Atlas: o que escolhemos na escada e por quê?
```

**Linguagem do público na copy**
```
/oferta Atlas: revisa a TSL usando a linguagem que o GPS achou
```
```
/oferta Atlas: o que os clientes perceberam depois de comprar?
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
/trafego Atlas, últimos 3 dias
```
```
/trafego Atlas: qual anúncio vendeu e a que custo? No X1, onde os leads param?
```
Ele cruza Meta Ads, Utmify, Leona e checkout no mesmo período, separa dado ausente de zero venda e recomenda manter, pausar, retestar ou escalar. Só lê: quem pausa, escala ou muda orçamento é você, no Gerenciador.

**Contar o que mudou ou o que deu errado** (vai pro histórico da oferta, sem formulário)
```
/aprendizado Atlas: troquei o gancho do A1 hoje, agora abre mostrando a ficha no celular
```
```
/aprendizado Atlas: o checkout do Premium estava abrindo o Básico desde terça
```
```
/aprendizado Nacimiento: mudei a primeira mensagem do México pra um áudio
```

**Métricas diárias por anúncio e por peça** (gestor de tráfego; dados no repositório privado)
```
/trafego Moldes Pet: já subi a campanha, conta act_..., campanha 1202...; acompanha e importa o histórico
```
```
/trafego os dados estão em dia? Qual foi a última sincronização e que dias faltam?
```
```
/trafego Em qual conta rodei a oferta de moldes pet e quais foram os quatro melhores criativos por CPA?
```
```
/trafego Compara esses quatro por gasto, CTR de link, CPC, compras, CPA e receita. Mostra o período e abre os vídeos.
```
```
/trafego Qual teve o melhor gancho pelos dados de visualização e qual trouxe mais compradores?
```
```
/trafego Esse criativo sempre foi caro ou perdeu desempenho depois? Mostra dia a dia.
```
```
/trafego Quais anúncios trouxeram conversa barata no X1, mas pouca compra confirmada?
```
```
/trafego Na campanha Direct, o problema apareceu no anúncio, no carregamento da página, na VSL ou no checkout? O que conseguimos verificar?
```
```
/trafego Já usamos esse mesmo vídeo em outra oferta ou destino? Como ele se saiu lá?
```
```
/trafego Por que abandonamos esse anúncio e o que sabemos hoje que ainda não sabíamos na época?
```

**Perguntar ao histórico**
```
/aprendizado Atlas: abre o histórico e mostra o que mudou desde a última rodada
```
```
/aprendizado Atlas: por que abandonamos o gancho A1? O problema estava no anúncio ou mais à frente?
```
```
/aprendizado Nacimiento: quais dúvidas apareceram antes do Pix ou OXXO e também entre quem pagou?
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
```
/aprendizado qual aprendizado do X1 merece ser considerado no Direct e o que muda entre os contextos?
```
```
/aprendizado com os dados que temos hoje, qual decisão você tomaria primeiro?
```

**Nova rodada de criativos**
```
/oferta Atlas: gera mais 6 criativos baseados nos 2 anúncios com melhor CPA. Usa a biblioteca de cenas antes, me mostra a estimativa de créditos e me dá um pacote de montagem novo só com eles.
```

**Oferta irmã**
```
/nova-oferta a partir da oferta do Atlas (que está vendendo): gera as 10 modelagens pro mesmo público
```

**GPS solto**
```
/gps-da-oferta acha as dores de quem cuida de idoso em casa, Brasil
```

## Pesquisa de mercado (roda sozinha)

**Ligar as rotinas** (uma vez, no Claude Desktop, com a pasta do repositório aberta)
```
/pesquisa agendar
```
Ele cria quatro tarefas agendadas no Claude Desktop, com as frequências de `conhecimento/rotinas.json`: VTurb a cada 3 h, novidades a cada 6 h, edição terça e sexta, descoberta toda segunda. Depois confere qual já rodou pelo agendador. Pra mudar a frequência, edite o arquivo e peça de novo.

**Perguntar**
```
/pesquisa O que você aprendeu de novo?
```
```
/pesquisa Quanto da VTurb já foi estudado?
```
```
/pesquisa Quem você descobriu esta semana?
```
```
/pesquisa O que apareceu de bom sobre vídeos editados com Claude?
```
```
/pesquisa Que técnica de edição já estudamos que serviria para este criativo? (cola o roteiro ou diz a oferta)
```
```
/pesquisa roda agora a rotina de edição
```

## Escritório 3D

```
/escritorio
```
Ou no terminal, na pasta do repositório: `python escritorio/abrir.py` (local) ou `python escritorio/abrir.py --github` (agentes na nuvem).

**Status com o CEO**
```
Bom dia, CEO. Como tá tudo?
```
