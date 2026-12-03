#!/usr/bin/env python3
"""Monta uma base de métricas de DEMONSTRAÇÃO (dados fictícios) numa pasta separada, com os mesmos comandos do dia a dia.

  python exemplos/metricas/montar_demo.py /tmp/dados-demo
  python ferramentas/metricas.py --dados /tmp/dados-demo status

Ordem: acompanhar as 2 ofertas de exemplo → registrar e ler as peças (agente de criativos) → importar a coleta de 10/11 →
importar a coleta de 23/11 → importar a coleta de 23/11 DE NOVO (prova que não duplica).
"""
import contextlib
import io
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
import metricas  # noqa: E402

E = AQUI / "entrada"
P = AQUI / "pecas"


def rodar(dados, *args, mostrar=True):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        metricas.main(["--dados", str(dados), *map(str, args)])
    if mostrar:
        print("$ metricas.py " + " ".join(map(str, args)) + "\n" + buf.getvalue().rstrip())
    return buf.getvalue()


def montar(destino, mostrar=True):
    destino = Path(destino)
    if destino.exists():
        shutil.rmtree(destino)
    destino.mkdir(parents=True)
    r = lambda *a: rodar(destino, *a, mostrar=mostrar)  # noqa: E731
    r("acompanhar", "_exemplo-x1-mx", "--conta", "act_900000000000001", "--campanha", "238000000000001", "--mercado", "MX",
      "--moeda", "MXN", "--fuso", "America/Mexico_City", "--canal", "x1", "--destino", "x1", "--objetivo", "custo_comprador",
      "--cpa-alvo", "60", "--janela", "7d_click_1d_view", "--dias-reconsulta", "7", "--prazo-confirmacao-dias", "3", "--desde", "2026-11-03")
    r("acompanhar", "_exemplo-direct-br", "--conta", "act_900000000000002", "--campanha", "238000000000002", "--campanha",
      "238000000000003", "--destino-campanha", "238000000000002=tsl", "--destino-campanha", "238000000000003=vsl", "--mercado", "BR",
      "--moeda", "BRL", "--fuso", "America/Sao_Paulo", "--canal", "direct", "--objetivo", "cpa", "--cpa-alvo", "7",
      "--custo-variavel", "0.5", "--janela", "7d_click_1d_view", "--dias-reconsulta", "7", "--prazo-confirmacao-dias", "1",
      "--desde", "2026-11-03")
    # peças: o mesmo arquivo do México rodou também no Brasil (ids de vídeo diferentes por conta)
    r("peca", "registrar", "--arquivo", P / "mx-a1-ver-por-dentro.mp4", "--oferta", "_exemplo-x1-mx", "--versao", "v1",
      "--meta-video-id", "7001", "--meta-video-id", "7101")
    r("peca", "registrar", "--arquivo", P / "mx-a2-nacimiento-pronto.mp4", "--oferta", "_exemplo-x1-mx", "--meta-video-id", "7002")
    r("peca", "registrar", "--arquivo", P / "mx-a4-foto-kit.jpg", "--oferta", "_exemplo-x1-mx", "--image-hash", "img-mx-kit")
    r("peca", "registrar", "--arquivo", P / "br-a1-folheando.mp4", "--oferta", "_exemplo-direct-br", "--meta-video-id", "7003")
    r("peca", "registrar", "--arquivo", P / "br-a2-capa.jpg", "--oferta", "_exemplo-direct-br", "--image-hash", "img-br-capa")
    r("peca", "registrar", "--arquivo", P / "br-a4-teste-curto.mp4", "--oferta", "_exemplo-direct-br", "--meta-video-id", "7004")
    ids = {l.split(":")[0] for l in rodar(destino, "peca", "ver", mostrar=False).splitlines() if l.startswith("P-")}
    pecas = {}
    for l in rodar(destino, "peca", "ver", mostrar=False).splitlines():
        pid, _, arq = (x.strip() for x in l.split("·")[:3])
        pecas[Path(arq).name] = pid
    r("peca", "ler", pecas["mx-a1-ver-por-dentro.mp4"], "--primeiro-frame", "mãos folheando o molde no celular", "--primeira-frase",
      "Mira por dentro los 30 moldes", "--gancho", "demonstracao", "--produto-s", "0", "--demonstracao-s", "2", "--cta",
      "Enviar mensaje", "--cta-s", "14", "--marco", "0:06=mostra o nacimiento montado")
    r("peca", "ler", pecas["mx-a2-nacimiento-pronto.mp4"], "--primeiro-frame", "nacimiento pronto na mesa", "--primeira-frase",
      "Por 100 pesos armas el nacimiento completo", "--gancho", "preco-resultado", "--produto-s", "0", "--demonstracao-s", "6",
      "--cta", "Enviar mensaje", "--cta-s", "15")
    r("peca", "ler", pecas["br-a1-folheando.mp4"], "--primeiro-frame", "mão virando as páginas do guia", "--primeira-frase",
      "Olha o que vem dentro do guia", "--gancho", "demonstracao", "--produto-s", "1", "--demonstracao-s", "1", "--cta",
      "Saiba mais", "--cta-s", "18")
    # importações: coleta de 10/11 e de 23/11; depois a de 23/11 de novo
    for nome in ("2026-11-10_mx.json", "2026-11-10_br.json"):
        r("importar-meta", E / "meta" / nome)
    r("importar", "leona", E / "leona/2026-11-10_mx.csv", "--oferta", "_exemplo-x1-mx", "--coletado-em", "2026-11-10T12:00:00+00:00")
    r("importar", "checkout", E / "checkout/2026-11-10_mx.csv", "--oferta", "_exemplo-x1-mx", "--fonte", "xpag",
      "--coletado-em", "2026-11-10T12:00:00+00:00")
    r("importar", "checkout", E / "checkout/2026-11-10_br.csv", "--oferta", "_exemplo-direct-br", "--fonte", "wiapy",
      "--coletado-em", "2026-11-10T12:00:00+00:00")
    for vez in (1, 2):
        r("importar-meta", E / "meta/2026-11-23_mx.json")
        r("importar-meta", E / "meta/2026-11-23_br.csv", "--conta", "act_900000000000002", "--fuso", "America/Sao_Paulo",
          "--janela", "7d_click_1d_view", "--coletado-em", "2026-11-23T12:00:00+00:00")
        r("importar", "leona", E / "leona/2026-11-23_mx.csv", "--oferta", "_exemplo-x1-mx", "--coletado-em", "2026-11-23T12:00:00+00:00")
        r("importar", "checkout", E / "checkout/2026-11-23_mx.csv", "--oferta", "_exemplo-x1-mx", "--fonte", "xpag",
          "--coletado-em", "2026-11-23T12:00:00+00:00")
        r("importar", "checkout", E / "checkout/2026-11-23_br.csv", "--oferta", "_exemplo-direct-br", "--fonte", "wiapy",
          "--coletado-em", "2026-11-23T12:00:00+00:00")
        r("importar", "player", E / "player/2026-11-23_br.json", "--oferta", "_exemplo-direct-br")
    return destino


if __name__ == "__main__":
    montar(sys.argv[1] if len(sys.argv) > 1 else RAIZ / "privado" / "dados-demo")
