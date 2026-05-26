"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: validar_projeto.py
Descricao: Validacao simples do arquivo grafo.txt e dos requisitos minimos do projeto.
Historico:
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations

from pathlib import Path
import sys

RAIZ = Path(__file__).resolve().parent.parent
SRC = RAIZ / "src"
sys.path.insert(0, str(SRC))

from arquivo_grafo import ler_grafo_txt  # noqa: E402


def main() -> None:
    caminho = RAIZ / "grafo.txt"
    grafo = ler_grafo_txt(caminho)
    vertices = grafo.obter_vertices()
    arestas = grafo.obter_arestas()
    ids = [int(vertice["id"]) for vertice in vertices]

    erros = []
    if grafo.tipo != 6:
        erros.append("tipo do grafo diferente de 6")
    if len(vertices) < 70:
        erros.append("quantidade de vertices menor que 70")
    if len(arestas) < 180:
        erros.append("quantidade de arestas menor que 180")
    if len(ids) != len(set(ids)):
        erros.append("existem ids de vertices duplicados")
    if any(origem not in grafo.vertices or destino not in grafo.vertices for origem, destino, _peso in arestas):
        erros.append("existem arestas com vertices inexistentes")
    if any(peso < 1 or peso > 100 for _origem, _destino, peso in arestas):
        erros.append("existem pesos fora do intervalo 1 a 100")

    print("VALIDACAO DO BOOKLOG")
    print(f"Tipo do grafo: {grafo.tipo}")
    print(f"Vertices: {len(vertices)}")
    print(f"Arestas: {len(arestas)}")

    if erros:
        print("Resultado: invalido")
        for erro in erros:
            print(f"- {erro}")
        raise SystemExit(1)

    print("Resultado: valido")


if __name__ == "__main__":
    main()
