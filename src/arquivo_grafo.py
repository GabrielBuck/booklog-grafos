"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: arquivo_grafo.py
Descricao: Leitura, gravacao e exibicao do arquivo grafo.txt.
Historico:
- 2026-04-01 | Gabriel Nottoli Buck e Julia Andrade | Criacao das funcoes de leitura e gravacao do grafo.
- 2026-04-02 | Gabriel Nottoli Buck e Julia Andrade | Ajustes finais de validacao e revisao de texto.
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations

from pathlib import Path
import re

from grafo import Grafo


def caminho_padrao_grafo() -> Path:
    return Path(__file__).resolve().parent.parent / "grafo.txt"


def ler_grafo_txt(caminho: str | Path) -> Grafo:
    caminho = Path(caminho)
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {caminho}")

    linhas = [linha.strip() for linha in caminho.read_text(encoding="utf-8").splitlines() if linha.strip()]
    if len(linhas) < 3:
        raise ValueError("O arquivo grafo.txt esta incompleto.")

    indice = 0
    tipo = int(linhas[indice])
    indice += 1
    if tipo != 6:
        raise ValueError("O arquivo deve representar um grafo do tipo 6.")

    quantidade_vertices = int(linhas[indice])
    indice += 1

    grafo = Grafo(tipo=tipo)

    for _ in range(quantidade_vertices):
        if indice >= len(linhas):
            raise ValueError("Quantidade de vertices inconsistente no arquivo.")
        vertice_id, titulo = _interpretar_linha_vertice(linhas[indice])
        grafo.inserir_vertice(vertice_id, titulo)
        indice += 1

    if indice >= len(linhas):
        raise ValueError("Quantidade de arestas ausente no arquivo.")

    quantidade_arestas = int(linhas[indice])
    indice += 1

    for _ in range(quantidade_arestas):
        if indice >= len(linhas):
            raise ValueError("Quantidade de arestas inconsistente no arquivo.")
        origem, destino, peso = _interpretar_linha_aresta(linhas[indice])
        grafo.inserir_aresta(origem, destino, peso)
        indice += 1

    if indice != len(linhas):
        raise ValueError("O arquivo possui linhas excedentes apos a lista de arestas.")

    return grafo


def gravar_grafo_txt(grafo: Grafo, caminho: str | Path) -> None:
    caminho = Path(caminho)
    linhas = [str(grafo.tipo), str(len(grafo.vertices))]

    for vertice in grafo.obter_vertices():
        linhas.append(f'{vertice["id"]} "{vertice["titulo"]}"')

    arestas = grafo.obter_arestas()
    linhas.append(str(len(arestas)))
    for origem, destino, peso in arestas:
        linhas.append(f"{origem} {destino} {peso}")

    caminho.write_text("\n".join(linhas) + "\n", encoding="utf-8")


def mostrar_conteudo_arquivo(caminho: str | Path) -> str:
    caminho = Path(caminho)
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {caminho}")
    return caminho.read_text(encoding="utf-8")


def _interpretar_linha_vertice(linha: str) -> tuple[int, str]:
    padrao_com_aspas = re.fullmatch(r'(\d+)\s+"(.*)"', linha)
    if padrao_com_aspas:
        return int(padrao_com_aspas.group(1)), padrao_com_aspas.group(2).strip()

    partes = linha.split(maxsplit=1)
    if len(partes) != 2:
        raise ValueError(f"Linha de vertice invalida: {linha}")
    return int(partes[0]), partes[1].strip().strip('"')


def _interpretar_linha_aresta(linha: str) -> tuple[int, int, int]:
    partes = linha.split()
    if len(partes) != 3:
        raise ValueError(f"Linha de aresta invalida: {linha}")
    origem, destino, peso = map(int, partes)
    return origem, destino, peso
