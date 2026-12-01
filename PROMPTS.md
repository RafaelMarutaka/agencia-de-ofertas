# Prompts pra usar no Projeto (na ordem)

Copie e cole um de cada vez. Espere ele terminar antes de mandar o próximo.

## Etapa 1: configurar (uma vez só)

**Prompt 1: conhecer a base**
```
Leia o CLAUDE.md, o README.md, todos os agentes em .claude/agents e as referências em referencias/. Depois me diga em poucas linhas: quais agentes você reconhece, quais skills estão disponíveis pra você agora (liste as que estão em .claude/skills e as da minha conta) e quais conectores você enxerga (Meta Ads, Leona, Wiapy, Higgsfield, Google Drive, ElevenLabs, Utmify). Não execute nada ainda.
```

**Prompt 2: instalar as ferramentas**
```
Instale as ferramentas recomendadas no README: o plugin humanizer (blader/humanizer), o plugin hyperframes (heygen-com/hyperframes) e o playwright-cli com as skills dele. Depois confirme que cada um está funcionando com um teste rápido e me diga o que não deu certo.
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

**Prompt 5: só minerar**
```
/minerar devocional e oração, Brasil, X1 e Direct
```
Depois, pra aprofundar um achado:
```
Analisa o achado número X e gera as 10 ideias pelo método dos 6 pilares.
```

## Etapa 3: oferta completa

**Prompt 6: rodar a esteira**
```
/nova-oferta [cole aqui o link do concorrente OU escreva o nicho], mercado [BR / MX / LATAM], canal [X1 / Direct / os dois]. Orçamento de IA pro teste: [X] créditos. Pode usar UGC com modelo potente: [sim/não].
```
Ele vai parar em 4 momentos. Respostas prontas:
- Parada 1 (ideias): `Segue com a ideia número X.`
- Parada 2 (ficha): `Ficha aprovada, pode seguir.` ou `Muda o preço pra R$X e segue.`
- Parada 3 (cadastro e flow): `Pode cadastrar o produto e criar o flow.`
- Parada 4 (créditos): `Pode gerar.` ou `Corta as cenas X e Y e gera o resto.`

**Prompt 7: publicar (só quando você quiser)**
```
Revisei tudo da oferta [nome]. Pode publicar a campanha [nome da campanha] com orçamento de R$[X]/dia.
```

## Etapa 4: depois que a campanha rodar

**Prompt 8: leitura dos resultados**
```
Puxa os resultados da campanha [nome] dos últimos [3] dias na Meta Ads e na Utmify. Me diz CPA por anúncio, quais passaram do CPA máximo da ficha, e o que você pausaria, duplicaria ou testaria. Não altere nada sem eu mandar.
```

**Prompt 9: nova rodada de criativos**
```
Na oferta [nome], gera mais 6 criativos baseados nos 2 anúncios com melhor CPA. Usa a biblioteca de cenas antes de gerar cena nova e me mostra a estimativa de créditos antes.
```

**Prompt 10: oferta irmã**
```
Pega a oferta [nome], que está vendendo, e roda o gerador de ideias em cima dela pra achar a próxima oferta pro mesmo público. Me mostra o top 3.
```

## Escritório 3D

**Abrir o escritório (no Claude Code do seu PC)**
```
/escritorio
```
Ou no terminal, na pasta do repositório: `python escritorio/servidor.py --github` e abra http://127.0.0.1:8765

**Status com o CEO**
```
Bom dia, CEO. Como tá tudo?
```
