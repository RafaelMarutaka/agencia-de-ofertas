# Onde a venda se perde

Use apenas a seção da etapa. O 17 separa origem, versão, janela e moeda e concilia pagamentos. Compare grupos equivalentes. Nos exemplos locais, `null` significa dado indisponível e a contagem é de pessoas únicas na mesma coorte. Rode `python ferramentas/diagnostico.py arquivo.json` com dados privados agregados. A saída orienta a revisão, sem disparar mensagem ou decidir publicação.

## VSL

O 08 marca promessa inicial, primeiro exemplo, oferta, CTA e transição para checkout. O 25 compara bases, taxas por trecho e resultado. Conte quem chegou a cada ponto. Oferta e CTA podem aparecer antes de cinco minutos. Use só marcos que existam. Se a queda estiver antes do preço, confira continuidade e mecanismo. Se for depois, confira clareza, condições e pagamento. Verifique carregamento e atribuição antes de culpar a copy.

```json
{"tipo":"vsl","duracao_s":410,"visitas":1000,"plays":820,"minuto_1":610,"minuto_5":320,"oferta":380,"cta":310,"checkout":120,"pagas":66}
```

O 20 calcula margem por visitante com `tipo=monetizacao`, usando visitas como elegíveis. Compare também ticket e reembolsos. Uma melhora de reproduções ou retenção isolada não define a vencedora.

## Quiz

Só se a oferta usar quiz. O 08 mapeia cada pergunta à próxima recomendação, cena ou explicação. Mostre uma amostra útil antes do resultado e retire perguntas sem função. O 30 percorre ao menos duas rotas com respostas diferentes e registra o que realmente mudou. O 25 mede abandono por etapa e pagamentos por início, incluindo desistentes. Use uma coorte por rota e só etapas encadeadas. Não some ramos como se fossem etapas consecutivas.

```json
{"tipo":"quiz","etapas":[100,82,60,53],"pagas":7}
```

## X1

- Conversa nova. O 22 cumpre primeiro o que o CTA prometeu. Se necessário, faça uma pergunta útil para escolher o exemplo. Guarde o vínculo com o anúncio. Meça pagamentos por conversa nova.
- Visita sem identificação. Sem cobrança. Abandono identificado e elegível. O 27 identifica a dúvida e oferece ajuda. Pix pendente. Confira validade e conciliação antes de sugerir qualquer ação. Cartão recusado. Ofereça alternativa disponível sem pedir dados sensíveis. Compra aprovada. Encerre a recuperação e encaminhe eventual problema de acesso ao suporte.
- Registre apenas o último estado confirmado. Reconfira pagamento, consentimento, desistência, duplicidade e janela antes de qualquer contato autorizado. Se incerto, suspenda o contato. Meça recuperados por casos elegíveis, deduplicando pedidos entre etapas. Nunca some a mesma venda duas vezes.

O modo `recuperacao` aceita `estado` igual a `conversa_nova`, `visita`, `abandono`, `pendente`, `recusado` ou `pago`, além dos estados de suporte e validade. Só orienta a rota.

## Checkout

O 26 compara plano completo sem adicional e versão com um complemento coerente, opcional e distinto dos bônus. O 25 testa também a saída sem o adicional. O 20 calcula margem por entrada única em centavos, usando recebido bruto, estornos e custos variáveis incluindo taxas uma única vez. Compare na mesma janela de maturação. Acompanhe aprovação do principal e adesão ao adicional entre compras pagas. Se aumentar o ticket mas cair a margem por entrada, não declare vitória pelo ticket.

```json
{"tipo":"checkout","comparaveis":true,"controle":{"elegiveis":100,"pagas":20,"com_adicional":0,"recebido":24000,"estornos":1000,"custos":2000},"variante":{"elegiveis":100,"pagas":16,"com_adicional":5,"recebido":23000,"estornos":1300,"custos":2000}}
```

## Registro da decisão

O 21 registra hipótese, elementos conservados, versões, datas, quantidades, janela de conversão, origem, resultado financeiro e explicações concorrentes. Se mais de uma dimensão mudou, atribua o resultado ao conjunto. Poucos dados, populações incomparáveis ou rastreio incompleto deixam o efeito inconclusivo. Defina o próximo teste antes de abrir outra rodada.

## Base da revisão

Os episódios de Segredos da Escala são relatos de operadores. As regras e os cálculos são aplicações locais. Consulte só se precisar verificar uma decisão.

- Pesquisa e perfil · [#048 — 0:12:20](https://www.youtube.com/watch?v=gLKz08wRX0s&t=740s) · [#075 — 2:19:44](https://www.youtube.com/watch?v=wSpyHDRZDgo&t=8384s) · [#100 — 0:10:12](https://www.youtube.com/watch?v=61XTw1pfDXc&t=612s)
- Tese, prova e objeções · [#086 — 0:22:56](https://www.youtube.com/watch?v=HRuMLbkMO0E&t=1376s) · [#107 — 0:23:35](https://www.youtube.com/watch?v=icryHLwikKw&t=1415s) · [#069 — 1:17:53](https://www.youtube.com/watch?v=8jScDKuq048&t=4673s) · [#096 — 1:42:56](https://www.youtube.com/watch?v=3xpIbFWP04E&t=6176s)
- Testes e edição · [#015 — 2:18:45](https://www.youtube.com/watch?v=-eP7HM0ybZA&t=8325s) · [#135 — 1:18:25](https://www.youtube.com/watch?v=NlZ4rbm2Jvs&t=4705s) · [#055 — 2:04:09](https://www.youtube.com/watch?v=ZaZM0-09Yhc&t=7449s)
- Funil e atendimento · [#048 — 1:30:33](https://www.youtube.com/watch?v=gLKz08wRX0s&t=5433s) · [#139 — 1:20:04](https://www.youtube.com/watch?v=GSSh_3RoU98&t=4804s) · [#012 — 1:54:11](https://www.youtube.com/watch?v=ZsMxJ5K4Imc&t=6851s) · [#024 — 1:17:16](https://www.youtube.com/watch?v=NQ7_KtnIB6U&t=4636s)
- Adicionais e atribuição · [#040 — 1:18:04](https://www.youtube.com/watch?v=C9Q1_B9RdcA&t=4684s) · [#122 — 2:05:24](https://www.youtube.com/watch?v=qj04cUeaRAw&t=7524s) · [#014 — 1:40:03](https://www.youtube.com/watch?v=jbFY16W5GTE&t=6003s) · [#055 — 1:14:51](https://www.youtube.com/watch?v=ZaZM0-09Yhc&t=4491s)
- [#120 — comparação das curvas e do ticket](https://pickscribe.com/v/r8DCWt6blio) · procurar “AOV”.
