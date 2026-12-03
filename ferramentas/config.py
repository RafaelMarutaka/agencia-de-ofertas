#!/usr/bin/env python3
"""Configuração privada da conta (privado/config.json, fora do git) e o que cada etapa precisa dela.

Uso (na raiz do repositório):
  python ferramentas/config.py verificar              # o que está preenchido e o que cada etapa perde sem o resto
  python ferramentas/config.py verificar --etapa x1   # só o que uma etapa precisa (x1, pagina, checkout, montagem, trafego, criativos, mineracao, modelagem, pesquisa)
  python ferramentas/config.py pegar leona.pix_br.chave
  python ferramentas/config.py iniciar                # cria privado/config.json a partir do modelo (não sobrescreve)

Sem privado/config.json a agência continua: as etapas que só precisam do clone rodam normalmente,
e as que dependem de conta mostram exatamente o campo ou conector que falta.
"""
import json
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MODELO = RAIZ / "config" / "privado.exemplo.json"
ARQ = RAIZ / "privado" / "config.json"

# o que cada etapa precisa: campos do config privado e conectores da sessão.
# Não existe etapa de "criar campanha": quem cria é o Rafael, no Gerenciador (a agência só gera o pacote de montagem).
NECESSIDADES = {
    "mineracao": {"campos": [], "conectores": ["Meta Ads (ads_library_search) ou navegador"],
                  "sem_eles": "minerar pelo navegador na Biblioteca de Anúncios pública"},
    "modelagem": {"campos": ["google_drive.pdf_metodo_6_pilares_id"], "conectores": ["Google Drive (opcional)"],
                  "sem_eles": "seguir referencias/arquiteto-de-modelagem.md e o resumo de metodo-6-pilares.md; avisar que o PDF não foi lido"},
    "gps": {"campos": [], "conectores": ["navegador (YouTube, TikTok, lojas de app)", "Meta Ads (Biblioteca)"],
            "sem_eles": "registrar a fonte como inacessível e seguir com as outras"},
    "pagina": {"campos": [], "conectores": [], "sem_eles": "roda só com o clone (Python + Playwright); links de checkout e pixel ficam pendentes"},
    "checkout": {"campos": ["checkout.plataforma_padrao", "checkout.email_suporte"], "conectores": ["Wiapy ou Hotmart"],
                 "sem_eles": "preparar o rascunho do cadastro em 08-checkout/checkout.md e marcar a etapa como bloqueada"},
    "x1": {"campos": ["leona.conta_id", "leona.integracao_openai_id", "leona.pix_br.chave", "leona.pix_br.nome_exibido",
                      "leona.pix_br.nome_completo_no_banco", "leona.templates.principal_br"],
           "conectores": ["Leona"],
           "sem_eles": "escrever 09-x1/mensagens.md e 09-x1/flow.md completos; a montagem na Leona fica bloqueada"},
    "criativos": {"campos": [], "conectores": ["ElevenLabs (voz)", "HyperFrames", "Higgsfield/Google Flow (opcional, pago)"],
                  "sem_eles": "entregar roteiros, cenas e legendas; geração de voz/vídeo bloqueada"},
    "montagem": {"campos": [], "conectores": [],
                 "sem_eles": "roda só com o clone: ferramentas/montagem.py gera 11-campanha/montagem-manual.md pro Rafael montar"},
    "pesquisa": {"campos": ["pesquisa.canal_de_alerta"], "conectores": ["navegador integrado do Claude Desktop (YouTube, X)"],
                 "sem_eles": "sem canal: perguntar uma vez ao Rafael e deixar o alerta no PAINEL.md; sem navegador: registrar pendência e processar o que já está em conhecimento/"},
    "trafego": {"campos": ["meta_ads.contas"], "conectores": ["Meta Ads (só leitura)", "Utmify", "Leona", "Wiapy/Hotmart"],
                "sem_eles": "ler só as fontes acessíveis e marcar a cobertura (null = sem dado)"},
    "metricas": {"campos": ["meta_ads.token", "dados.pasta"], "conectores": ["API da Meta (token de leitura ads_read)",
                                                                              "repositório privado agencia-de-ofertas-dados"],
                 "sem_eles": "sem token: importar a exportação CSV do Gerenciador (entrada/meta/); sem repositório privado: "
                             "os dados ficam só nesta máquina (python ferramentas/dados.py onde)"},
}


def carregar():
    if not ARQ.exists():
        return {}
    return json.loads(ARQ.read_text(encoding="utf-8"))


def pegar(cfg, caminho):
    atual = cfg
    for parte in caminho.split("."):
        if not isinstance(atual, dict) or parte not in atual:
            return None
        atual = atual[parte]
    return atual


def preenchido(valor):
    if valor in (None, "", [], {}):
        return False
    if isinstance(valor, list):
        def item_ok(v):
            if isinstance(v, dict):
                if "id" in v or "voice_id" in v:  # lista de recursos: vale se tiver id
                    return preenchido(v.get("id") or v.get("voice_id"))
                return any(preenchido(x) for k, x in v.items() if not k.startswith("_"))
            return preenchido(v)
        return any(item_ok(v) for v in valor)
    return True


def verificar(etapas=None, cfg=None):
    cfg = carregar() if cfg is None else cfg
    saida = []
    for etapa, nec in NECESSIDADES.items():
        if etapas and etapa not in etapas:
            continue
        faltam = [c for c in nec["campos"] if not preenchido(pegar(cfg, c))]
        saida.append({"etapa": etapa, "faltam_campos": faltam, "conectores": nec["conectores"],
                      "sem_eles": nec["sem_eles"], "pronto_pelo_config": not faltam})
    return saida


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[0]
    if cmd == "iniciar":
        if ARQ.exists():
            print(f"{ARQ.relative_to(RAIZ)} já existe: nada mudou")
            return 0
        ARQ.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(MODELO, ARQ)
        print(f"criado {ARQ.relative_to(RAIZ)} (fora do git). Preencha os campos da sua conta.")
        return 0
    if cmd == "pegar":
        v = pegar(carregar(), argv[1])
        print(json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else ("" if v is None else v))
        return 0 if preenchido(v) else 1
    if cmd == "verificar":
        etapas = [argv[argv.index("--etapa") + 1]] if "--etapa" in argv else None
        if not ARQ.exists():
            print("privado/config.json não existe (conta nova?). Rode: python ferramentas/config.py iniciar")
        for r in verificar(etapas):
            status = "ok" if r["pronto_pelo_config"] else "falta: " + ", ".join(r["faltam_campos"])
            print(f"{r['etapa']:<10} config {status} | conectores: {', '.join(r['conectores']) or 'nenhum'} | sem eles: {r['sem_eles']}")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
