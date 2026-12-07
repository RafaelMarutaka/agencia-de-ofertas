#!/usr/bin/env python3
"""Confere a página no navegador (Chromium via Playwright): prints de celular (390px) e desktop (1280px),
erros de console, rolagem lateral e o destino de CADA botão de plano (Básico, pop-up do Básico, Completo).

Uso:
  python3 conferir.py caminho/index.html [pasta_prints] [--permitir-sem-link]

Sai com código 1 se houver erro de console, rolagem lateral, botão sem link de checkout
(a não ser com --permitir-sem-link, útil antes do cadastro) ou se o pop-up do Básico não abrir.
"""
import os
import sys
from playwright.sync_api import sync_playwright

args = [x for x in sys.argv[1:] if not x.startswith("--")]
permitir_sem_link = "--permitir-sem-link" in sys.argv
pagina = os.path.abspath(args[0])
saida = args[1] if len(args) > 1 else os.path.join(os.path.dirname(pagina), "prints")
os.makedirs(saida, exist_ok=True)
problemas, avisos = [], []


def destino_ao_clicar(pg, seletor):
    """Clica e devolve a URL externa pra onde a página tentou ir (a requisição é interceptada, nada é aberto de verdade)."""
    alvo = {}

    def rota(route):
        if route.request.is_navigation_request() and not route.request.url.startswith("file://"):
            alvo["url"] = route.request.url
            return route.fulfill(status=200, content_type="text/html", body="<p>checkout interceptado</p>")
        return route.continue_()

    pg.route("**/*", rota)
    try:
        pg.click(seletor, timeout=3000)
        pg.wait_for_timeout(700)
    finally:
        pg.unroute("**/*")
    return alvo.get("url") or pg.url


with sync_playwright() as p:
    b = p.chromium.launch()
    for nome, vp in (("celular", {"width": 390, "height": 844}), ("desktop", {"width": 1280, "height": 900})):
        pg = b.new_page(viewport=vp, device_scale_factor=1)
        erros = []
        pg.on("console", lambda m: m.type == "error" and erros.append(m.text))
        pg.on("pageerror", lambda e: erros.append(str(e)))
        # scripts de rastreio respondem vazio no teste (nada sai pra Meta/Utmify, e não vira erro de console)
        pg.route("**/*", lambda r: r.fulfill(status=200, content_type="application/javascript", body="")
                 if r.request.url.startswith(("https://connect.facebook.net", "https://www.facebook.com/tr", "https://cdn.utmify")) else r.continue_())
        pg.goto("file://" + pagina + "?utm_source=teste&utm_campaign=conferir")
        pg.unroute("**/*")
        pg.evaluate("""async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)}""")
        pg.wait_for_timeout(900)
        larg = pg.evaluate("document.documentElement.scrollWidth")
        pg.screenshot(path=os.path.join(saida, f"{nome}.png"), full_page=True)
        print(f"{nome}: altura {pg.evaluate('document.body.scrollHeight')}px, largura {larg}px (viewport {vp['width']})",
              "| ERROS:" if erros else "| sem erros de console", *erros)
        if erros:
            problemas.append(f"{nome}: {len(erros)} erro(s) de console")
        if larg > vp["width"] + 1:
            problemas.append(f"{nome}: rolagem lateral ({larg}px numa tela de {vp['width']}px)")

        pixel = pg.evaluate("window.fbq && window.fbq.queue ? window.fbq.queue.map(function(x){return x[1]}) : null")
        if pixel is not None:
            print(f"  pixel da Meta: {', '.join(map(str, pixel))}")
        # botões de checkout
        completo = pg.get_attribute(".plan:not(.basic) a[data-checkout]", "href") if pg.query_selector(".plan:not(.basic) a[data-checkout]") else None
        upsell_yes = pg.get_attribute("#upsell-yes", "href") if pg.query_selector("#upsell-yes") else None
        botoes = {"Completo": completo}
        if pg.query_selector(".basic .cta"):
            pg.click(".basic .cta")
            pg.wait_for_timeout(400)
            aberto = pg.evaluate("!!document.querySelector('#upsell-ov.show')")
            if nome == "celular":
                pg.screenshot(path=os.path.join(saida, "upsell.png"))
            if pg.query_selector("#upsell-ov"):
                if not aberto:
                    problemas.append(f"{nome}: o pop-up do Básico não abriu")
                botoes["Pop-up do Básico (aceitar o Completo com desconto)"] = upsell_yes
                botoes["Básico (recusar o pop-up)"] = destino_ao_clicar(pg, "#upsell-no")
            else:
                botoes["Básico"] = pg.get_attribute(".basic .cta", "href")
        for rot, url in botoes.items():
            externo = bool(url) and url.startswith("http")
            print(f"  botão {rot}: {url if externo else 'SEM LINK DE CHECKOUT (' + str(url) + ')'}")
            if externo and "utm_source=teste" not in url:
                avisos.append(f"{nome}: {rot} não repassa as UTMs da página")
            if not externo:
                (avisos if permitir_sem_link else problemas).append(f"{nome}: botão {rot} sem link de checkout")
        pg.close()
    b.close()

print("prints em", saida)
for a in dict.fromkeys(avisos):
    print("AVISO:", a)
for x in dict.fromkeys(problemas):
    print("PROBLEMA:", x)
sys.exit(1 if problemas else 0)
