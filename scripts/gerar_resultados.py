"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: gerar_resultados.py
Descricao: Gera um arquivo texto com as principais analises do grafo.
Historico:
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations

from pathlib import Path
import sys

RAIZ = Path(__file__).resolve().parent.parent
SRC = RAIZ / "src"
sys.path.insert(0, str(SRC))

from analises import (  # noqa: E402
    formatar_analise_graus,
    formatar_coloracao,
    formatar_euleriano,
    formatar_hamiltoniano,
    gerar_resumo_analises,
)
from arquivo_grafo import ler_grafo_txt  # noqa: E402


def main() -> None:
    grafo = ler_grafo_txt(RAIZ / "grafo.txt")
    destino = RAIZ / "resultados" / "analise_grafo.txt"
    destino.parent.mkdir(exist_ok=True)

    secoes = [
        gerar_resumo_analises(grafo),
        formatar_analise_graus(grafo),
        formatar_coloracao(grafo),
        formatar_euleriano(grafo),
        formatar_hamiltoniano(grafo),
    ]
    separador = "\n\n" + "=" * 70 + "\n\n"
    destino.write_text(separador.join(secoes) + "\n", encoding="utf-8")
    print(f"Arquivo gerado: {destino}")


if __name__ == "__main__":
    main()
