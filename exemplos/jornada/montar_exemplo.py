#!/usr/bin/env python3
"""Monta uma oferta FICTÍCIA pra demonstrar a linguagem do público e a jornada do comprador (nada aqui é dado real).

    python exemplos/jornada/montar_exemplo.py <pasta>     # cria <pasta>/ofertas/... e mostra os comandos

Situação: concepção #3 escolhida (com Básico, Completo e os 3 bônus do Completo), GPS salvo com a linguagem do
público antes e depois da compra, ficha aprovada com um order bump que repete um bônus do Completo e o upsell em
aberto. Existe uma oferta irmã ("versão grande para a porta").
"""
import contextlib
import io
import json
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "ferramentas"))
import oferta  # noqa: E402

OID, IRMA = "exemplo-jornada-mx", "exemplo-jornada-puerta-mx"  # numa pasta à parte (nunca em ofertas/ do repositório)

ESCOLHIDA = """# Modelagem escolhida (EXEMPLO FICTÍCIO)

## 3. 🟡 Nacimiento de fieltro, una figura por noche
Muda o resultado (montar o nacimiento inteiro até o dia 24) e preserva o molde em tamanho real.
- **Título:** Nacimiento de fieltro, una figura por noche
- **Público:** mulher no México que quer montar o nacimiento da casa à mão
- **Plano Básico**: MX$100. 30 moldes a tamaño real con guía de armado (todo lo necesario para armar las 30 figuras).
- **Plano Completo**: MX$200. El Básico y tres bonos.

### Bônus do Completo
1. Lista de compras de fieltro · antes de ir a la mercería · saber cuántas hojas de cada color comprar
2. Calendario de una figura por noche · en diciembre · terminar las 30 figuras antes del 24
3. Plantilla del establo · al final · montar el escenario del nacimiento
"""

FICHA_ESCADA = """
## Escada
- Order bump: Lista de compras de fieltro
- Upsell: a definir
- Downsell: a definir
"""


def _linha(**k):
    base = {"pais": "MX", "fonte": "avaliacao", "data": "2026-12-01", "tipo": "expressao"}
    base.update(k)
    return json.dumps(base, ensure_ascii=False)


LINGUAGEM = [
    _linha(trecho="me quedó chueca la figura", significado="a figura saiu torta por adivinhar a medida", fonte="youtube",
           link="https://example.com/video-1#c1", autor="yt-ana", situacao="comentário num tutorial de nacimiento",
           perspectiva="antes_da_compra", tema="problema"),
    _linha(trecho="me quedó chueca la figura", significado="a figura saiu torta por adivinhar a medida", fonte="tiktok",
           link="https://example.com/tt-2#c4", autor="tt-lupita", situacao="comentário num vídeo de figura de fieltro",
           perspectiva="antes_da_compra", tema="problema"),
    _linha(trecho="el molde se me achicó al imprimir", significado="imprimiu e o molde saiu menor que o tamanho real",
           fonte="youtube", link="https://example.com/video-3#c2", autor="yt-mari", situacao="pergunta num tutorial",
           perspectiva="antes_da_compra", tema="problema"),
    _linha(trecho="saqué moldes de YouTube y no traían medidas", significado="já tentou moldes grátis sem medida",
           fonte="youtube", link="https://example.com/video-1#c7", autor="yt-rosa", situacao="comentário num tutorial",
           perspectiva="antes_da_compra", tema="ja_tentou"),
    _linha(trecho="¿y si no sé coser?", significado="medo de não saber costurar", fonte="meta_anuncio",
           link="https://example.com/ad-9#c1", autor="fb-carmen", situacao="comentário num anúncio de molde",
           perspectiva="antes_da_compra", tema="duvida"),
    _linha(trecho="está bien padre", significado="ficou muito bonito (gíria mexicana)", tipo="giria", fonte="tiktok",
           link="https://example.com/tt-2#c9", autor="tt-sofi", situacao="reação a um nacimiento pronto",
           perspectiva="antes_da_compra", tema="resultado_desejado"),
    _linha(trecho="imprimí nomás las figuras que iba a hacer esa semana",
           significado="não imprime tudo de uma vez: só as figuras da semana", link="https://example.com/review-1",
           autor="cliente-07", situacao="avaliação de quem comprou", perspectiva="depois_da_compra", tema="percebeu_ao_usar"),
    _linha(trecho="ahora quiero uno grande para la puerta", significado="depois de terminar quer uma versão grande pra porta",
           link="https://example.com/review-2", autor="cliente-11", situacao="avaliação de quem comprou",
           perspectiva="depois_da_compra", tema="nova_tarefa"),
    _linha(trecho="ahora quiero uno grande para la puerta", significado="depois de terminar quer uma versão grande pra porta",
           fonte="suporte", link="https://example.com/suporte-5", autor="cliente-19", situacao="mensagem ao suporte",
           perspectiva="depois_da_compra", tema="nova_tarefa"),
    _linha(trecho="no entendí en qué orden se pegan las piezas del manto",
           significado="travou na ordem de montagem do manto", fonte="suporte", link="https://example.com/suporte-8",
           autor="cliente-23", situacao="mensagem ao suporte", perspectiva="depois_da_compra", tema="dificuldade"),
]


def cli(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        oferta.main(list(args))
    return buf.getvalue()


def montar(pasta):
    pasta = Path(pasta)
    (pasta / "ofertas").mkdir(parents=True, exist_ok=True)
    if not (pasta / "ofertas" / "_modelo").exists():
        shutil.copytree(RAIZ / "ofertas" / "_modelo", pasta / "ofertas" / "_modelo")
    oferta.RAIZ = pasta
    oferta._registrar_evento = None
    cli("nova", IRMA, "--nome", "Nacimiento grande para la puerta (ejemplo ficticio)", "--entrada", "nicho", "fieltro",
        "--mercado", "MX", "--canal", "direct", "--nao-marcar-atual")
    cli("nova", OID, "--nome", "Nacimiento de fieltro, una figura por noche (ejemplo ficticio)", "--entrada", "nicho",
        "fieltro", "--mercado", "MX", "--canal", "direct", "--nao-marcar-atual")
    p = pasta / "ofertas" / OID
    (p / "03-modelagens").mkdir(exist_ok=True)
    (p / "03-modelagens" / "escolhida.md").write_text(ESCOLHIDA, encoding="utf-8")
    cli("escolha", OID, "modelagem", "3", "--cor", "amarela", "--titulo", "Nacimiento de fieltro, una figura por noche")
    (p / "04-gps").mkdir(exist_ok=True)
    (p / "04-gps" / "coleta.jsonl").write_text(json.dumps({"fonte": "youtube", "link": "https://example.com/video-1#c1",
                                                           "texto": "me quedó chueca la figura", "dores": ["figura torta"],
                                                           "tipo": "relato_publico"}, ensure_ascii=False) + "\n", encoding="utf-8")
    (p / "04-gps" / "linguagem.jsonl").write_text("\n".join(LINGUAGEM) + "\n", encoding="utf-8")
    cli("fase", OID, "gps", "concluida", "--nota", "exemplo fictício")
    ficha = (p / "05-ficha" / "ficha.md").read_text(encoding="utf-8")
    ficha = ficha.replace("\n## Escada\n- Order bump:\n- Upsell:\n- Downsell:\n", FICHA_ESCADA)
    (p / "05-ficha" / "ficha.md").write_text(ficha, encoding="utf-8")
    cli("preco", OID, "--plano", "basico", "--valor", "MX$100", "--nome", "Básico")
    cli("preco", OID, "--plano", "completo", "--valor", "MX$200", "--nome", "Completo")
    cli("aprovar", OID, "ficha")
    return pasta


if __name__ == "__main__":
    destino = Path(sys.argv[1] if len(sys.argv) > 1 else "exemplo-jornada")
    montar(destino)
    print(f"Oferta fictícia em {destino}/ofertas/{OID} (e a irmã {IRMA}).")
    print("A demonstração completa dos cinco comportamentos está em testes/test_jornada.py.")
