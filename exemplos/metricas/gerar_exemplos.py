#!/usr/bin/env python3
"""Gera os arquivos FICTÍCIOS de exemplo das métricas (formatos reais de exportação, números inventados).

Nada aqui é dado de conta real: ids começam com 9000/1200/1300/2380, compradores são c001.., valores são inventados.
Duas coletas simulam a vida real: 10/11 (dias 03 a 09) e 23/11 (dias 03 a 22, reconsultando a semana 1, com OXXO
confirmado depois, um reembolso e conversões atrasadas da Meta).

  python exemplos/metricas/gerar_exemplos.py      # regrava os arquivos desta pasta
"""
import csv
import json
import random
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
random.seed(7)
C1, C2 = "2026-11-10T12:00:00+00:00", "2026-11-23T12:00:00+00:00"


def dias(de, ate):
    d, f = date.fromisoformat(de), date.fromisoformat(ate)
    while d <= f:
        yield d.isoformat()
        d += timedelta(days=1)


def acoes(**kw):
    return [{"action_type": k, "value": str(v)} for k, v in kw.items() if v]


def video(imp, gancho, thru, ret):
    plays = round(imp * gancho * 1.25)
    v3 = round(imp * gancho)
    return {"video_play_actions": [{"action_type": "video_view", "value": str(plays)}],
            "video_thruplay_watched_actions": [{"action_type": "video_view", "value": str(round(imp * thru))}],
            **{f"video_p{p}_watched_actions": [{"action_type": "video_view", "value": str(round(plays * r))}]
               for p, r in zip((25, 50, 75, 95, 100), ret)},
            "video_avg_time_watched_actions": [{"action_type": "video_view", "value": "6"}]}, v3


def linha(conta, camp, conj, ad, d, gasto, imp, cliques, extra_actions, vid=None, receita=None):
    r = {"account_id": conta["id"][4:], "account_name": conta["name"], "account_currency": conta["currency"],
         "campaign_id": camp[0], "campaign_name": camp[1], "adset_id": conj[0], "adset_name": conj[1],
         "ad_id": ad[0], "ad_name": ad[1], "date_start": d, "date_stop": d, "spend": f"{gasto:.2f}",
         "impressions": str(imp), "reach": str(round(imp * 0.82)), "clicks": str(round(cliques * 1.6)),
         "inline_link_clicks": str(cliques)}
    v3 = 0
    if vid:
        vv, v3 = video(imp, *vid)
        r.update(vv)
    a = acoes(**extra_actions, video_view=v3)
    if a:
        r["actions"] = a
    if receita:
        r["action_values"] = [{"action_type": "offsite_conversion.fb_pixel_purchase", "value": f"{receita:.2f}"}]
    return r


# ------------------------------------------------------------------ X1 México (EXEMPLO)
MX = {"id": "act_900000000000001", "name": "Conta MX 01 (exemplo)", "currency": "MXN", "timezone_name": "America/Mexico_City"}
CMX = ("238000000000001", "[NACIMIENTO-EX] [MX] [X1]")
SMX = ("238100000000001", "MX 25-55 aberto")
A1 = ("120000000000001", "A1-G1 | gancho ver por dentro")
A2 = ("120000000000002", "A2-G1 | nacimiento pronto")
A3 = ("120000000000003", "A3-DIN | dinamico 2 videos")
A4 = ("120000000000004", "A4-IMG | foto do kit")


def meta_mx(ate, revisada):
    out = []
    for d in dias("2026-11-03", ate):
        i = (date.fromisoformat(d) - date(2026, 11, 3)).days
        if d <= "2026-11-09" or d >= "2026-11-16":  # A1 pausado de 10 a 15 (decisão A-0005), volta dia 16
            conv = 21 + (i % 3) + (1 if revisada and d in ("2026-11-08", "2026-11-09") else 0)
            out.append(linha(MX, CMX, SMX, A1, d, 42.86, 1100 + 13 * (i % 4), 30 + (i % 3),
                             {"onsite_conversion.messaging_conversation_started_7d": conv}, (0.42, 0.11, (.62, .41, .28, .17, .14))))
        cpm = 39 if d < "2026-11-14" else 55  # A2: CPM sobe a partir de 14/11 com CTR estável
        imp = round(42.86 / cpm * 1000)
        out.append(linha(MX, CMX, SMX, A2, d, 42.86, imp, round(imp * 0.020),
                         {"onsite_conversion.messaging_conversation_started_7d": round(imp * 0.0098)},
                         (0.31, 0.09, (.58, .37, .25, .15, .12))))
        if d >= "2026-11-16":
            out.append(linha(MX, CMX, SMX, A3, d, 30.0, 900, 20, {"onsite_conversion.messaging_conversation_started_7d": 12},
                             (0.36, 0.10, (.6, .4, .27, .16, .13))))
        if d <= "2026-11-06":
            out.append(linha(MX, CMX, SMX, A4, d, 15.0, 500, 4, {"onsite_conversion.messaging_conversation_started_7d": 2}))
    return out


ANUNCIOS_MX = [
    {"id": A1[0], "creative": {"id": "880000000000001", "object_type": "VIDEO", "video_id": "7001"}},
    {"id": A2[0], "creative": {"id": "880000000000002", "object_type": "VIDEO", "video_id": "7002"}},
    {"id": A3[0], "creative": {"id": "880000000000003", "object_type": "VIDEO",
                               "asset_feed_spec": {"videos": [{"video_id": "7001"}, {"video_id": "7002"}]}}},
    {"id": A4[0], "creative": {"id": "880000000000004", "object_type": "PHOTO", "image_hash": "img-mx-kit"}},
]


def vendas_mx(revisada):
    v, n = [], 0

    def venda(d, ad, valor, metodo="spei", status="aprovada", comprador=None, hora="15:10"):
        nonlocal n
        n += 1
        v.append({"pedido": f"MX-{n:04d}", "quando": f"{d}T{hora}:00-06:00", "status": status, "metodo": metodo,
                  "valor": valor, "taxa": round(valor * 0.035, 2) if metodo == "spei" else round(valor * 0.035 + 10, 2),
                  "reembolso": "", "moeda": "MXN", "anuncio_id": ad, "vinculo": "leona" if ad else "desconhecido",
                  "comprador": comprador or f"c{n:03d}", "item": "principal", "plano": {100: "base", 150: "reyes", 200: "completo"}[valor]})
    # A1 semana 1: 4 SPEI na hora + 3 OXXO que só aparecem como pagos depois (erro A-0006: OXXO não marcado)
    for d, val in (("2026-11-04", 100), ("2026-11-05", 150), ("2026-11-06", 100), ("2026-11-08", 200)):
        venda(d, A1[0], val)
    for d in ("2026-11-05", "2026-11-07", "2026-11-08"):
        venda(d, A1[0], 150, "oxxo", "aprovada" if revisada else "pendente")
    # A2 semana 1: 9 (um reembolsado depois)
    for k, d in enumerate(dias("2026-11-03", "2026-11-09")):
        venda(d, A2[0], 100 if k % 2 else 150)
        if k in (1, 4):
            venda(d, A2[0], 100, hora="19:40")
    if revisada:
        v[8]["status"], v[8]["reembolso"] = "reembolsada", v[8]["valor"]
        # A2 semana 2 e 3: cai junto com o CPM subindo
        for k, d in enumerate(dias("2026-11-10", "2026-11-22")):
            if k % 2 == 0 or d < "2026-11-14":
                venda(d, A2[0], 100)
        for d in list(dias("2026-11-16", "2026-11-22")) + ["2026-11-17", "2026-11-19", "2026-11-20", "2026-11-21", "2026-11-22"]:
            venda(d, A1[0], 100 if d[-1] in "13579" else 150, hora="11:05" if len(v) % 2 else "18:30")
        for d in ("2026-11-17", "2026-11-19", "2026-11-20", "2026-11-22"):
            venda(d, A3[0], 100)
        venda("2026-11-12", None, 150)
        venda("2026-11-19", None, 100)
        venda("2026-11-21", A1[0], 100, "oxxo", "pendente")  # dentro da janela de confirmação
    return v


def leona_mx(ate):
    out = []
    for r in meta_mx(ate, ate > "2026-11-10"):
        conv = next(int(a["value"]) for a in r["actions"] if a["action_type"].startswith("onsite_conversion"))
        out.append({"data": r["date_start"], "anuncio_id": r["ad_id"], "conversas": conv + (1 if conv > 15 else 0)})
    return out


# ------------------------------------------------------------------ Direct Brasil (EXEMPLO)
BR = {"id": "act_900000000000002", "name": "Conta BR 02 (exemplo)", "currency": "BRL", "timezone_name": "America/Sao_Paulo"}
CT = ("238000000000002", "[GUIA-EX] [BR] [TSL]")
CV = ("238000000000003", "[GUIA-EX] [BR] [VSL]")
ST = ("238100000000002", "BR aberto TSL")
SV = ("238100000000003", "BR aberto VSL")
B1 = ("130000000000001", "A1-G1 | TSL | folheando")
B2 = ("130000000000002", "A2-G1 | TSL | imagem capa")
B3 = ("130000000000003", "A1-G1 | VSL | folheando")
B4 = ("130000000000004", "A3-G1 | VSL | video do Mexico sem fala")
B5 = ("130000000000005", "A4-G1 | TSL | teste curto")

COMPRAS_B1 = [1, 2, 1, 0, 0, 0, 2, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2]  # 06 a 08: Premium abria o Básico (A-0011)
COMPRAS_B3 = [1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 0, 1, 1, 0, 2, 2, 2, 2, 2, 2]  # VSL v2 (demonstração em 0:20) a partir de 16/11


def meta_br(ate, revisada):
    out = []
    for i, d in enumerate(dias("2026-11-03", ate)):
        c1 = COMPRAS_B1[i]
        out.append(linha(BR, CT, ST, B1, d, 10.0, 2300, 55, {"landing_page_view": 43, "offsite_conversion.fb_pixel_initiate_checkout": 6,
                                                             "offsite_conversion.fb_pixel_purchase": max(c1 - (1 if i % 4 == 0 else 0), 0)
                                                             + (1 if revisada and d == "2026-11-09" else 0)},
                         (0.28, 0.08, (.55, .35, .22, .12, .1)), receita=c1 * 12.0))
        if d <= "2026-11-09":
            out.append(linha(BR, CT, ST, B2, d, 10.0, 2500, 21, {"landing_page_view": 14, "offsite_conversion.fb_pixel_initiate_checkout": 2,
                                                                 "offsite_conversion.fb_pixel_purchase": 1 if i in (1, 4) else 0}))
        cpm = 4.3 if d < "2026-11-12" else 6.2  # A1→VSL: CPM sobe em 12/11 com CTR estável
        imp = round(10.0 / cpm * 1000)
        out.append(linha(BR, CV, SV, B3, d, 10.0, imp, round(imp * 0.024),
                         {"landing_page_view": round(imp * 0.024 * 0.78), "offsite_conversion.fb_pixel_initiate_checkout": 4,
                          "offsite_conversion.fb_pixel_purchase": COMPRAS_B3[i]}, (0.28, 0.08, (.55, .35, .22, .12, .1))))
        if d >= "2026-11-16":
            out.append(linha(BR, CV, SV, B4, d, 8.0, 1900, 38, {"landing_page_view": 30, "offsite_conversion.fb_pixel_initiate_checkout": 3,
                                                                "offsite_conversion.fb_pixel_purchase": 1 if i % 2 else 0},
                             (0.40, 0.12, (.62, .41, .28, .17, .14))))
        if d in ("2026-11-20", "2026-11-21"):
            out.append(linha(BR, CT, ST, B5, d, 3.0, 600, 12, {"landing_page_view": 9, "offsite_conversion.fb_pixel_initiate_checkout": 1,
                                                                "offsite_conversion.fb_pixel_purchase": 1 if d == "2026-11-21" else 0},
                             (0.25, 0.07, (.5, .3, .2, .1, .08))))
    return out


ANUNCIOS_BR = [
    {"id": B1[0], "creative": {"id": "890000000000001", "object_type": "VIDEO", "video_id": "7003"}},
    {"id": B2[0], "creative": {"id": "890000000000002", "object_type": "PHOTO", "image_hash": "img-br-capa"}},
    {"id": B3[0], "creative": {"id": "890000000000003", "object_type": "VIDEO", "video_id": "7003"}},
    {"id": B4[0], "creative": {"id": "890000000000004", "object_type": "VIDEO", "video_id": "7101"}},
    {"id": B5[0], "creative": {"id": "890000000000005", "object_type": "VIDEO", "video_id": "7004"}},
]


def vendas_br(revisada):
    v, n = [], 0
    ate = "2026-11-22" if revisada else "2026-11-09"

    def venda(d, ad, plano, comprador=None, item="principal", status="aprovada", pedido=None):
        nonlocal n
        n += 1
        valor = {"basico": 10.0, "premium": 17.0, "bump": 5.0}[plano]
        v.append({"pedido": pedido or f"BR-{n:04d}", "quando": f"{d}T14:20:00-03:00", "status": status, "metodo": "pix", "valor": valor,
                  "taxa": round(0.99 + valor * 0.0499, 2), "reembolso": "", "moeda": "BRL", "anuncio_id": ad,
                  "vinculo": "utm" if ad else "desconhecido", "comprador": comprador or f"b{n:03d}", "item": item, "plano": plano})
    for i, d in enumerate(dias("2026-11-03", ate)):
        for k in range(COMPRAS_B1[i]):
            # nos dias do erro ninguém consegue comprar o Premium; nos outros, metade é Premium
            venda(d, B1[0], "premium" if k == 0 and i % 2 == 0 else "basico")
            if k == 1:
                venda(d, B1[0], "bump", comprador=v[-1]["comprador"], item="bump")
        for k in range(COMPRAS_B3[i]):
            venda(d, B3[0], "basico" if k else "premium")
        if d <= "2026-11-09" and i in (1, 4):
            venda(d, B2[0], "basico")
        if d >= "2026-11-16" and i % 2:
            venda(d, B4[0], "basico")
        if d == "2026-11-21":
            venda(d, B5[0], "basico")
    venda("2026-11-05", None, "basico", pedido="BR-SEMUTM-1")
    if revisada:
        venda("2026-11-18", None, "premium", pedido="BR-SEMUTM-2")
        v[0]["status"], v[0]["reembolso"] = "reembolsada", v[0]["valor"]
    return v


def player_br(ate):
    out = []
    for r in meta_br(ate, True):
        if r["campaign_id"] != CV[0]:
            continue
        lp = next(int(a["value"]) for a in r["actions"] if a["action_type"] == "landing_page_view")
        v2 = r["date_start"] >= "2026-11-16"
        plays = round(lp * 0.45)
        alc = {"20": round(plays * (0.86 if v2 else 0.80)), "95": round(plays * (0.70 if v2 else 0.26))}
        out.append({"data": r["date_start"], "video": "vsl-principal-v2" if v2 else "vsl-principal-v1", "anuncio_id": r["ad_id"],
                    "pagina": "vsl", "visitas": lp, "carregou": round(lp * 0.95), "plays": plays, "alcance": alc,
                    "compras_com_play": None, "compras_sem_play": 1 if r["date_start"] in ("2026-11-05", "2026-11-18") else 0})
    return out


CSV_CAB = ["Início dos relatórios", "Término dos relatórios", "Nome da conta", "Identificação da conta", "Nome da campanha",
           "Identificação da campanha", "Nome do conjunto de anúncios", "Identificação do conjunto de anúncios", "Nome do anúncio",
           "Identificação do anúncio", "Valor usado (BRL)", "Impressões", "Alcance", "Frequência", "Cliques no link",
           "CTR (taxa de cliques no link)", "Cliques (todos)", "Reproduções do vídeo", "Reproduções de 3 segundos do vídeo", "ThruPlays",
           "Reproduções do vídeo até 25%", "Reproduções do vídeo até 50%", "Reproduções do vídeo até 75%", "Reproduções do vídeo até 95%",
           "Reproduções do vídeo até 100%", "Tempo médio de reprodução do vídeo", "Conversas por mensagem iniciadas",
           "Visualizações da página de destino", "Finalizações de compra iniciadas", "Compras", "Valor de conversão de compras"]


def para_csv(rows):
    def ac(r, t):
        for a in r.get("actions", []):
            if a["action_type"] == t:
                return a["value"]
        return ""

    def vd(r, c):
        return r[c][0]["value"] if c in r else ""
    out = []
    for r in rows:
        imp, cl = int(r["impressions"]), int(r["inline_link_clicks"])
        out.append([r["date_start"], r["date_stop"], r["account_name"], r["account_id"], r["campaign_name"], r["campaign_id"],
                    r["adset_name"], r["adset_id"], r["ad_name"], r["ad_id"], r["spend"], r["impressions"], r["reach"],
                    f"{imp / int(r['reach']):.6f}", r["inline_link_clicks"], f"{cl / imp * 100:.6f}", r["clicks"],
                    vd(r, "video_play_actions"), ac(r, "video_view"), vd(r, "video_thruplay_watched_actions"),
                    *[vd(r, f"video_p{p}_watched_actions") for p in (25, 50, 75, 95, 100)], vd(r, "video_avg_time_watched_actions"),
                    ac(r, "onsite_conversion.messaging_conversation_started_7d"), ac(r, "landing_page_view"),
                    ac(r, "offsite_conversion.fb_pixel_initiate_checkout"), ac(r, "offsite_conversion.fb_pixel_purchase"),
                    r["action_values"][0]["value"] if r.get("action_values") else ""])
    return out


def escrever_csv(arq, cab, linhas):
    arq.parent.mkdir(parents=True, exist_ok=True)
    with arq.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def escrever_json(arq, obj):
    arq.parent.mkdir(parents=True, exist_ok=True)
    arq.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    # coleta 1 (10/11): API da Meta; coleta 2 (23/11): API no México e CSV exportado do Gerenciador no Brasil
    escrever_json(AQUI / "entrada/meta/2026-11-10_mx.json", {"coletado_em": C1, "conta": MX, "insights": meta_mx("2026-11-09", False),
                                                            "anuncios": ANUNCIOS_MX})
    escrever_json(AQUI / "entrada/meta/2026-11-23_mx.json", {"coletado_em": C2, "conta": MX, "insights": meta_mx("2026-11-22", True),
                                                            "anuncios": ANUNCIOS_MX,
                                                            "periodos": [{"de": "2026-11-03", "ate": "2026-11-22", "nivel": "anuncio",
                                                                          "id": A2[0], "reach": 9100, "impressions": 18640}]})
    escrever_json(AQUI / "entrada/meta/2026-11-10_br.json", {"coletado_em": C1, "conta": BR, "insights": meta_br("2026-11-09", False),
                                                            "anuncios": ANUNCIOS_BR})
    escrever_csv(AQUI / "entrada/meta/2026-11-23_br.csv", CSV_CAB, para_csv(meta_br("2026-11-22", True)))
    for nome, rows in (("2026-11-10_mx", leona_mx("2026-11-09")), ("2026-11-23_mx", leona_mx("2026-11-22"))):
        escrever_csv(AQUI / f"entrada/leona/{nome}.csv", ["data", "anuncio_id", "conversas"],
                     [[r["data"], r["anuncio_id"], r["conversas"]] for r in rows])
    cab = ["pedido", "quando", "status", "metodo", "valor", "taxa", "reembolso", "moeda", "anuncio_id", "vinculo", "comprador", "item", "plano"]
    for nome, rows in (("2026-11-10_mx", vendas_mx(False)), ("2026-11-23_mx", vendas_mx(True)),
                       ("2026-11-10_br", vendas_br(False)), ("2026-11-23_br", vendas_br(True))):
        escrever_csv(AQUI / f"entrada/checkout/{nome}.csv", cab, [[r.get(c) if r.get(c) is not None else "" for c in cab] for r in rows])
    escrever_json(AQUI / "entrada/player/2026-11-23_br.json", {"coletado_em": C2, "linhas": player_br("2026-11-22")})
    # peças: arquivos de mentira (marcadores), só pra ter um hash por versão de arquivo
    for nome in ("mx-a1-ver-por-dentro.mp4", "mx-a2-nacimiento-pronto.mp4", "mx-a4-foto-kit.jpg", "br-a1-folheando.mp4",
                 "br-a2-capa.jpg", "br-a4-teste-curto.mp4"):
        p = AQUI / "pecas" / nome
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"ARQUIVO DE EXEMPLO (marcador, não é vídeo): {nome}\n", encoding="utf-8")
    print("exemplos gerados em", AQUI)


if __name__ == "__main__":
    main()
