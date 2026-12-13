#!/usr/bin/env python3
"""Gera a página de vendas a partir de um JSON.

Uso:
  python3 build.py config.json [pasta_saida]

Sai um único index.html autocontido (fontes embutidas), pronto pra arrastar na Netlify.
A estrutura é fixa; a cara muda pelo "estilo" (scripts/estilos.py) e pela "paleta".
Marcação nos textos:
  |         quebra de linha
  *texto*   destaque na cor da paleta
  **texto** negrito
"""
import base64, html, json, os, re, sys
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from paletas import PALETAS, derivar  # noqa: E402
from estilos import ESTILOS, FONTES, TONS  # noqa: E402
from icones import ICONES  # noqa: E402

# textos fixos da página por idioma ("idioma" no JSON: "pt-BR" padrão, "es", "es-MX", "es-419"...)
TEXTOS = {
    "pt": {"lang": "pt-BR", "topo": "Conheça os planos", "de": "DE", "cta": "QUERO MEU ACESSO AGORA", "gratis": "INCLUÍDO", "gratis_curto": "GRÁTIS",
           "bonus_tit": "BÔNUS *EXCLUSIVOS*", "acesso_com": "ACESSO IMEDIATO COM O ", "valor_bonus": "VALOR TOTAL DOS BÔNUS",
           "tudo_incluido": "Tudo incluído no", "acesso_imediato": "ACESSO IMEDIATO", "garantia_rodape": "{d} dias de garantia incondicional",
           "pag_seguro": "Pagamento seguro via PIX ou Cartão", "pag_unico": "PAGAMENTO ÚNICO", "so_material": "SÓ O MATERIAL, SEM OS BÔNUS",
           "cta_basico": "QUERO O PLANO BÁSICO", "recomendado": "MAIS RECOMENDADO", "tudo_liberado": "TUDO LIBERADO", "cta_completo": "QUERO O PLANO COMPLETO",
           "selo1": "GARANTIA", "selo2": "INCONDICIONAL", "garantia_tit": "CONFIAMOS *TANTO* NO MATERIAL QUE DAMOS *{d} DIAS* DE GARANTIA",
           "selos_final": ["{d} dias de garantia", "Acesso imediato", "Sem mensalidade"], "direitos": "Todos os direitos reservados.",
           "fechar": "Fechar", "oferta_unica": "Opção de upgrade", "upsell_tit": "Espera! Leve o {c} por muito menos", "upsell_cta": "Quero o {c} por {p}",
           "upsell_nao": "Não, quero continuar só com o Básico", "bonus_n": "BÔNUS", "sem_bonus": "Sem os {n} bônus exclusivos", "inclui_bonus": "Inclui todos os {n} bônus", "leva": "e você leva o *{c}*", "leva_bonus": "e você leva o *{c}* com {n} bônus", "somente_no": "SOMENTE NO ", "pill_dores": "VOCÊ SE IDENTIFICA?", "pill_publico": "PARA QUEM É", "pill_planos": "INVESTIMENTO", "tit_planos": "ESCOLHA SEU *PLANO*", "tit_faq": "AINDA COM *DÚVIDA?*",
           "rodape": ["Este site não faz parte do Facebook, Instagram ou Google, nem é endossado por essas empresas.", "Material educativo e de consulta. Não substitui orientação profissional nem as instruções do fabricante."]},
    "es": {"lang": "es", "topo": "Conoce los planes", "de": "DE", "cta": "QUIERO MI ACCESO AHORA", "gratis": "INCLUIDO", "gratis_curto": "GRATIS",
           "bonus_tit": "BONOS *EXCLUSIVOS*", "acesso_com": "ACCESO INMEDIATO CON EL ", "valor_bonus": "VALOR TOTAL DE LOS BONOS",
           "tudo_incluido": "Todo incluido en el", "acesso_imediato": "ACCESO INMEDIATO", "garantia_rodape": "{d} días de garantía incondicional",
           "pag_seguro": "Pago seguro", "pag_unico": "PAGO ÚNICO", "so_material": "SOLO EL MATERIAL, SIN LOS BONOS",
           "cta_basico": "QUIERO EL PLAN BÁSICO", "recomendado": "MÁS RECOMENDADO", "tudo_liberado": "TODO INCLUIDO", "cta_completo": "QUIERO EL PLAN COMPLETO",
           "selo1": "GARANTÍA", "selo2": "INCONDICIONAL", "garantia_tit": "CONFIAMOS *TANTO* EN EL MATERIAL QUE DAMOS *{d} DÍAS* DE GARANTÍA",
           "selos_final": ["{d} días de garantía", "Acceso inmediato", "Sin mensualidades"], "direitos": "Todos los derechos reservados.",
           "fechar": "Cerrar", "oferta_unica": "Opción de mejora", "upsell_tit": "¡Espera! Llévate el {c} por mucho menos", "upsell_cta": "Quiero el {c} por {p}",
           "upsell_nao": "No, quiero seguir solo con el Básico", "bonus_n": "BONO", "sem_bonus": "Sin los {n} bonos exclusivos", "inclui_bonus": "Incluye los {n} bonos", "leva": "y te llevas el *{c}*", "leva_bonus": "y te llevas el *{c}* con {n} bonos", "somente_no": "SOLO EN EL ", "pill_dores": "¿TE IDENTIFICAS?", "pill_publico": "PARA QUIÉN ES", "pill_planos": "INVERSIÓN", "tit_planos": "ELIGE TU *PLAN*", "tit_faq": "¿TODAVÍA TIENES *DUDAS?*",
           "rodape": ["Este sitio no forma parte de Facebook, Instagram ni Google, ni está respaldado por esas empresas.", "Material educativo y de consulta. No reemplaza la orientación profesional ni las instrucciones del fabricante."]},
}
MESES_ES = ["ENERO", "FEBRERO", "MARZO", "ABRIL", "MAYO", "JUNIO", "JULIO", "AGOSTO", "SEPTIEMBRE", "OCTUBRE", "NOVIEMBRE", "DICIEMBRE"]

MESES = ["JANEIRO", "FEVEREIRO", "MARÇO", "ABRIL", "MAIO", "JUNHO", "JULHO", "AGOSTO",
         "SETEMBRO", "OUTUBRO", "NOVEMBRO", "DEZEMBRO"]


def ic(nome, extra=""):
    nome = nome if nome in ICONES else "check"
    return f'<svg class="ic{(" " + extra) if extra else ""}" aria-hidden="true"><use href="#i-{nome}"/></svg>'


def sprite(usados):
    syms = "".join(f'<symbol id="i-{n}" viewBox="0 0 24 24">{ICONES[n]}</symbol>' for n in sorted(usados))
    return f'<svg class="sprite" aria-hidden="true" focusable="false"><defs>{syms}</defs></svg>'


def t(s):
    if s is None:
        return ""
    s = html.escape(str(s), quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r'<span class="ac">\1</span>', s)
    return s.replace(" | ", "<br>").replace("|", "<br>")


def a(s):
    return html.escape(str(s or ""), quote=True)


def rgb(hexc):
    h = hexc.lstrip("#")
    return ",".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))


from valores import numero as preco_num, moeda, formatar
from datetime import datetime
from zoneinfo import ZoneInfo

TEXTOS["en"]=dict(zip(TEXTOS["pt"],[
    "en","Explore the plans","FROM","GET ACCESS NOW","INCLUDED","FREE",
    "EXCLUSIVE *BONUSES*","GET INSTANT ACCESS WITH ","TOTAL BONUS VALUE",
    "Everything included in","INSTANT ACCESS","{d}-day money-back guarantee",
    "Secure payment","ONE-TIME PAYMENT","MATERIAL ONLY, NO BONUSES",
    "GET THE BASIC PLAN","RECOMMENDED","FULL ACCESS","GET THE COMPLETE PLAN",
    "MONEY BACK","GUARANTEE","*{d} DAYS* TO TRY IT",
    ["{d}-day guarantee","Instant access","No subscription"],"All rights reserved.",
    "Close","Upgrade option","Save on {c}","Get {c} for {p}","Continue with Basic"
    ,"BONUS","Without the {n} exclusive bonuses","Includes all {n} bonuses","Get *{c}* with {n} bonuses",
    "Get *{c}*","ONLY IN ","SOUND FAMILIAR?","WHO IT IS FOR","PRICE","CHOOSE YOUR *PLAN*","QUESTIONS?",
    ["This site is independent of Facebook, Instagram and Google.","Educational material for reference."]
],strict=True))
MESES_EN="January February March April May June July August September October November December".split()
EXTRAS={
    "pt":["BÔNUS","SOMENTE NO ","PLANO BÁSICO","PLANO COMPLETO","Completo","Inclui os {n} bônus","escolhem o *{c}*","Leve o *{c}*","DIAS","CONDIÇÃO ESPECIAL"],
    "es":["BONO","SOLO EN EL ","PLAN BÁSICO","PLAN COMPLETO","Completo","Incluye los {n} bonos","eligen el *{c}*","Obtén el *{c}*","DÍAS","OFERTA ESPECIAL"],
    "en":["BONUS","ONLY IN ","BASIC PLAN","COMPLETE PLAN","Complete","Includes all {n} bonuses","choose *{c}*","Get *{c}*","DAYS","SPECIAL OFFER"]
}

CSS = r"""
__FONTFACE__
*,::before,::after{box-sizing:border-box;border:0 solid;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;line-height:1.5;overflow-x:hidden}
body{min-height:100vh;overflow-x:hidden;background:var(--dark);color:var(--ink);font-family:var(--f-b);font-weight:400;-webkit-font-smoothing:antialiased}
ul{list-style:none}img{display:block;max-width:100%;border:0}a{text-decoration:none;color:inherit}
button{margin:0;padding:0;border:0;background:none;font:inherit;color:inherit;cursor:pointer}i{font-style:normal}strong{font-weight:700}
:root{__VARS__}
/* tons de seção */
.sec{background:var(--bg);color:var(--fg)}
.t-dark{--bg:var(--dark);--fg:#fff;--fg2:rgba(255,255,255,.8);--fg3:rgba(255,255,255,.55);--card:rgba(255,255,255,.045);--card2:rgba(255,255,255,.03);--cline:rgba(255,255,255,.09);--tac:var(--ac);--ico:var(--ac);--ico-bg:rgba(var(--ac-rgb),.1);--ico-line:rgba(var(--ac-rgb),.32);--grid:rgba(255,255,255,.045);--sh:0 20px 40px rgba(0,0,0,.45)}
.t-dark2{--bg:var(--beige);--fg:#fff;--fg2:rgba(255,255,255,.78);--fg3:rgba(255,255,255,.55);--card:var(--card-dark);--card2:rgba(255,255,255,.03);--cline:var(--card-line);--tac:var(--ac);--ico:var(--ac);--ico-bg:rgba(var(--ac-rgb),.1);--ico-line:rgba(var(--ac-rgb),.32);--grid:rgba(255,255,255,.045);--sh:0 20px 40px rgba(0,0,0,.45)}
.t-light{--bg:var(--cream);--fg:var(--ink);--fg2:var(--ink-soft);--fg3:var(--ink-muted);--card:#fff;--card2:#fff;--cline:var(--line);--tac:var(--ac-deep);--ico:var(--ac-deep);--ico-bg:rgba(var(--ac-rgb),.1);--ico-line:rgba(var(--ac-rgb),.25);--grid:rgba(0,0,0,.05);--sh:0 1px 2px rgba(0,0,0,.04),0 12px 30px -18px rgba(0,0,0,.18)}
.t-white{--bg:#fff;--fg:var(--ink);--fg2:var(--ink-soft);--fg3:var(--ink-muted);--card:var(--cream);--card2:var(--cream);--cline:var(--line);--tac:var(--ac-deep);--ico:var(--ac-deep);--ico-bg:#fff;--ico-line:rgba(var(--ac-rgb),.25);--grid:rgba(0,0,0,.05);--sh:0 1px 2px rgba(0,0,0,.04)}
.t-accent{--bg:radial-gradient(90% 120% at 50% 0%,var(--ac) 0%,var(--ac-deep) 70%);--fg:#fff;--fg2:rgba(255,255,255,.88);--fg3:rgba(255,255,255,.7);--card:rgba(255,255,255,.1);--card2:rgba(255,255,255,.08);--cline:rgba(255,255,255,.22);--tac:var(--hl);--ico:#fff;--ico-bg:rgba(255,255,255,.12);--ico-line:rgba(255,255,255,.3);--grid:rgba(255,255,255,.06);--sh:0 20px 40px rgba(0,0,0,.25)}
/* tipografia */
.ttl{font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);line-height:var(--t-lh)}
.h2{font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);line-height:calc(var(--t-lh) + .05);font-size:calc(clamp(28px,6vw,44px)*var(--h2-s));color:var(--fg);text-wrap:balance}
.ac{color:var(--tac)}
.lbl{font-weight:700;letter-spacing:1.5px;text-transform:uppercase}
.wrap{margin:0 auto;text-align:center}
.pill{display:inline-block;background:var(--ac);color:var(--pill-text);padding:8px 18px;border-radius:var(--r-pill);font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase}
.t-accent .pill{background:var(--hl);color:#14110a}
.rule{width:60px;height:4px;background:var(--ac);border-radius:2px;margin:18px auto 36px}
.t-accent .rule{background:var(--hl)}
.strike{color:#c4553f;text-decoration:line-through}
.t-dark .strike,.t-dark2 .strike,.t-accent .strike{color:rgba(255,255,255,.55)}
.btn{display:inline-block;font-weight:800;letter-spacing:.5px;text-transform:uppercase;background:linear-gradient(180deg,var(--btn-from) 0%,var(--btn-to) 100%);color:var(--btn-text);border-radius:var(--r-btn);padding:18px 34px;font-size:17px;line-height:1.25;text-align:center;box-shadow:0 18px 40px rgba(var(--btn-rgb),.42),0 0 0 6px rgba(var(--btn-rgb),.1);transition:transform .15s ease}
.btn:active{transform:scale(.98)}.btn--full{display:block;width:100%}
.btn .arw{display:inline-block;margin-left:4px;transition:transform .2s ease}.btn:hover .arw{transform:translateX(3px)}
.t-accent .btn{background:#fff;color:var(--ac-deep);box-shadow:0 18px 40px rgba(0,0,0,.25),0 0 0 6px rgba(255,255,255,.15)}
/* faixa do topo */
.topbar{background:var(--topbar-bg);color:var(--topbar-text);text-align:center;padding:10px 12px;font-weight:700;letter-spacing:.5px;text-transform:uppercase;font-size:clamp(9.5px,2.9vw,13px);white-space:normal;overflow-wrap:anywhere}
.topbar--listrado{background:repeating-linear-gradient(-45deg,var(--hl) 0 14px,#111 14px 28px);padding:8px 12px}
.topbar--listrado span.tb{display:inline-block;background:#111;color:#fff;padding:5px 14px;border-radius:3px}
.topbar [hidden]{display:none}
.topbar--fino{background:var(--dark);color:var(--hl);border-bottom:1px solid rgba(255,255,255,.08)}
/* hero */
.hero{position:relative;isolation:isolate;overflow:hidden;padding:24px 16px 60px}
.hero.t-dark{background:radial-gradient(70% 40% at 50% 0%,rgba(var(--glow),.14),rgba(var(--glow),0) 100%),linear-gradient(180deg,var(--hero-top) 0%,var(--hero-mid) 60%,var(--dark) 100%)}
.hero.t-light{background:radial-gradient(60% 45% at 75% 20%,rgba(var(--ac-rgb),.14),transparent 70%),radial-gradient(50% 40% at 10% 0%,rgba(var(--hl-rgb),.14),transparent 70%),var(--cream)}
.hero.sem-grade::before{display:none}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:44px 44px;-webkit-mask-image:radial-gradient(75% 60% at 50% 35%,#000 20%,transparent 100%);mask-image:radial-gradient(75% 60% at 50% 35%,#000 20%,transparent 100%);pointer-events:none}
.hero .wrap{max-width:900px}
.hero-grid{display:grid;grid-template-areas:"txt" "mk" "cta";justify-items:center}
.hero-txt{grid-area:txt}.hero .mockup{grid-area:mk;width:100%}.hero-cta{grid-area:cta}
.hero-badge{display:inline-flex;align-items:center;gap:9px;background:var(--ico-bg);color:var(--tac);border:1px solid var(--tac);padding:8px 18px;border-radius:var(--r-pill);font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase}
.hero h1{font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);line-height:var(--t-lh);font-size:calc(clamp(31px,8.3vw,64px)*var(--h1-s));margin:20px 0 0;color:var(--fg);text-wrap:balance}
.hero-count{margin-top:20px;font-size:14px;color:var(--tac);font-weight:700;letter-spacing:1px;text-transform:uppercase}
.hero-sub{font-size:15.5px;line-height:1.55;color:var(--fg2);max-width:620px;margin:10px auto 0}
.hero-sub strong{color:var(--fg)}
.hero-cta .btn{margin-top:24px}
.hero-seals{margin-top:16px;display:flex;flex-wrap:wrap;justify-content:center;gap:6px 16px;font-size:12.5px;color:var(--fg3)}
.hero-seals span{display:inline-flex;align-items:center;gap:6px}.hero-seals .ic{width:15px;height:15px;color:var(--tac)}
@media(min-width:900px){
.hero--split{padding:48px 24px 80px}
.hero--split .wrap{max-width:1180px}
.hero--split .hero-grid{grid-template-columns:1.08fr .92fr;grid-template-areas:"txt mk" "cta mk";column-gap:44px;align-items:center;justify-items:start;text-align:left}
.hero--split .hero-txt{align-self:end}.hero--split .hero-cta{align-self:start}
.hero--split h1{font-size:calc(clamp(34px,4.6vw,60px)*var(--h1-s))}
.hero--split .hero-sub{margin-left:0}
.hero--split .hero-seals{justify-content:flex-start}
.hero--split .mockup{margin-top:0;width:100%}
}
.hero--poster h1{font-size:calc(clamp(40px,11vw,104px)*var(--h1-s)/1.3)}
.hero--poster .hero-badge{border-radius:3px;background:var(--ac);color:var(--pill-text);border-color:var(--ac)}
.hero--poster .mockup::before{content:"";position:absolute;left:-30%;right:-30%;top:38%;height:34%;background:repeating-linear-gradient(-45deg,rgba(var(--ac-rgb),.18) 0 18px,transparent 18px 36px);transform:rotate(-4deg);z-index:-1}
/* mockup */
.mockup{margin-top:30px;display:flex;justify-content:center;position:relative;pointer-events:none;isolation:isolate}
.mockup img{position:relative;width:min(600px,100%);height:auto;filter:drop-shadow(0 30px 45px rgba(0,0,0,.45));animation:flutua 5s ease-in-out infinite}
.mockup.paused img,.mockup.paused .mk-stage{animation-play-state:paused}
@keyframes flutua{0%,100%{transform:translate3d(0,0,0)}50%{transform:translate3d(0,-12px,0)}}
.mk{width:min(560px,100%);container-type:inline-size}
.mk-stage{position:relative;width:100%;aspect-ratio:1.32/1;animation:flutua 5s ease-in-out infinite;filter:drop-shadow(0 28px 40px rgba(0,0,0,.4))}
.mk-glow{position:absolute;left:18%;right:18%;top:14%;bottom:10%;border-radius:50%;background:radial-gradient(closest-side,rgba(var(--ac-rgb),.45),transparent);filter:blur(30px)}
.mk-sheet{position:absolute;top:9%;width:37%;aspect-ratio:.72/1;background:#fbfaf8;border-radius:2cqw;padding:2.4cqw;text-align:left;overflow:hidden;box-shadow:0 2cqw 5cqw rgba(0,0,0,.35);border:1px solid rgba(0,0,0,.06)}
.mk-sheet.s1{left:1%;padding-right:7cqw;transform:rotate(-11deg)}.mk-sheet.s2{right:1%;padding-left:8cqw;transform:rotate(10deg)}
.mk-sheet .sh{display:flex;align-items:center;gap:1.2cqw;background:var(--ac);color:var(--pill-text);border-radius:1cqw;padding:1cqw 1.6cqw;font-size:1.7cqw;font-weight:700;letter-spacing:.2cqw;text-transform:uppercase}
.mk-sheet .st{margin-top:1.8cqw;font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);font-size:2.7cqw;line-height:1.1;color:#1b1d22}
.mk-sheet .sv{margin-top:1.6cqw;height:28%;border-radius:1.4cqw;background:linear-gradient(135deg,rgba(var(--ac-rgb),.16),rgba(var(--ac-rgb),.04));border:.25cqw dashed rgba(var(--ac-rgb),.55);display:flex;align-items:center;justify-content:center;color:var(--ac-deep)}
.mk-sheet .sv .ic{width:9cqw;height:9cqw;stroke-width:1.4}
.mk-sheet .sl{margin-top:1.6cqw;display:grid;gap:1.1cqw}
.mk-sheet .sl i{display:flex;gap:1cqw;align-items:center;font-size:1.6cqw;color:#4b4f58;line-height:1.2}
.mk-sheet .sl i::before{content:"";width:1.3cqw;height:1.3cqw;border-radius:50%;background:var(--ac);flex-shrink:0}
.mk-cover{position:absolute;left:50%;top:2%;width:41%;aspect-ratio:.72/1;transform:translateX(-50%);border-radius:2.2cqw;overflow:hidden;background:radial-gradient(120% 70% at 50% 0%,rgba(var(--ac-rgb),.38),transparent 60%),linear-gradient(165deg,var(--beige) 0%,var(--dark) 100%);border:.3cqw solid rgba(255,255,255,.14);box-shadow:0 3cqw 7cqw rgba(0,0,0,.5),0 0 0 .3cqw rgba(var(--ac-rgb),.35);padding:4cqw 3.6cqw;display:flex;flex-direction:column;text-align:left;color:#fff}
.mk-cover::before{content:"";position:absolute;left:0;top:0;bottom:0;width:2.2cqw;background:linear-gradient(180deg,var(--ac),var(--ac-deep))}
.mk-cover .ck{font-size:1.9cqw;letter-spacing:.4cqw;font-weight:700;color:var(--ac);text-transform:uppercase;padding-left:1.2cqw}
.mk-cover .ct{margin-top:1.6cqw;font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);font-size:calc(4.6cqw*var(--mk-s));line-height:1.02;padding-left:1.2cqw}
.mk-cover .ct .ac{color:var(--ac)}
.mk-cover .cs{margin-top:1.6cqw;font-size:2cqw;line-height:1.3;color:rgba(255,255,255,.75);padding-left:1.2cqw}
.mk-cover .cg{margin-top:auto;display:grid;grid-template-columns:repeat(3,1fr);gap:1.2cqw;padding-left:1.2cqw}
.mk-cover .cg i{aspect-ratio:1;border-radius:1.2cqw;background:rgba(255,255,255,.06);border:.2cqw solid rgba(255,255,255,.12);display:flex;align-items:center;justify-content:center;color:var(--ac)}
.mk-cover .cg .ic{width:4.6cqw;height:4.6cqw;stroke-width:1.6}
.mk-badge{position:absolute;right:23%;bottom:9%;width:17%;aspect-ratio:1;border-radius:50%;background:var(--hl);color:#14110a;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 2cqw 4cqw rgba(0,0,0,.4),0 0 0 1cqw rgba(var(--hl-rgb),.2);transform:rotate(8deg)}
.mk-badge b{font-family:var(--f-t);font-size:5.4cqw;line-height:1;font-weight:var(--t-w)}.mk-badge span{font-size:1.7cqw;font-weight:700;letter-spacing:.2cqw;text-transform:uppercase}
.mk-phone{position:absolute;left:8%;bottom:4%;width:20%;aspect-ratio:.5/1;border-radius:3cqw;background:#111;border:.6cqw solid #2a2a2e;box-shadow:0 2cqw 5cqw rgba(0,0,0,.5);overflow:hidden;transform:rotate(-6deg)}
.mk-phone::before{content:"";position:absolute;top:1.2cqw;left:50%;width:30%;height:1.2cqw;border-radius:1cqw;background:#2a2a2e;transform:translateX(-50%);z-index:2}
.mk-phone i{position:absolute;inset:0;background:#fbfaf8;padding:4.4cqw 1.6cqw 1.6cqw;display:flex;flex-direction:column;gap:1.1cqw}
.mk-phone i b{display:block;background:var(--ac);color:var(--pill-text);font-size:1.3cqw;border-radius:.8cqw;padding:.8cqw;font-weight:700;text-transform:uppercase;line-height:1.15}
.mk-phone i em{display:block;height:24%;border-radius:1cqw;background:rgba(var(--ac-rgb),.14)}
.mk-phone i s{display:block;height:1.1cqw;border-radius:1cqw;background:#e4e2de}
/* entrega */
.deliver{padding:10px 16px 56px}
.deliver .wrap{max-width:760px;text-align:left}
.deliver-card{background:var(--card2);border-radius:var(--r);padding:16px;border:1px solid var(--cline);box-shadow:var(--sh)}
.t-dark .deliver-card{background:var(--beige);border-color:rgba(var(--ac-rgb),.2)}
.deliver-card h2{color:var(--tac);font-size:15px;font-weight:700;letter-spacing:1px;text-transform:uppercase;text-align:center;margin:6px 0 18px}
.deliver-list{display:grid;gap:12px}
.deliver-list li{display:flex;align-items:center;gap:14px;background:var(--card);border-radius:calc(var(--r)*.75);padding:14px 16px}
.t-light .deliver-list li,.t-white .deliver-list li{background:var(--cream)}
.deliver-list i,.ico{width:44px;height:44px;border-radius:calc(var(--r)*.75);border:1px solid var(--ico-line);background:var(--ico-bg);color:var(--ico);display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
.ico .ic{width:22px;height:22px}
.deliver-list span{color:var(--fg);font-size:14.5px;line-height:1.5;font-weight:700}
/* dores */
.pain{padding:72px 20px}
.pain .wrap{max-width:880px}
.pain h2{margin:20px 0 8px}
.pain-list{display:grid;gap:14px;text-align:left}
.pain-list li{background:var(--card);border:1px solid var(--cline);border-radius:var(--r);padding:18px 22px;display:flex;gap:16px;align-items:center;box-shadow:var(--sh)}
.pain-list span{color:var(--fg);font-size:15px;line-height:1.5;font-weight:700}
.pain-note{margin-top:40px;color:var(--fg);font-size:clamp(16px,3vw,20px);line-height:1.4;font-weight:700;text-transform:uppercase;letter-spacing:-.01em}
/* prévias */
.prev{padding:72px 0 64px;overflow:hidden}
.prev .wrap{max-width:1100px;padding:0 20px}
.prev h2{margin:20px 0 0}
.prev-sub{color:var(--fg2);font-size:15px;line-height:1.55;max-width:620px;margin:16px auto 0}
.prev-track{margin-top:36px;display:flex;gap:16px;overflow-x:auto;padding:6px 20px 22px;scroll-snap-type:x mandatory;scrollbar-width:none}
.prev-track::-webkit-scrollbar{display:none}.prev-track>*{scroll-snap-align:center}
@media(min-width:1100px){.prev-track{justify-content:center;flex-wrap:wrap}.prev-hint{display:none}}
.fch{flex:0 0 250px;background:#fbfaf8;border-radius:var(--r);padding:14px;text-align:left;box-shadow:0 20px 40px -15px rgba(0,0,0,.45);border:1px solid rgba(0,0,0,.06);display:flex;flex-direction:column}
.fch-h{display:flex;justify-content:space-between;align-items:center;background:var(--ac);color:var(--pill-text);border-radius:calc(var(--r)*.5);padding:6px 10px;font-size:10.5px;font-weight:700;letter-spacing:1px;text-transform:uppercase}
.fch-t{margin-top:12px;font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);font-size:calc(16px*var(--fch-s));line-height:1.15;color:#17181c}
.fch-v{margin-top:12px;height:92px;border-radius:calc(var(--r)*.7);background:linear-gradient(135deg,rgba(var(--ac-rgb),.16),rgba(var(--ac-rgb),.04));border:1.5px dashed rgba(var(--ac-rgb),.5);display:flex;align-items:center;justify-content:center;color:var(--ac-deep)}
.fch-v .ic{width:40px;height:40px;stroke-width:1.4}
.fch-l{margin-top:12px;display:grid;gap:7px}
.fch-l li{display:flex;gap:8px;font-size:12.5px;line-height:1.4;color:#43474f}
.fch-l li::before{content:"";width:7px;height:7px;margin-top:6px;border-radius:50%;background:var(--ac);flex-shrink:0}
.fch-f{margin-top:auto;padding-top:10px;border-top:1px dashed #dedad3;font-size:11.5px;font-weight:700;color:var(--ac-deep);line-height:1.35}
.fch-l{margin-bottom:12px}
.prev-img{flex:0 0 260px;border-radius:var(--r);overflow:hidden;background:var(--card);border:1px solid var(--cline)}
.prev-img img{width:100%;height:auto}
.prev-img figcaption{padding:10px 12px;color:var(--fg2);font-size:12.5px;font-weight:700;text-align:left}
.prev-hint{color:var(--fg3);font-size:12px;margin-top:4px}
/* incluído */
.included{padding:64px 20px 80px}
.included .wrap{max-width:1080px}
.inc-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:14px;text-align:left}
.inc-grid li{background:var(--card);border:1px solid var(--cline);border-radius:calc(var(--r)*.8);padding:16px 18px;display:flex;gap:12px;align-items:center;box-shadow:var(--sh);transition:border-color .3s ease}
.inc-grid li:hover{border-color:rgba(var(--ac-rgb),.45)}
.inc-grid i{width:34px;height:34px;border-radius:calc(var(--r)*.6);border:1px solid var(--ico-line);background:var(--ico-bg);color:var(--ico);display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
.inc-grid i .ic{width:17px;height:17px;stroke-width:2.5}
.inc-grid span{color:var(--fg);font-size:14.5px;line-height:1.5;font-weight:700}
.inc-cta{margin-top:36px}
/* público */
.aud{padding:72px 20px}
.aud .wrap{max-width:1000px}
.aud h2{margin:20px 0 0}
.aud-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(215px,100%),1fr));gap:14px;text-align:left}
.aud-grid li{background:var(--card);border:1px solid var(--cline);border-radius:var(--r);padding:18px 20px;display:flex;gap:14px;align-items:flex-start;box-shadow:var(--sh)}
.aud-grid b{display:block;color:var(--fg);font-size:15.5px;line-height:1.3}
.aud-grid p{color:var(--fg2);font-size:13.5px;line-height:1.5;margin-top:4px}
/* conta */
.calc{padding:0 20px 72px}
.calc.solo{padding-top:72px}
.calc-card{max-width:860px;margin:0 auto;border-radius:var(--r);padding:34px 28px;background:radial-gradient(115% 80% at 50% 0%,var(--card-dark) 0%,var(--navy) 55%,var(--dark) 100%);box-shadow:0 34px 70px -24px rgba(var(--ac-rgb),.45),0 0 0 1px rgba(var(--ac-rgb),.35);color:#fff;text-align:center}
.calc-card h3{font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);font-size:calc(clamp(22px,4vw,30px)*var(--h2-s));line-height:1.15}
.calc-rows{margin:24px auto 0;max-width:560px;display:grid;gap:10px;text-align:left}
.calc-rows li{display:flex;justify-content:space-between;gap:16px;padding:12px 16px;border-radius:12px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);font-size:14px;color:rgba(255,255,255,.85)}
.calc-rows li b{color:var(--hl);white-space:nowrap}
.calc-card p{margin-top:16px;color:rgba(255,255,255,.8);font-size:15.5px;line-height:1.6}
.calc-card p .ac{color:var(--ac);font-weight:700}
/* método */
.method{padding:72px 20px}
.method .wrap{max-width:1080px}
.method h2{margin:20px 0 0}
.mt-list{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:16px;text-align:left;counter-reset:mt}
.mt-list li{position:relative;background:var(--card);border:1px solid var(--cline);border-radius:var(--r);padding:22px 20px;box-shadow:var(--sh)}
.mt-n{display:block;font-family:var(--f-t);font-weight:var(--t-w);font-size:44px;line-height:1;color:var(--tac);opacity:.9}
.mt-list h3{margin-top:12px;font-size:17px;line-height:1.25;color:var(--fg)}
.mt-list p{margin-top:6px;font-size:14px;line-height:1.55;color:var(--fg2)}
/* ganhos */
.earn{padding:72px 20px}
.earn .wrap{max-width:720px}
.earn h2{margin:20px 0 0}
.earn-sub{color:var(--fg2);font-size:15px;line-height:1.55;margin-top:14px}
.earn-t{width:100%;border-collapse:separate;border-spacing:0 10px;text-align:left}
.earn-t th{font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:var(--fg3);padding:0 18px}
.earn-t td{background:var(--card);border-top:1px solid var(--cline);border-bottom:1px solid var(--cline);padding:16px 18px;font-size:15px;font-weight:700;color:var(--fg)}
.earn-t td:first-child{border-left:1px solid var(--cline);border-radius:var(--r) 0 0 var(--r)}
.earn-t td:last-child{border-right:1px solid var(--cline);border-radius:0 var(--r) var(--r) 0;text-align:right;font-family:var(--f-t);font-weight:var(--t-w);font-size:22px;color:var(--tac);white-space:nowrap}
.earn-t th:last-child{text-align:right}
.earn-note{margin-top:14px;font-size:12.5px;line-height:1.5;color:var(--fg3)}
/* compatível */
.compat{padding:64px 20px}
.compat .wrap{max-width:900px}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:10px}
.chips li{background:var(--card);border:1px solid var(--cline);border-radius:var(--r-pill);padding:10px 18px;font-weight:700;font-size:14px;color:var(--fg)}
/* bônus */
.bonus{padding:80px 20px}
.bonus .wrap{max-width:1200px}
.bonus h2{margin:20px 0 8px}
.bonus-sub{color:var(--fg3);font-size:13px;font-weight:700;letter-spacing:2px;text-transform:uppercase;margin-top:10px}
.bonus-grid{margin-top:28px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(220px,100%),1fr));gap:18px;padding:4px 0 18px}
.bonus-grid li{background:var(--card);border:1px solid var(--cline);border-radius:var(--r);padding:12px;text-align:center}
.bonus-img{width:100%;aspect-ratio:1/1;background:radial-gradient(80% 70% at 50% 45%,#fff 0%,#f1ebe6 100%);border-radius:calc(var(--r)*.75);overflow:hidden;margin-bottom:14px}
.bonus-img img{width:100%;height:100%;object-fit:contain;padding:6px}
.bonus-gen{position:relative;width:100%;height:100%;container-type:inline-size;background:radial-gradient(90% 70% at 50% 15%,rgba(var(--ac-rgb),.42),transparent 65%),linear-gradient(160deg,var(--card-dark),var(--dark));display:flex;flex-direction:column;align-items:center;justify-content:center;padding:9%;color:#fff}
.bonus-gen .bk{position:absolute;top:6cqw;left:6cqw;background:var(--hl);color:#14110a;font-size:4.2cqw;font-weight:700;letter-spacing:.5cqw;border-radius:var(--r-pill);padding:1.6cqw 4cqw;text-transform:uppercase}
.bonus-gen .bi{width:30cqw;height:30cqw;border-radius:8cqw;display:flex;align-items:center;justify-content:center;background:rgba(var(--ac-rgb),.14);border:.6cqw solid rgba(var(--ac-rgb),.5);color:var(--ac);box-shadow:0 0 12cqw rgba(var(--ac-rgb),.4)}
.bonus-gen .bi .ic{width:15cqw;height:15cqw;stroke-width:1.6}
.bonus-gen .bt{margin-top:7cqw;font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);font-size:calc(7cqw*var(--fch-s));line-height:1.1}
.bonus-grid h3{font-weight:700;font-size:14.5px;color:var(--fg);margin:0 0 8px;line-height:1.35;min-height:56px}
.bonus-grid h3 i{display:block;color:var(--tac);font-size:11px;letter-spacing:1.5px;margin-bottom:5px}
.bonus-desc{color:var(--fg3);font-size:12.5px;line-height:1.45;margin:0 0 12px;min-height:52px}
.bonus-grid .strike{font-size:13px}
.bonus-free{color:var(--tac);font-size:14px;margin-top:4px;font-weight:800;text-transform:uppercase}
.bonus-total{margin:28px auto 0;border:2px dashed var(--tac);border-radius:var(--r);padding:28px;text-align:center;background:var(--ico-bg);max-width:420px}
.bonus-total .t1{color:var(--tac);font-size:11px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase}
.bonus-total .t2{font-family:var(--f-t);font-weight:var(--t-w);color:var(--fg);font-size:56px;line-height:1;margin:14px 0;text-transform:uppercase}
.bonus-total .t3{color:var(--fg2);font-size:13px;margin-top:14px;line-height:1.4}
.bonus-total .t4{color:var(--tac);font-size:13px;margin-top:12px;font-weight:700;letter-spacing:1px;text-transform:uppercase}
.bonus-total .strike{font-size:14px}
/* planos */
.plans{padding:80px 20px;scroll-margin-top:24px}
.plans .wrap{max-width:1000px}
.plans h2{margin:20px 0 0}
.plans .rule{margin:18px auto 48px}
.plan-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:22px;align-items:stretch}
.plan{border-radius:calc(var(--r) + 6px);padding:34px 28px;text-align:left;display:flex;flex-direction:column;transition:transform .28s ease,box-shadow .28s ease}
.plan h3{font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);font-size:calc(24px*var(--h2-s));line-height:1.1}
.plan .cap{font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase;margin-top:6px}
.plan ul{margin:26px 0 0;display:grid}
.plan li{display:flex;gap:11px;align-items:flex-start;font-size:14px;line-height:1.45}
.plan li .ic{width:14px;height:14px;stroke-width:2.5}
.plan-img{margin:18px -6px 0;text-align:center}.plan-img img{width:100%;height:auto;display:block}
.plan .spacer{flex:1;min-height:26px}
.plan .price-box{text-align:center;padding-top:24px}
.plan .price{font-family:var(--f-t);font-weight:var(--t-w);line-height:1;letter-spacing:-.01em;white-space:nowrap}
.plan .inst{font-size:12px;margin-top:6px}
.basic{background:#fff;border:1px solid var(--line);box-shadow:0 10px 30px -20px rgba(0,0,0,.3)}
.basic:hover{transform:translateY(-5px)}
.basic h3,.basic li{color:var(--ink)}.basic .cap,.basic .inst{color:var(--ink-muted)}
.basic ul{gap:13px}
.basic .mk-i{width:22px;height:22px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}
.basic .ok{background:#dcfce7;color:#16a34a}.basic .no{background:#fde8e2;color:#c4553f}.basic .off{color:var(--ink-muted)}
.basic .price-box{margin-top:28px;border-top:1px solid var(--line)}
.basic .price{font-size:42px;color:var(--ink)}
.basic .strike{color:#c4553f}
.basic .cta{margin-top:22px;display:block;background:var(--ink);color:#fff;padding:16px;border-radius:var(--r-btn);text-align:center;font-size:14px;font-weight:700;letter-spacing:1px;text-transform:uppercase}
.basic .cta:hover{opacity:.9}
.premium{background:radial-gradient(115% 80% at 50% 0%,var(--card-dark) 0%,var(--navy) 55%,var(--dark) 100%);position:relative;scroll-margin-top:32px;box-shadow:0 34px 70px -24px rgba(var(--ac-rgb),.5),0 0 0 1px rgba(var(--ac-rgb),.4)}
.premium::before{content:"";position:absolute;top:0;left:12%;right:12%;height:1px;background:linear-gradient(90deg,transparent,var(--ac),transparent)}
.premium:hover{transform:translateY(-5px)}
.premium h3,.premium li{color:#fff}.premium .cap,.premium .inst{color:rgba(255,255,255,.6)}
.premium ul{gap:12px}
.premium .tag{position:absolute;top:-16px;left:50%;transform:translateX(-50%);display:inline-flex;align-items:center;gap:8px;background:var(--ac);color:var(--pill-text);font-size:12px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;padding:8px 20px;border-radius:var(--r-pill);white-space:nowrap;box-shadow:0 10px 24px -8px rgba(var(--ac-rgb),.85)}
.premium li>span:first-child{width:22px;height:22px;flex-shrink:0;display:inline-flex;align-items:center;justify-content:center;border-radius:50%}
.premium .ck{color:var(--ac);background:rgba(var(--ac-rgb),.16)}
.premium .gf{color:var(--hl);background:rgba(var(--hl-rgb),.14)}
.premium li i{display:block;color:rgba(255,255,255,.52);font-size:12px;line-height:1.4;font-weight:400;margin-top:3px}
.premium .hl{color:var(--ac);font-weight:700}.premium .hl>span:first-child{color:var(--hl)}
.premium .price-box{margin-top:26px;border-top:1px solid rgba(255,255,255,.12)}
.premium .strike{font-size:14px;color:rgba(255,255,255,.5)}
.premium .price{font-size:54px;color:#fff;margin-top:6px}
.premium .btn{margin-top:22px}
.plans-foot,.final-foot{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:6px 16px;font-size:13px;color:var(--fg2)}
.plans-foot{margin-top:30px}
.plans-foot span,.final-foot span{display:inline-flex;align-items:center;gap:6px}
.plans-foot .ic,.final-foot .ic{width:15px;height:15px;color:var(--tac)}
.plan-nudge{display:none}
@media(max-width:621px){
.plan-nudge{display:block;position:relative;margin-top:16px;padding:14px 16px;border-radius:var(--r);background:radial-gradient(120% 90% at 50% 0%,var(--card-dark) 0%,var(--navy) 60%,var(--dark) 100%);box-shadow:0 18px 40px -22px rgba(var(--ac-rgb),.6),0 0 0 1px rgba(var(--ac-rgb),.35);color:#fff;overflow:hidden}
.pn-stat{display:flex;align-items:center;gap:12px}
.pn-stat b{font-family:var(--f-t);font-size:22px;line-height:1;font-weight:var(--t-w);color:var(--ac);white-space:nowrap}
.pn-stat span{flex:1;min-width:0;overflow-wrap:anywhere;font-size:14px;line-height:1.3;font-weight:700;color:rgba(255,255,255,.85)}
.pn-stat em{font-style:normal;color:var(--hl)}
.ic.pn-arw{width:34px;height:34px;padding:8px;border-radius:50%;background:rgba(var(--ac-rgb),.16);color:var(--ac);stroke-width:2.5;animation:pula 1.6s ease-in-out infinite}
@keyframes pula{0%,100%{transform:translateY(0)}50%{transform:translateY(4px)}}
.pn-base{display:block;margin-top:8px;color:#fff;font-size:12px;line-height:1.45;opacity:.85}
.pn-stat .ic{flex-shrink:0}
.pn-stat .pn-gift{width:28px;height:28px;color:var(--hl)}
.pn-bar{display:block;margin-top:10px;height:6px;border-radius:999px;background:rgba(255,255,255,.08);overflow:hidden}
.pn-bar i{display:block;height:100%;border-radius:inherit;background:linear-gradient(90deg,var(--ac-deep),var(--ac))}
}
/* depoimentos */
.deps{padding:80px 0;overflow:hidden}
.deps .wrap{max-width:1200px;padding:0 20px}
.deps h2{margin:20px 0 0}
.deps-sub{color:var(--tac);font-size:13px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;margin-top:18px}
.marquee{margin-top:40px;width:100%;overflow-x:auto;scrollbar-width:none;cursor:grab}
.marquee::-webkit-scrollbar{display:none}.marquee.drag{cursor:grabbing}
.dep-track{display:flex;gap:20px;width:max-content;padding:10px 10px 20px}
.dep{flex:0 0 auto;width:260px;border-radius:var(--r);overflow:hidden;background:var(--card);border:1px solid var(--cline);box-shadow:var(--sh)}
.dep img{display:block;width:100%;height:auto;pointer-events:none}
.dep-txt{padding:20px;text-align:left;white-space:normal}
.dep-txt .stars{color:var(--hl);letter-spacing:2px;font-size:14px}
.dep-txt p{color:var(--fg2);font-size:14px;line-height:1.55;margin-top:10px}
.dep-txt b{display:block;color:var(--fg);font-size:13px;margin-top:14px}
.dep-txt small{color:var(--fg3);font-size:12px}
/* garantia */
.warranty{padding:64px 20px}
.warranty-card{max-width:980px;margin:0 auto;background:var(--card);border:1px solid var(--cline);border-radius:calc(var(--r) + 4px);padding:40px;display:flex;align-items:center;gap:36px;flex-wrap:wrap;justify-content:center;box-shadow:var(--sh)}
.t-white .warranty-card{background:#fff;box-shadow:0 20px 50px -25px rgba(0,0,0,.2)}
.warranty-card img,.warranty-card .seal{width:180px;height:180px;object-fit:contain;flex-shrink:0;filter:drop-shadow(0 20px 30px rgba(var(--ac-rgb),.4))}
.warranty-text{flex:1;min-width:min(260px,100%)}
.warranty h2{font-size:calc(clamp(22px,4vw,32px)*var(--h2-s))}
.warranty .rule{margin:18px 0}
.warranty p{color:var(--fg2);font-size:15px;line-height:1.6}
.warranty strong{color:var(--fg)}
/* autor */
.author{padding:64px 20px 80px}
.author .wrap{max-width:1000px;text-align:left}
.author-head{text-align:center}
.author-head h2{margin:20px 0 0}
.author-body{max-width:720px;margin:40px auto 0}
.author-photo{width:120px;height:120px;border-radius:50%;object-fit:cover;margin-bottom:18px;border:4px solid #fff;box-shadow:0 10px 30px -10px rgba(0,0,0,.35)}
.author-body h3{font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);font-size:32px;color:var(--fg)}
.author-role{color:var(--tac);font-size:13px;margin-top:10px;font-weight:700;letter-spacing:.5px;text-transform:uppercase}
.author-body p{color:var(--fg2);font-size:15px;line-height:1.7;margin-top:14px}
.author-quote{margin-top:24px;background:var(--ico-bg);border-left:4px solid var(--tac);padding:16px 20px;border-radius:8px;color:var(--fg);font-weight:700;font-size:15px;line-height:1.5}
/* faq */
.faq{padding:72px 20px}
.faq .wrap{max-width:780px;text-align:left}
.faq h2{margin:0 0 28px;text-align:center;font-size:calc(clamp(26px,5vw,36px)*var(--h2-s))}
.faq-list{display:grid;gap:12px}
.faq-item{background:var(--card);border:1px solid var(--cline);border-radius:calc(var(--r)*.8);padding:16px;transition:border-color .28s ease,box-shadow .28s ease}
.faq-item:has(.faq-q[aria-expanded="true"]){border-color:rgba(var(--ac-rgb),.55);box-shadow:0 12px 30px -18px rgba(var(--ac-rgb),.6)}
.faq-q{width:100%;color:var(--fg);display:flex;justify-content:space-between;align-items:center;font-size:15px;font-weight:700;text-align:left}
.faq-q .s{color:var(--tac);font-size:22px;line-height:1;margin-left:12px;transition:transform .28s cubic-bezier(.34,1.4,.64,1)}
.faq-q[aria-expanded="true"] .s{transform:rotate(180deg) scale(1.2)}
.faq-a{margin:12px 0 0;color:var(--fg2);font-size:14px;line-height:1.6;max-height:420px;opacity:1;overflow:hidden;transition:max-height .34s ease,opacity .26s ease .06s,margin-top .34s ease}
.faq-a[hidden]{display:block;max-height:0;opacity:0;margin-top:0}
/* final */
.final{padding:68px 20px}
.final.t-dark{background:linear-gradient(135deg,var(--navy) 0%,var(--dark) 100%)}
.final .wrap{max-width:780px}
.final p{color:var(--fg2);font-size:15.5px;line-height:1.55;margin-top:18px}
.final .btn{margin-top:26px}
.final .final-foot{margin-top:14px;font-size:12px;color:var(--fg3)}
/* rodapé */
.foot{background:var(--dark);border-top:1px solid rgba(255,255,255,.06);padding:28px 20px 90px;text-align:center;color:rgba(255,255,255,.42);font-size:11.5px;line-height:1.6}
.foot b{color:rgba(255,255,255,.7)}.foot p+p{margin-top:8px}
/* popup de vendas */
.popup{position:fixed;left:16px;bottom:16px;z-index:9999;background:var(--beige);color:#fff;border:1px solid var(--card-line);border-radius:14px;padding:10px 36px 10px 12px;display:flex;align-items:center;gap:12px;box-shadow:0 20px 50px -15px rgba(0,0,0,.7);max-width:320px;transform:translateX(-130%);opacity:0;transition:transform .45s ease,opacity .45s ease;pointer-events:none}
.popup.show{transform:translateX(0);opacity:1;pointer-events:auto}
.popup-txt{flex:1;min-width:0;text-align:left}
.popup-t{font-size:13px;font-weight:700;line-height:1.25;color:var(--ac)}
.popup-m{font-size:11px;color:rgba(255,255,255,.7);margin-top:2px}
.popup-x{position:absolute;top:6px;right:8px;color:rgba(255,255,255,.5);font-size:16px;line-height:1}
/* ícones */
.sprite{position:absolute;width:0;height:0;overflow:hidden}
.ic{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0}
.dot{width:6px;height:6px;border-radius:50%;background:currentColor;animation:pulsa 2s ease-out infinite;flex-shrink:0}
@keyframes pulsa{0%{box-shadow:0 0 0 0 rgba(var(--ac-rgb),.6)}100%{box-shadow:0 0 0 7px rgba(var(--ac-rgb),0)}}
/* upsell */
.upsell-ov{position:fixed;inset:0;background:rgba(0,0,0,.6);backdrop-filter:blur(3px);display:flex;align-items:center;justify-content:center;padding:18px;z-index:100;opacity:0;pointer-events:none;transition:opacity .22s ease}
.upsell-ov.show{opacity:1;pointer-events:auto}
.upsell-card{position:relative;width:100%;max-width:420px;background:radial-gradient(130% 90% at 50% 0%,var(--card-dark) 0%,var(--navy) 55%,var(--dark) 100%);border-radius:calc(var(--r) + 6px);box-shadow:0 40px 80px -20px rgba(0,0,0,.55),0 0 0 1px rgba(var(--ac-rgb),.35);padding:30px 26px 26px;text-align:center;color:#fff;transform:translateY(14px) scale(.97);transition:transform .25s ease}
.upsell-ov.show .upsell-card{transform:translateY(0) scale(1)}
.upsell-x{position:absolute;top:12px;right:14px;color:rgba(255,255,255,.55);font-size:20px;line-height:1;padding:4px}
.upsell-tag{display:inline-block;background:var(--hl);color:#14110a;font-size:11px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;padding:6px 14px;border-radius:var(--r-pill);margin-bottom:14px}
.upsell-card h3{font-family:var(--f-t);font-weight:var(--t-w);text-transform:var(--tt);letter-spacing:var(--t-ls);font-size:calc(22px*var(--h2-s));line-height:1.2;margin-bottom:8px}
.upsell-card p{color:rgba(255,255,255,.75);font-size:14px;line-height:1.55;margin-bottom:18px}
.upsell-price{display:flex;align-items:baseline;justify-content:center;gap:8px;margin-bottom:20px}
.upsell-price .old{color:rgba(255,255,255,.45);text-decoration:line-through;font-size:15px}
.upsell-price .new{font-family:var(--f-t);color:var(--ac);font-size:36px;font-weight:var(--t-w)}
.upsell-yes{display:block;width:100%;background:linear-gradient(180deg,var(--btn-from) 0%,var(--btn-to) 100%);color:var(--btn-text);padding:16px;border-radius:var(--r-btn);text-align:center;font-size:14px;font-weight:800;letter-spacing:.5px;text-transform:uppercase;box-shadow:0 14px 30px -10px rgba(var(--btn-rgb),.55)}
.upsell-no{display:inline-block;margin-top:14px;color:rgba(255,255,255,.5);font-size:13px;text-decoration:underline}
@media(prefers-reduced-motion:reduce){.dot,.pn-arw,.mockup img,.mk-stage{animation:none}*,::before,::after{transition-duration:.01ms!important}}
"""

JS = r"""
(function(){"use strict";
var faixa=document.getElementById("oferta-com-prazo");
if(faixa){
  var padrao=document.getElementById("beneficio-permanente");
  var inicio=Number(faixa.dataset.inicio),fim=Number(faixa.dataset.fim),alarme;
  function conferirPrazo(){
    clearTimeout(alarme);
    var agora=Date.now(),ativa=agora>=inicio && agora<fim;
    faixa.hidden=!ativa;
    padrao.hidden=ativa;
    if(agora<fim)alarme=setTimeout(conferirPrazo,Math.min(60000,(ativa?fim:inicio)-agora));
  }
  conferirPrazo();
  document.addEventListener("visibilitychange",conferirPrazo);
  window.addEventListener("pageshow",conferirPrazo);
}
var faq=document.getElementById("faq");
if(faq)faq.addEventListener("click",function(e){var b=e.target.closest(".faq-q");if(!b)return;var open=b.getAttribute("aria-expanded")==="true";
this.querySelectorAll(".faq-q").forEach(function(q){q.setAttribute("aria-expanded","false");q.lastElementChild.textContent="+";document.getElementById(q.getAttribute("aria-controls")).hidden=true;});
if(!open){b.setAttribute("aria-expanded","true");b.lastElementChild.textContent="−";document.getElementById(b.getAttribute("aria-controls")).hidden=false;}});
var semMov=window.matchMedia?matchMedia("(prefers-reduced-motion: reduce)"):{matches:false};
function rolarAte(el){var m=parseFloat(getComputedStyle(el).scrollMarginTop)||0,lim=Math.max(0,document.documentElement.scrollHeight-innerHeight),dest=Math.max(0,Math.min(lim,el.getBoundingClientRect().top+pageYOffset-m)),ini=pageYOffset,dist=dest-ini;
if(semMov.matches||Math.abs(dist)<2||!window.requestAnimationFrame){scrollTo(0,dest);return;}
var dur=Math.min(900,Math.max(350,Math.abs(dist)*.45)),t0=null;requestAnimationFrame(function p(t){if(t0===null)t0=t;var k=Math.min(1,(t-t0)/dur),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;scrollTo(0,ini+dist*e);if(k<1)requestAnimationFrame(p);});}
document.addEventListener("click",function(e){var a=e.target.closest?e.target.closest('a[href^="#"]'):null;if(!a)return;var id=a.getAttribute("href").slice(1);if(!id)return;var el=document.getElementById(id);if(!el)return;e.preventDefault();rolarAte(el);if(history.replaceState)history.replaceState(null,"","#"+id);});
(function(){var ks=["utm_source","utm_medium","utm_campaign","utm_content","utm_term","src","sck","fbclid"],v=new URLSearchParams(location.search),l=new URLSearchParams(),tem=false;
ks.forEach(function(k){var x=v.get(k);if(x){l.set(k,x);tem=true;}});
if(!tem){l.set("utm_source","organic");l.set("utm_medium","organic");l.set("utm_campaign","organic");}
var extra=l.toString();document.querySelectorAll("a[data-checkout]").forEach(function(a){var h=a.getAttribute("href");if(!h||h.charAt(0)==="#")return;var url=new URL(h,location.href);l.forEach(function(v,k){url.searchParams.set(k,v)});a.href=url.href;});})();
(function(){var lb=document.querySelector(".basic .cta"),ov=document.getElementById("upsell-ov");if(!lb||!ov)return;var dest=lb.getAttribute("href");lb.href="javascript:void(0)";lb.removeAttribute("target");
function fechar(){ov.classList.remove("show");}
lb.addEventListener("click",function(e){e.preventDefault();ov.classList.add("show");});
document.getElementById("upsell-x").addEventListener("click",fechar);
var no=document.getElementById("upsell-no");if(dest&&dest.charAt(0)!=="#"){no.href=dest;no.setAttribute("data-checkout","");}no.addEventListener("click",fechar);
ov.addEventListener("click",function(e){if(e.target===ov)fechar();});
document.addEventListener("keydown",function(e){if(e.key==="Escape")fechar();});})();
// iPhone/Safari corta o envio do InitiateCheckout (fbq e Utmify) quando a página troca na hora: segura a ida pro checkout 600 ms
(function(){var indo=false;document.addEventListener("click",function(e){var a=e.target.closest?e.target.closest("a[data-checkout]"):null;if(!a||e.button||e.metaKey||e.ctrlKey||e.shiftKey||a.target==="_blank")return;
var h=a.href;if(!/^https?:/.test(h))return;e.preventDefault();if(indo)return;indo=true;if(typeof fbq==="function")fbq("track","InitiateCheckout");
setTimeout(function(){location.href=h;},600);setTimeout(function(){indo=false;},3000);});})();
var sales=__SALES__,pop=document.getElementById("popup");
if(pop&&sales.length){var pt=document.getElementById("popup-t"),pm=document.getElementById("popup-m"),i=0,hT=0,killed=false;
function show(){if(killed)return;var s=sales[i];pt.textContent=s[0];pm.textContent=s[1];pop.classList.add("show");clearTimeout(hT);hT=setTimeout(function(){pop.classList.remove("show");},5000);}
setTimeout(show,3000);var loop=setInterval(function(){i=(i+1)%sales.length;show();},10000);
document.getElementById("popup-x").addEventListener("click",function(){killed=true;clearInterval(loop);clearTimeout(hT);pop.classList.remove("show");});}
if(!semMov.matches)document.querySelectorAll(".dep-track").forEach(function(track){var mq=track.parentNode,pos=0,last=0,hold=false,off=false,rT,drag=null;
function pause(){hold=true;clearTimeout(rT);}function resume(){clearTimeout(rT);rT=setTimeout(function(){hold=false;pos=mq.scrollLeft;},2500);}
requestAnimationFrame(function tick(t){var dt=last?Math.min(t-last,100):0;last=t;if(!hold&&!off&&!drag){var half=track.scrollWidth/2;pos+=dt*.028;if(pos>=half)pos-=half;mq.scrollLeft=pos;}requestAnimationFrame(tick);});
mq.addEventListener("touchstart",pause,{passive:true});mq.addEventListener("touchend",resume);mq.addEventListener("mouseenter",pause);
mq.addEventListener("mouseleave",function(){drag=null;mq.classList.remove("drag");resume();});
mq.addEventListener("pointerdown",function(e){if(e.pointerType!=="mouse")return;e.preventDefault();drag={x:e.clientX,s:mq.scrollLeft};mq.classList.add("drag");});
mq.addEventListener("pointermove",function(e){if(drag)mq.scrollLeft=drag.s-(e.clientX-drag.x);});
addEventListener("pointerup",function(){drag=null;mq.classList.remove("drag");});
if("IntersectionObserver"in window)new IntersectionObserver(function(en){off=!en[0].isIntersecting;},{rootMargin:"300px"}).observe(mq);});
var mk=document.querySelector(".mockup");
if(mk&&"IntersectionObserver"in window)new IntersectionObserver(function(en){mk.classList.toggle("paused",!en[0].isIntersecting);},{rootMargin:"300px"}).observe(mk);
})();
"""


PAPEIS = {  # largura máxima gerada (2x a exibida, pra tela retina)
    "hero": 1240, "ficha": 560, "bonus": 720, "foto": 960, "garantia": 360, "autor": 300, "depoimento": 560,
}


def otimizar(origem, destino_sem_ext, papel):
    """Redimensiona e salva no formato mais leve (WebP quase sempre). Devolve (arquivo, w, h, info)."""
    from PIL import Image
    im = Image.open(origem)
    im.load()
    alfa = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
    im = im.convert("RGBA" if alfa else "RGB")
    if alfa:  # corta borda transparente sobrando
        bbox = im.getchannel("A").getbbox()
        if bbox:
            im = im.crop(bbox)
    larg = PAPEIS.get(papel, 960)
    if im.width > larg:
        im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    import io
    cands = {}
    b = io.BytesIO(); im.save(b, "WEBP", quality=80, method=6); cands["webp"] = b.getvalue()
    b = io.BytesIO()
    if alfa:
        im.save(b, "PNG", optimize=True); cands["png"] = b.getvalue()
    else:
        im.save(b, "JPEG", quality=82, optimize=True, progressive=True); cands["jpg"] = b.getvalue()
    ext = "webp"  # padrão do operador: toda foto em WebP
    arq = f"{destino_sem_ext}.{ext}"
    with open(arq, "wb") as fh:
        fh.write(cands[ext])
    info = " x ".join(f"{k} {len(v) / 1024:.0f}KB" for k, v in cands.items())
    return arq, im.width, im.height, info


class Pagina:
    def __init__(self, c, saida=None, base=None):
        self.c = c
        self.saida, self.base = saida, base
        self.relatorio = []
        self.usados = {"check", "x", "gift", "star", "shield", "arrow-down"}
        v = c.get("visual") or {}
        base = dict(ESTILOS[v.get("estilo") or c.get("estilo") or "netlify"])
        base.update({k: val for k, val in v.items() if k != "estilo"})
        if c.get("paleta"):
            base["paleta"] = c["paleta"]
        self.V = base
        self.tons = dict(TONS[base["tema"]])
        self.tons.update(c.get("tons") or {})
        self.idioma=c.get("idioma") or "pt-BR"
        self.lg=self.idioma.lower().split("-")[0]
        self.moeda=c.get("moeda") or moeda(c.get("planos",{}).get("basico",{}).get("preco")) or ("BRL" if self.lg=="pt" else "")
        self.L=TEXTOS.get(self.lg,c.get("textos",{}))
        self.meses={"es":MESES_ES,"pt":MESES,"en":MESES_EN}.get(self.lg,c.get("meses",[]))
        self.ex=EXTRAS.get(self.lg,c.get("rotulos",[]))
        if set(TEXTOS["pt"])-set(self.L) or len(self.meses)!=12 or len(self.ex)!=10:
            raise ValueError("Idioma requer catálogo completo de textos, meses e rotulos.")
        self.fuso=c.get("fuso")
        if self.fuso:
            ZoneInfo(self.fuso)

    def img(self, src, papel, nome):
        """URL externa passa direto; arquivo local vira img/<nome>.webp otimizado. Devolve (src, w, h)."""
        if not src or str(src).startswith(("http://", "https://", "data:")):
            return src, None, None
        caminho = src if os.path.isabs(src) else os.path.join(self.base or ".", src)
        os.makedirs(os.path.join(self.saida, "img"), exist_ok=True)
        arq, w, h, info = otimizar(caminho, os.path.join(self.saida, "img", nome), papel)
        self.relatorio.append(f"{os.path.basename(arq)} {w}x{h} ({info})")
        return "img/" + os.path.basename(arq), w, h

    def i(self, nome, extra=""):
        self.usados.add(nome if nome in ICONES else "check")
        return ic(nome, extra)

    def sec(self, nome, extra=""):
        return f'sec t-{self.tons.get(nome, "dark")} {extra}'.strip()

    def topbar(self):
        tb = self.c.get("topbar", {})
        if isinstance(tb, str):
            tb = {"texto": tb}
        # Em briefings antigos a própria mensagem contém "somente hoje".
        base = self.L["topo"] if tb.get("data_de_hoje") else (tb.get("texto") or self.L["topo"])
        txt = t(base)
        prazo = tb.get("prazo")
        if prazo is not None:
            if not isinstance(prazo, dict) or prazo.get("aprovado") is not True or not self.fuso:
                raise ValueError("Prazo exige aprovação explícita e fuso IANA da oferta.")
            for campo in ("beneficio", "inicio", "fim", "fonte", "apos"):
                if not isinstance(prazo.get(campo), str) or not prazo[campo].strip():
                    raise ValueError("Falta topbar.prazo." + campo)
            zona = ZoneInfo(self.fuso)
            def instante(chave):
                data = datetime.fromisoformat(prazo[chave])
                if data.tzinfo is None or data.second or data.microsecond or data.astimezone(zona).utcoffset() != data.utcoffset():
                    raise ValueError("Confira hora, minuto e deslocamento UTC no fuso da oferta.")
                return data
            ini, fim = instante("inicio"), instante("fim")
            if fim <= ini:
                raise ValueError("O fim da oferta deve ser posterior ao início.")
            ate = {"pt": "até", "es": "hasta", "en": "until"}.get(self.lg) or prazo.get("ate")
            if not ate:
                raise ValueError("Informe topbar.prazo.ate no idioma do mercado.")
            data = fim.strftime("%m/%d/%Y" if self.idioma.lower()=="en-us" else "%Y-%m-%d" if self.lg not in ("pt","es") else "%d/%m/%Y")
            limite = f'{data} {fim:%H:%M} ({self.fuso}, UTC{fim.isoformat()[-6:]})'
            txt = (f'<span id="beneficio-permanente">{txt}</span>'
                   f'<span hidden id="oferta-com-prazo" data-inicio="{int(ini.timestamp()*1000)}" '
                   f'data-fim="{int(fim.timestamp()*1000)}">{t(prazo["beneficio"])} '
                   f'{t(ate)} {t(limite)}</span>')
        estilo = self.V.get("topo", "solido")
        if estilo == "listrado":
            txt = f'<span class="tb">{txt}</span>'
        return f'<div class="topbar topbar--{estilo}">{txt}</div>'

    def mockup(self):
        h = self.c["hero"]
        if h.get("imagem"):
            src, w, hh = self.img(h["imagem"], "hero", "mockup")
            self.hero_src = src
            return (f'<div class="mockup mockup--img"><img src="{a(src)}" width="{w or 1160}" height="{hh or 1100}" '
                    f'alt="{a(h.get("imagem_alt", self.c["produto"]))}" fetchpriority="high" decoding="async"></div>')
        m = self.c.get("mockup", {})
        fichas = m.get("fichas") or []
        icones = m.get("icones") or ["eye", "search", "wrench"]

        def sheet(cls, f, icn):
            linhas = "".join(f"<i>{t(x)}</i>" for x in (f.get("linhas") or [])[:3])
            return (f'<div class="mk-sheet {cls}"><div class="sh">{t(f.get("rotulo", "FICHA"))}</div>'
                    f'<div class="st">{t(f.get("titulo", ""))}</div><div class="sv">{self.i(icn)}</div>'
                    f'<div class="sl">{linhas}</div></div>')

        f1 = fichas[0] if fichas else {}
        f2 = fichas[1] if len(fichas) > 1 else {}
        grid = "".join(f"<i>{self.i(x)}</i>" for x in icones[:3])
        phone = ""
        if m.get("celular", True):
            phone = (f'<div class="mk-phone"><i><b>{t(m.get("celular_titulo", f1.get("titulo", "")))}</b>'
                     '<em></em><s></s><s style="width:80%"></s><s style="width:60%"></s><em style="height:18%"></em><s></s></i></div>')
        badge = f'<div class="mk-badge"><b>{t(m["numero"])}</b><span>{t(m.get("numero_label", ""))}</span></div>' if m.get("numero") else ""
        return ('<div class="mockup" role="img" aria-label="' + a(m.get("alt", self.c["produto"])) + '"><div class="mk"><div class="mk-stage"><div class="mk-glow"></div>'
                + sheet("s1", f1, icones[0]) + sheet("s2", f2, icones[1 % len(icones)])
                + f'<div class="mk-cover"><div class="ck">{t(m.get("rotulo", "GUIA VISUAL"))}</div>'
                  f'<div class="ct">{t(m.get("titulo", self.c["produto"]))}</div>'
                  f'<div class="cs">{t(m.get("subtitulo", ""))}</div><div class="cg">{grid}</div></div>'
                + phone + badge + '</div></div></div>')

    def hero(self):
        h = self.c["hero"]
        selos = h.get("selos") or []
        selos_html = ('<div class="hero-seals">' + "".join(f"<span>{self.i('check')}{t(s)}</span>" for s in selos) + "</div>") if selos else ""
        return f"""<section class="{self.sec("hero", "hero hero--" + self.V["hero"] + ("" if self.c.get("visual", {}).get("grade", True) else " sem-grade"))}"><div class="wrap"><div class="hero-grid">
<div class="hero-txt"><span class="hero-badge"><span class="dot" aria-hidden="true"></span>{t(h["badge"])}</span>
<h1>{t(h["titulo"])}</h1>
{f'<p class="hero-count">{t(h["contador"])}</p>' if h.get("contador") else ""}
<p class="hero-sub">{t(h["sub"])}</p></div>
{self.mockup()}
<div class="hero-cta"><a class="btn" href="#planos">{t(h.get("cta", self.L["cta"]))} <span class="arw" aria-hidden="true">→</span></a>
{selos_html}</div>
</div></div></section>"""

    def entrega(self):
        e = self.c.get("entrega")
        if not e:
            return ""
        li = "".join(f'<li><i>{self.i(x.get("icone", "check"))}</i><span>{t(x["texto"])}</span></li>' for x in e["itens"])
        return f"""<section class="{self.sec("entrega", "deliver")}"><div class="wrap"><div class="deliver-card">
<h2>{t(e.get("titulo", "COMO VOCÊ RECEBE?"))}</h2><ul class="deliver-list">{li}</ul></div></div></section>"""

    def dores(self):
        d = self.c.get("dores")
        if not d:
            return ""
        li = "".join(f'<li><div class="ico">{self.i(x.get("icone", "alert"))}</div><span>{t(x["texto"])}</span></li>' for x in d["itens"])
        return f"""<section class="{self.sec("dores", "pain")}"><div class="wrap">
<span class="pill">{t(d.get("pill", self.L["pill_dores"]))}</span>
<h2 class="h2">{t(d["titulo"])}</h2><div class="rule"></div>
<ul class="pain-list">{li}</ul>
<p class="pain-note">{t(d.get("fecho", "SE MARCOU PELO MENOS 1, ESSE MATERIAL FOI FEITO PRA VOCÊ."))}</p>
</div></section>"""

    def previas(self):
        p = self.c.get("previas")
        if not p:
            return ""
        cards = []
        for n, x in enumerate(p.get("imagens") or [], 1):
            src, w, hh = self.img(x["src"], "ficha", f"ficha-{n:02d}")
            dim = f' width="{w}" height="{hh}"' if w else ""
            cards.append(f'<figure class="prev-img"><img src="{a(src)}"{dim} alt="{a(x.get("legenda", ""))}" loading="lazy" decoding="async">'
                         + (("<figcaption>" + t(x["legenda"]) + "</figcaption>") if x.get("legenda") and p.get("mostrar_legenda") else "") + "</figure>")
        for n, x in enumerate(p.get("fichas") or [], 1):
            linhas = "".join(f"<li>{t(l)}</li>" for l in x.get("linhas", []))
            cards.append(
                f'<article class="fch"><div class="fch-h"><span>{t(x.get("rotulo", "FICHA"))}</span><span>{t(x.get("numero", f"{n:02d}"))}</span></div>'
                f'<div class="fch-t">{t(x["titulo"])}</div><div class="fch-v">{self.i(x.get("icone", "eye"))}</div>'
                f'<ul class="fch-l">{linhas}</ul>'
                + (f'<div class="fch-f">{t(x["rodape"])}</div>' if x.get("rodape") else "") + "</article>")
        topo = f"""<section class="{self.sec("previas", "prev")}"><div class="wrap">
<span class="pill">{t(p.get("pill", "POR DENTRO"))}</span>
<h2 class="h2">{t(p["titulo"])}</h2>
{f'<p class="prev-sub">{t(p["sub"])}</p>' if p.get("sub") else ""}
</div>"""
        if p.get("carrossel"):  # passa sozinho (mesmo motor dos depoimentos); cópia oculta fecha o loop
            cards = [c.replace(' loading="lazy"', "") for c in cards]
            dup = "".join(c.replace('<figure class="prev-img"', '<figure class="prev-img" aria-hidden="true"', 1)
                          .replace('<article class="fch"', '<article class="fch" aria-hidden="true"', 1) for c in cards)
            return topo + f'<div class="marquee"><div class="dep-track">{"".join(cards)}{dup}</div></div></section>'
        return topo + f"""<div class="prev-track">{"".join(cards)}</div>
<div class="wrap"><p class="prev-hint">{t(p.get("dica", "Arraste pro lado pra ver mais →"))}</p></div></section>"""

    def incluido(self):
        x = self.c["incluido"]
        li = "".join(f'<li><i>{self.i("check")}</i><span>{t(s)}</span></li>' for s in x["itens"])
        cta = f'<div class="inc-cta"><a class="btn" href="#planos">{t(x["cta"])} <span class="arw" aria-hidden="true">→</span></a></div>' if x.get("cta") else ""
        pill = f'<span class="pill">{t(x["pill"])}</span><br><br>' if x.get("pill") else ""
        return f"""<section class="{self.sec("incluido", "included")}"><div class="wrap">{pill}
<h2 class="h2">{t(x.get("titulo", "O QUE VOCÊ *VAI RECEBER*"))}</h2><div class="rule"></div>
<ul class="inc-grid">{li}</ul>{cta}</div></section>"""

    def publico(self):
        p = self.c.get("publico")
        if not p:
            return ""
        li = "".join(f'<li><div class="ico">{self.i(x.get("icone", "user"))}</div><div><b>{t(x["titulo"])}</b>'
                     + (("<p>" + t(x["texto"]) + "</p>") if x.get("texto") else "") + "</div></li>"
                     for x in p["itens"])
        return f"""<section class="{self.sec("publico", "aud")}"><div class="wrap">
<span class="pill">{t(p.get("pill", self.L["pill_publico"]))}</span>
<h2 class="h2">{t(p["titulo"])}</h2><div class="rule"></div>
<ul class="aud-grid">{li}</ul></div></section>"""

    def conta(self):
        k = self.c.get("conta")
        if not k:
            return ""
        rows = "".join(f"<li><span>{t(r[0])}</span><b>{t(r[1])}</b></li>" for r in k.get("linhas", []))
        solo = "" if (self.c.get("publico") and self.tons.get("publico") == self.tons.get("conta")) else " solo"
        return f"""<section class="{self.sec("conta", "calc" + solo)}"><div class="calc-card">
<h3>{t(k["titulo"])}</h3>{f'<ul class="calc-rows">{rows}</ul>' if rows else ""}
<p>{t(k["texto"])}</p></div></section>"""

    def metodo(self):
        m = self.c.get("metodo")
        if not m:
            return ""
        li = "".join(f'<li><b class="mt-n">{n:02d}</b><div><h3>{t(x["titulo"])}</h3><p>{t(x.get("texto", ""))}</p></div></li>'
                     for n, x in enumerate(m["passos"], 1))
        return f"""<section class="{self.sec("metodo", "method")}"><div class="wrap">
<span class="pill">{t(m.get("pill", "COMO FUNCIONA"))}</span>
<h2 class="h2">{t(m["titulo"])}</h2><div class="rule"></div>
<ol class="mt-list" style="--n:{len(m["passos"])}">{li}</ol></div></section>"""

    def ganhos(self):
        g = self.c.get("ganhos")
        if not g:
            return ""
        rows = "".join(f'<tr><td>{t(r[0])}</td><td>{t(r[1])}</td></tr>' for r in g["linhas"])
        cab = g.get("cabecalho") or ["", ""]
        return f"""<section class="{self.sec("ganhos", "earn")}"><div class="wrap">
<span class="pill">{t(g.get("pill", "QUANTO DÁ PRA GANHAR"))}</span>
<h2 class="h2">{t(g["titulo"])}</h2>{f'<p class="earn-sub">{t(g["sub"])}</p>' if g.get("sub") else ""}<div class="rule"></div>
<table class="earn-t"><thead><tr><th>{t(cab[0])}</th><th>{t(cab[1])}</th></tr></thead><tbody>{rows}</tbody></table>
{f'<p class="earn-note">{t(g["nota"])}</p>' if g.get("nota") else ""}</div></section>"""

    def compativel(self):
        k = self.c.get("compativel")
        if not k:
            return ""
        chips = "".join(f"<li>{t(x)}</li>" for x in k["itens"])
        return f"""<section class="{self.sec("compativel", "compat")}"><div class="wrap">
<h2 class="h2">{t(k["titulo"])}</h2><div class="rule"></div><ul class="chips">{chips}</ul>
{f'<p class="earn-note">{t(k["nota"])}</p>' if k.get("nota") else ""}</div></section>"""

    def bonus(self):
        b = self.c.get("bonus")
        if not b:
            return ""
        nome_c = self.c["planos"]["completo"].get("nome", self.ex[3])
        itens = []
        for n, x in enumerate(b["itens"], 1):
            if x.get("imagem"):
                src, w, hh = self.img(x["imagem"], "bonus", f"bonus-{n:02d}")
                img = f'<img src="{a(src)}" alt="{self.ex[0]} {n:02d}: {a(x["titulo"])}" loading="lazy" decoding="async">'
            else:
                img = (f'<div class="bonus-gen"><span class="bk">{self.L["bonus_n"]} {n:02d}</span><div class="bi">{self.i(x.get("icone", "gift"))}</div>'
                       f'<div class="bt">{t(x.get("titulo_capa", x["titulo"]))}</div></div>')
            itens.append(f'<li><div class="bonus-img">{img}</div><h3><i>{self.L["bonus_n"]} {n:02d}</i>{t(x["titulo"])}</h3>'
                         f'<p class="bonus-desc">{t(x["descricao"])}</p>'
                         + (f'<div class="strike">{t(x["valor"])}</div>' if x.get("valor") else "")
                         + f'<div class="bonus-free">{t(b.get("selo", self.L["gratis"]))}</div></li>')
        total = b.get("total")
        if not total:
            vals = [preco_num(x.get("valor")) for x in b["itens"]]
            if all(vals):
                total = formatar(sum(vals),self.moeda,self.idioma)
        return f"""<section class="{self.sec("bonus", "bonus")}"><div class="wrap">
<span class="pill">{t(b.get("pill", self.L["somente_no"] + nome_c))}</span>
<h2 class="h2">{t(b.get("titulo", self.L["bonus_tit"]))}</h2>
<p class="bonus-sub">{t(b.get("sub", self.L["acesso_com"] + nome_c))}</p>
<ul class="bonus-grid">{"".join(itens)}</ul>
<div class="bonus-total"><div class="t1">{self.L["valor_bonus"]}</div><div class="t2">{self.L["gratis_curto"]}</div>
{f'<div class="strike">({t(total)})</div>' if total else ""}
<div class="t3">{self.L["tudo_incluido"]} {t(b.get("plano_label", nome_c.title()))}</div><div class="t4">{self.L["acesso_imediato"]}</div></div>
</div></section>"""

    def depoimentos(self):
        d = self.c.get("depoimentos")
        if not d or not (d.get("imagens") or d.get("textos")):
            return ""
        cards = []
        for n, x in enumerate(d.get("imagens") or [], 1):
            src, _, _ = self.img(x, "depoimento", f"depoimento-{n:02d}")
            cards.append(f'<div class="dep"><img src="{a(src)}" alt="Depoimento {n}" loading="lazy" decoding="async"></div>')
        for x in d.get("textos") or []:
            cards.append(f'<div class="dep"><div class="dep-txt"><div class="stars">★★★★★</div><p>{t(x["texto"])}</p>'
                         f'<b>{t(x["nome"])}</b><small>{t(x.get("detalhe", ""))}</small></div></div>')
        dup = "".join(c.replace('class="dep"', 'class="dep" aria-hidden="true"', 1) for c in cards)
        return f"""<section class="{self.sec("depoimentos", "deps")}"><div class="wrap">
<span class="pill">{t(d.get("pill", "RESULTADOS REAIS"))}</span>
<h2 class="h2">{t(d.get("titulo", "O QUE ESTÃO *DIZENDO*"))}</h2>
{f'<p class="deps-sub">{t(d["sub"])}</p>' if d.get("sub") else ""}
</div><div class="marquee"><div class="dep-track" id="dep-track">{"".join(cards)}{dup}</div></div></section>"""

    def destaque_plano(self, p, nome, bonus):
        """Apenas agregados conferidos. Não publica a fonte privada no HTML."""
        nd = p.get("nudge")
        nd = nd if isinstance(nd, dict) else {}
        dados = nd.get("compras")
        idioma = self.lg
        mensagens = {
            "pt": ("dos compradores", "escolheram o", "O", "inclui", "Confira o que vem no", "de"),
            "es": ("de los compradores", "eligieron el", "El", "incluye", "Descubre qué incluye el", "de"),
            "en": ("of buyers", "chose", "With", "you also get", "See what's included in", "of"),
        }
        plano = f'<em>{a(nome)}</em>'
        texto = t(self.ex[7].format(c=nome))
        icone = self.i("gift" if bonus else "star", "pn-gift")
        extra = ""
        if idioma in mensagens:
            publico, verbo, com, recebe, veja, de = mensagens[idioma]
            titulo = (bonus[0].get("titulo") or "").replace("*", "").strip() if bonus else ""
            texto = (f"{com} {plano} {recebe} {a(titulo)}" if titulo
                     else f"{veja} {plano}")
            if isinstance(dados, dict) and dados.get("verificado") is True:
                total, qtd = dados.get("total"), dados.get("completo")
                fonte = dados.get("fonte")
                try:
                    inicio = date.fromisoformat(dados["inicio"])
                    fim = date.fromisoformat(dados["fim"])
                except (KeyError, TypeError, ValueError):
                    inicio, fim = date.max, date.min
                hoje = datetime.now(ZoneInfo(self.fuso)).date() if self.fuso else date.today()
                if (type(total) is int and type(qtd) is int and total >= 30
                        and total < 2 * qtd <= 2 * total and inicio <= fim <= hoje
                        and isinstance(fonte, str) and fonte.strip()):
                    segmento = dados.get("publico")
                    if dados.get("publico_verificado") is True and isinstance(segmento, str) and segmento.strip():
                        publico = segmento.strip()
                    percentual = min(99 if qtd < total else 100, (100 * qtd + total // 2) // total)
                    if percentual > 50:
                        icone = f"<b>{percentual}%</b>"
                        texto = f"{a(publico)} {verbo} {plano}"
                        fmt = "%Y-%m-%d" if idioma == "en" else "%d/%m/%Y"
                        extra = (f'<span class="pn-bar" aria-hidden="true"><i style="width:{percentual}%"></i></span>'
                                 f'<small class="pn-base">{qtd} {de} {total} · {inicio:{fmt}} – {fim:{fmt}}</small>')
        return (f'<a class="plan-nudge" href="#premium"><span class="pn-stat">{icone}'
                f'<span>{texto}</span>{self.i("arrow-down", "pn-arw")}</span>{extra}</a>')

    def planos(self):
        p = self.c["planos"]
        b, c = p["basico"], p["completo"]
        curto = c.get("nome_curto", self.ex[4])
        bonus = (self.c.get("bonus") or {}).get("itens", [])
        bli = "".join(f'<li><span class="mk-i ok">{self.i("check")}</span><span>{t(s)}</span></li>' for s in b["itens"])
        nao = b.get("nao") or ([self.L["sem_bonus"].format(n=len(bonus))] if bonus else [])
        bli += "".join(f'<li><span class="mk-i no">{self.i("x")}</span><span class="off">{t(s)}</span></li>' for s in nao)
        cli = "".join(f'<li><span class="ck">{self.i("check")}</span><span>{t(s)}</span></li>' for s in c["itens"])
        for n, x in enumerate(bonus, 1):
            cli += f'<li><span class="gf">{self.i("gift")}</span><span>{self.L["bonus_n"]} {n:02d}: {t(x["titulo"])}<i>{t(x["descricao"])}</i></span></li>'
        if bonus:
            cli += f'<li class="hl"><span>{self.i("star")}</span><span>{t(c.get("destaque", self.L["inclui_bonus"].format(n=len(bonus))))}</span></li>'
        nudge = self.destaque_plano(p, curto, bonus)
        def pimg(x, nome):
            if not x.get("imagem"):
                return ""
            src, w, hh = self.img(x["imagem"], "hero", nome)
            return f'<div class="plan-img"><img src="{a(src)}" width="{w}" height="{hh}" alt="{a(x.get("nome", ""))}" loading="lazy" decoding="async"></div>'
        dias = self.c.get("garantia", {}).get("dias", 30)
        foot = p.get("rodape") or [self.L["garantia_rodape"].format(d=dias), self.L["pag_seguro"]]
        foot_html = "".join(f"<span>{self.i('shield') if n == 0 else ''}{t(s)}</span>" for n, s in enumerate(foot))

        def pbox(x):
            return ('<div class="price-box">' + (('<div class="strike">' + t(x["de"]) + "</div>") if x.get("de") else "")
                    + f'<div class="price">{t(x["preco"])}</div><div class="cap">{self.L["pag_unico"]}</div>'
                    + (f'<div class="inst">{t(x["parcelas"])}</div>' if x.get("parcelas") else "") + "</div>")
        return f"""<section class="{self.sec("planos", "plans")}" id="planos"><div class="wrap">
<span class="pill">{t(p.get("pill", self.L["pill_planos"]))}</span>
<h2 class="h2">{t(p.get("titulo", self.L["tit_planos"]))}</h2><div class="rule"></div>
<div class="plan-grid">
<div class="plan basic"><h3>{t(b.get("nome", self.ex[2]))}</h3><div class="cap">{t(b.get("cap", self.L["so_material"]))}</div>{pimg(b, "plano-basico")}
<ul>{bli}</ul><div class="spacer"></div>{pbox(b)}
<a class="cta" data-checkout href="{a(b.get("link") or "#planos")}">{t(b.get("cta", self.L["cta_basico"]))}</a>{nudge}</div>
<div class="plan premium" id="premium"><div class="tag"><span class="dot" aria-hidden="true"></span>{t(c.get("tag", self.L["recomendado"]))}</div>
<h3>{t(c.get("nome", self.ex[3]))}</h3><div class="cap">{t(c.get("cap", self.L["tudo_liberado"]))}</div>{pimg(c, "plano-completo")}
<ul>{cli}</ul><div class="spacer"></div>{pbox(c)}
<a class="btn btn--full" data-checkout href="{a(c.get("link") or "#planos")}">{t(c.get("cta", self.L["cta_completo"]))} <span class="arw" aria-hidden="true">→</span></a></div>
</div><p class="plans-foot">{foot_html}</p></div></section>"""

    def selo_garantia(self, dias):
        return f"""<svg class="seal" viewBox="0 0 200 200" role="img" aria-label="{self.L["garantia_rodape"].format(d=dias)}">
<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--ac)"/><stop offset="1" stop-color="var(--ac-deep)"/></linearGradient>
<path id="arc" d="M 30 100 A 70 70 0 0 1 170 100"/><path id="arc2" d="M 38 108 A 62 62 0 0 0 162 108"/></defs>
<circle cx="100" cy="100" r="96" fill="url(#sg)"/><circle cx="100" cy="100" r="84" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="2" stroke-dasharray="3 5"/>
<circle cx="100" cy="100" r="58" fill="rgba(0,0,0,.22)"/>
<text font-family="var(--f-b)" font-weight="700" font-size="15" letter-spacing="4" fill="#fff"><textPath href="#arc" startOffset="50%" text-anchor="middle">{self.L["selo1"]}</textPath></text>
<text font-family="var(--f-b)" font-weight="700" font-size="12" letter-spacing="3" fill="#fff"><textPath href="#arc2" startOffset="50%" text-anchor="middle">{self.L["selo2"]}</textPath></text>
<text x="100" y="110" text-anchor="middle" style="font-family:var(--f-t);font-weight:var(--t-w)" font-size="58" fill="#fff">{dias}</text>
<text x="100" y="134" text-anchor="middle" font-weight="700" font-size="14" letter-spacing="4" fill="#fff">{self.ex[8]}</text></svg>"""

    def garantia(self):
        g = self.c.get("garantia", {})
        dias = g.get("dias", 30)
        if g.get("imagem"):
            src, w, hh = self.img(g["imagem"], "garantia", "garantia")
            img = f'<img src="{a(src)}" width="{w or 300}" height="{hh or 300}" alt="{self.L["garantia_rodape"].format(d=dias)}" loading="lazy">'
        else:
            img = self.selo_garantia(dias)
        titulo = g.get("titulo", self.L["garantia_tit"].format(d=dias))
        return f"""<section class="{self.sec("garantia", "warranty")}"><div class="warranty-card">{img}<div class="warranty-text">
<h2 class="h2">{t(titulo)}</h2><div class="rule"></div><p>{t(g.get("texto", ""))}</p></div></div></section>"""

    def autor(self):
        x = self.c.get("autor")
        if not x:
            return ""
        ps = "".join(f"<p>{t(p)}</p>" for p in x.get("paragrafos", []))
        foto = ""
        if x.get("foto"):
            src, _, _ = self.img(x["foto"], "autor", "autor")
            foto = f'<img class="author-photo" src="{a(src)}" alt="{a(x["nome"])}" loading="lazy">'
        return f"""<section class="{self.sec("autor", "author")}"><div class="wrap"><div class="author-head"><span class="pill">{t(x.get("pill", "A HISTÓRIA"))}</span>
<h2 class="h2">{t(x.get("titulo", "QUEM CRIOU O *MATERIAL?*"))}</h2></div>
<div class="author-body">{foto}<h3>{t(x["nome"])}</h3><div class="author-role">{t(x.get("cargo", ""))}</div>{ps}
{f'<div class="author-quote">"{t(x["citacao"])}"</div>' if x.get("citacao") else ""}</div></div></section>"""

    def faq(self):
        f = self.c.get("faq") or []
        if not f:
            return ""
        its = []
        for n, x in enumerate(f, 1):
            ab = n == 1
            its.append(f'<div class="faq-item"><button class="faq-q" type="button" aria-expanded="{"true" if ab else "false"}" aria-controls="fa{n}">'
                       f'<span>{t(x["p"])}</span><span class="s" aria-hidden="true">{"−" if ab else "+"}</span></button>'
                       f'<p class="faq-a" id="fa{n}"{"" if ab else " hidden"}>{t(x["r"])}</p></div>')
        return f"""<section class="{self.sec("faq", "faq")}"><div class="wrap"><h2 class="h2">{t(self.c.get("faq_titulo", self.L["tit_faq"]))}</h2>
<div class="faq-list" id="faq">{"".join(its)}</div></div></section>"""

    def final(self):
        x = self.c["final"]
        dias = self.c.get("garantia", {}).get("dias", 30)
        selos = x.get("selos") or [x.format(d=dias) for x in self.L["selos_final"]]
        sh = "".join(f"<span>{self.i('check')}{t(s)}</span>" for s in selos)
        return f"""<section class="{self.sec("final", "final")}"><div class="wrap"><h2 class="h2">{t(x["titulo"])}</h2><p>{t(x["texto"])}</p>
<a class="btn" href="#planos">{t(x.get("cta", self.L["cta"]))} <span class="arw" aria-hidden="true">→</span></a>
<p class="final-foot">{sh}</p></div></section>"""

    def rodape(self):
        r = self.c.get("rodape", {})
        linhas = r.get("linhas") or self.L["rodape"]
        extra = f'<p>{t(r["empresa"])}</p>' if r.get("empresa") else ""
        return (f'<footer class="foot"><p><b>{t(r.get("marca", self.c["produto"]))}</b> · © {date.today().year} {self.L["direitos"]}</p>'
                + "".join(f"<p>{t(l)}</p>" for l in linhas) + extra + "</footer>")

    def upsell(self):
        u = self.c.get("upsell")
        if not u or not u.get("ativo", True):
            return ""
        curto = self.c["planos"]["completo"].get("nome_curto", self.ex[4])
        return f"""<div class="upsell-ov" id="upsell-ov" role="dialog" aria-modal="true" aria-labelledby="upsell-h"><div class="upsell-card">
<button class="upsell-x" id="upsell-x" type="button" aria-label="{self.L["fechar"]}">×</button><span class="upsell-tag">{t(u.get("tag", self.L["oferta_unica"]))}</span>
<h3 id="upsell-h">{t(u.get("titulo", self.L["upsell_tit"].format(c=curto)))}</h3>
<p>{t(u["texto"])}</p><div class="upsell-price"><span class="old">De {t(u["de"])}</span><span class="new">{t(u["por"])}</span></div>
<a class="upsell-yes" id="upsell-yes" data-checkout href="{a(u.get("link") or "#premium")}">{t(u.get("cta", self.L["upsell_cta"].format(c=curto, p=u["por"])))} →</a>
<a class="upsell-no" id="upsell-no" href="#planos">{t(u.get("recusa", self.L["upsell_nao"]))}</a></div></div>"""

    def popup(self):
        if not self.c.get("vendas_reais"):
            return ""
        return ('<div class="popup" id="popup" role="status" aria-live="polite"><div class="popup-txt">'
                '<div class="popup-t" id="popup-t"></div><div class="popup-m" id="popup-m"></div></div>'
                '<button class="popup-x" id="popup-x" type="button" aria-label="' + self.L["fechar"] + '">×</button></div>')

    def rastreio(self):
        r = self.c.get("rastreio") or {}
        out = []
        if r.get("meta_pixel_id"):
            pid = a(r["meta_pixel_id"])
            out.append("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};"
                       "if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
                       "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
                       # InitiateCheckout sai do script da página, no clique que leva mesmo ao checkout (com espera pro iPhone)
                       f"fbq('init','{pid}');fbq('track','PageView');fbq('track','ViewContent');</script>")
            out.append(f'<noscript><img height="1" width="1" style="display:none" alt="" src="https://www.facebook.com/tr?id={pid}&ev=PageView&noscript=1"></noscript>')
        if r.get("utmify_pixel_id"):
            out.append(f'<script>window.pixelId="{a(r["utmify_pixel_id"])}";var a=document.createElement("script");'
                       'a.setAttribute("async","");a.setAttribute("defer","");a.setAttribute("src","https://cdn.utmify.com.br/scripts/pixel/pixel.js");'
                       'document.head.appendChild(a);</script>')
            out.append('<script src="https://cdn.utmify.com.br/scripts/utms/latest.js" data-utmify-prevent-xcod-sck data-utmify-prevent-subids async defer></script>')
        if r.get("head_extra"):
            out.append(r["head_extra"])
        return "\n".join(out)

    def fontes(self):
        V = self.V
        pares = {(V["fonte_titulo"], int(V["peso_titulo"])), (V["fonte_corpo"], 400), (V["fonte_corpo"], 700)}
        # peso 800 do corpo pros botões, se existir
        if 800 in FONTES[V["fonte_corpo"]][2]:
            pares.add((V["fonte_corpo"], 800))
        faces = []
        for chave, peso in sorted(pares):
            fam, _, pesos = FONTES[chave]
            if peso not in pesos:
                peso = min(pesos, key=lambda p: abs(p - peso))
            with open(os.path.join(AQUI, "..", "assets", "fonts", f"{chave}-{peso}.woff2"), "rb") as fh:
                b64 = base64.b64encode(fh.read()).decode()
            faces.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{peso};font-display:swap;src:url(data:font/woff2;base64,{b64}) format("woff2")}}')
        return "\n".join(faces)

    def render(self):
        c, V = self.c, self.V
        pal = V["paleta"]
        cores = c.get("cores")
        if cores:
            P = derivar(cores["principal"], cores["destaque"], cores.get("fundo_escuro"))
            pal = "sob-medida"
        else:
            P = dict(PALETAS[pal]) if isinstance(pal, str) else dict(PALETAS[pal.get("base", "jade")], **pal)
        P.update(c.get("paleta_ajustes") or {})
        ft, fb = FONTES[V["fonte_titulo"]], FONTES[V["fonte_corpo"]]
        r = int(V["cantos"])
        condensada = V["fonte_titulo"] in ("anton", "bebas-neue", "barlow-condensed")
        vars_ = {
            "--ac": P["ac"], "--ac-deep": P["ac_deep"], "--ac-rgb": rgb(P["ac"]), "--hl": P["hl"], "--hl-rgb": rgb(P["hl"]),
            "--dark": P["dark"], "--navy": P["navy"], "--beige": P["beige"], "--cream": P["cream"],
            "--ink": P["ink"], "--ink-soft": P["ink_soft"], "--ink-muted": P["ink_muted"], "--line": P["line"],
            "--hero-top": P["hero_top"], "--hero-mid": P["hero_mid"], "--card-dark": P["card_dark"], "--card-line": P["card_line"],
            "--btn-from": P["btn_from"], "--btn-to": P["btn_to"], "--btn-text": P["btn_text"], "--btn-rgb": rgb(P["btn_to"]),
            "--topbar-bg": P["topbar_bg"], "--topbar-text": P["topbar_text"], "--glow": P["glow"],
            "--pill-text": P.get("pill_text", "#fff" if V["tema"] == "claro" and pal not in ("amarelo", "dourado") else P["dark"]),
            "--f-t": f'"{ft[0]}",{ft[1]}', "--f-b": f'"{fb[0]}",{fb[1]}', "--t-w": V["peso_titulo"],
            "--tt": "uppercase" if V["caixa_alta"] else "none", "--t-ls": V["espaco_letras"], "--t-lh": V["altura_linha"],
            "--h1-s": V["escala_h1"], "--h2-s": 1.15 if condensada else 1, "--fch-s": 1.15 if condensada else 1,
            "--mk-s": 1.2 if condensada else (0.9 if not V["caixa_alta"] else 1),
            "--r": f"{r}px", "--r-s": f"{r}px", "--r-btn": f'{int(V["cantos_botao"])}px', "--r-pill": "999px" if r >= 10 else "4px",
        }
        css = CSS.replace("__VARS__", ";".join(f"{k}:{v}" for k, v in vars_.items())).replace("__FONTFACE__", self.fontes())
        ordem = c.get("ordem") or ["topbar", "hero", "entrega", "dores", "previas", "metodo", "incluido", "publico",
                                   "compativel", "conta", "ganhos", "bonus", "depoimentos", "planos", "garantia", "autor",
                                   "faq", "final", "rodape"]
        # duas seções claras iguais em sequência viram claro/branco alternado (o hero e a entrega podem colar)
        ant = None
        for nome in ordem:
            if nome in ("topbar", "rodape") or not (c.get(nome) or nome in ("hero", "incluido", "planos", "garantia", "final")):
                continue
            tom = self.tons.get(nome)
            if nome != "entrega" and tom == ant and tom in ("light", "white") and nome not in (c.get("tons") or {}):
                tom = "white" if tom == "light" else "light"
                self.tons[nome] = tom
            ant = tom
        corpo = "\n".join(getattr(self, s)() for s in ordem) + self.upsell() + self.popup()
        vendas = json.dumps([[v[0], v[1]] for v in (c.get("vendas_reais") or [])], ensure_ascii=False)
        meta = c.get("meta", {})
        titulo = meta.get("titulo", c["produto"])
        desc = meta.get("descricao", "")
        return f"""<!DOCTYPE html>
<html lang="{self.L['lang']}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{a(titulo)}</title><meta name="description" content="{a(desc)}"><meta name="theme-color" content="{P["dark"]}">
<meta property="og:title" content="{a(meta.get("og_titulo", titulo))}"><meta property="og:description" content="{a(meta.get("og_descricao", desc))}">
<meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
{f'<meta property="og:image" content="{a(meta["og_imagem"])}">' if meta.get("og_imagem") else ""}
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='{P["ac"].replace("#", "%23")}'/%3E%3C/svg%3E">
__PRELOAD__{self.rastreio()}
<style>{css}</style></head><body>
__SPRITE__
{corpo}
<script>{JS.replace("__SALES__", vendas)}</script>
</body></html>"""


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as fh:
        cfg = json.load(fh)
    saida = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), cfg.get("slug", "pagina"))
    os.makedirs(saida, exist_ok=True)
    pg = Pagina(cfg, saida, os.path.dirname(os.path.abspath(sys.argv[1])))
    out = pg.render().replace("__SPRITE__", sprite(pg.usados), 1)
    hs = getattr(pg, "hero_src", None)
    pre = f'<link rel="preload" as="image" href="{a(hs)}" fetchpriority="high">\n' if hs and not hs.startswith("http") else ""
    out = out.replace("__PRELOAD__", pre, 1)
    caminho = os.path.join(saida, "index.html")
    with open(caminho, "w", encoding="utf-8") as fh:
        fh.write(out)
    for r in pg.relatorio:
        print("  imagem:", r)
    print(caminho, f"{len(out) / 1024:.0f} KB", "| estilo:", cfg.get("visual", {}).get("estilo") or cfg.get("estilo") or "netlify",
          "| tema:", pg.V["tema"], "| hero:", pg.V["hero"], "| paleta:", "sob medida " + json.dumps(cfg["cores"]) if cfg.get("cores") else pg.V["paleta"])


if __name__ == "__main__":
    main()
