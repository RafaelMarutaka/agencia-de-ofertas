# Formatos de saída

Tudo em português do Brasil (ver regra 7 do SKILL.md). Zero travessão.

## 1. Onde salvar

- Mineração: `ofertas/_mineracao/<AAAA-MM-DD>-<tema>.md` no repositório (e uma cópia em `/mnt/project-files/mineracao/` quando rodar num projeto com pasta compartilhada).
- Referência escolhida: `ofertas/<id>/01-referencia/referencia.md` (modelo em `ofertas/_modelo/01-referencia/referencia.md`) + material recebido em `ofertas/<id>/01-referencia/fontes/`. A escolha também vai pro `oferta.json` via `python ferramentas/oferta.py escolha <id> referencia ...`.
- Vídeos baixados: `ofertas/<id>/10-anuncios/referencias-organicas/` (fora do que vai pra anúncio).
- Raio-X, modelagens, GPS e ficha NÃO são desta skill (ver `OFERTA.md` da oferta pra saber onde cada um fica).
- Sem repositório na sessão: salvar no diretório de trabalho com os mesmos nomes e enviar os arquivos ao Rafael.

## 2. Arquivo de mineração

```
# Mineração <data>: <tema>, <mercados>

Fonte: <Biblioteca de Anúncios via conector | navegador>, só anúncios ativos. <orgânico: TikTok, Shorts, Reels, quais deram certo>.
Faixa de ticket: <faixa pedida>. Canal: <X1 | Direct | os dois>.
Tudo aqui é sinal comercial, não venda confirmada.
Limites: <o que não deu pra ver e por quê; "dias no ar" é mínimo>.

## Top 5 geral
| # | Anunciante | Produto (um por linha) | Mercado | Canal | Destino (link) | Preço | Anúncios ativos do produto | Duplicação | Dias no ar (mín.) | Orgânico | Nota |

## Por que cada um do top 5
1. <anunciante>: <o sinal principal, o que pesa a favor, o risco>. 2 a 3 linhas, com Observado / Alegação / Leitura quando couber.

## Tabelas por canal ou faixa (se pedido "os dois" ou mais de uma faixa)
### X1
| Anunciante | Produto | Mercado | Ativos | Dias | Nota |
### Direct
| Anunciante | Produto | Mercado | Ativos | Dias | Nota |

## Novas subindo (se pedido)
| Anunciante | Produto | Mercado | Ativos | Dias | Nota |

## Consolidadas (se pedido)
| Anunciante | Produto | Mercado | Ativos | Dias | Nota |

## Outros achados
| Anunciante | Produto | Mercado | Sinal | Nota |

## Sinais de procura no orgânico
| Plataforma | Vídeo (link) | Perfil | Seguidores | Views | Razão | Data | Pede o material nos comentários? |
Comentários pedindo o material (traduzidos pro português, com link):
- "<frase> (tradução)" (<link>)

## Tendência de busca
<tema>: <sobe / estável / cai / sazonal com pico em mês X> (<fonte>) ou "não consegui ver".

## Descartados e por quê
- <anunciante>: <motivo>.

## Buscas usadas
- <termo exato> (<tradução, se ES>) (<país>): <nº de resultados ou "0 resultados">

## Links da Biblioteca de Anúncios
- **<anunciante>**: [página](<link view_all_page_id>) · [anúncio](<link ?id=>)
(um por anunciante citado em qualquer tabela)

## Próximo passo sugerido
<uma linha: qual destrinchar e por quê>
```

## 3. Cartão da referência

Usar o modelo `ofertas/_modelo/01-referencia/referencia.md`. Um cartão por oferta escolhida, com:
- identificação (anunciante, page_id, produto traduzido, irmãos fora da contagem, mercado, canal);
- fontes com link (Biblioteca da página, anúncio mais antigo ativo do produto, busca que achou, destino, checkout público, arquivos em `fontes/`);
- evidências só do produto, com rótulo (Observado, Alegação do anunciante, Leitura, Não consegui ver);
- o que o raio-X ainda precisa ver.

## 4. Mensagem final no chat

Curta, em português, sem relatório de passos: o top 5 (ou a referência gravada), onde salvou, o que não conseguiu ver, o que o Rafael precisa fazer e, se houver, o achado lateral em uma linha.
