"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: grafo.py
Descricao: Classe Grafo com vertices e arestas em lista de adjacencia.
Historico:
- 2026-04-01 | Gabriel Nottoli Buck e Julia Andrade | Estrutura inicial do grafo e operacoes principais.
- 2026-04-02 | Gabriel Nottoli Buck e Julia Andrade | Revisao final de texto e consistencia do arquivo.
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations


class Grafo:
    """Representa um grafo orientado com peso nas arestas."""

    def __init__(self, tipo: int = 6) -> None:
        if tipo != 6:
            raise ValueError("O BookLog trabalha com grafo do tipo 6.")
        self.tipo = tipo
        self.vertices: dict[int, dict[str, object]] = {}
        self.adjacencia: dict[int, dict[int, int]] = {}

    def inserir_vertice(self, vertice_id: int, titulo: str) -> None:
        vertice_id = self._validar_id(vertice_id)
        titulo = titulo.strip()
        if not titulo:
            raise ValueError("O titulo do livro nao pode ficar vazio.")
        if vertice_id in self.vertices:
            raise ValueError(f"O vertice {vertice_id} ja existe.")

        self.vertices[vertice_id] = {"id": vertice_id, "titulo": titulo}
        self.adjacencia[vertice_id] = {}

    def inserir_aresta(self, origem: int, destino: int, peso: int) -> None:
        origem = self._validar_id(origem)
        destino = self._validar_id(destino)
        peso = self._validar_peso(peso)

        if not self.existe_vertice(origem) or not self.existe_vertice(destino):
            raise ValueError("Nao e possivel inserir aresta com vertices inexistentes.")

        self.adjacencia.setdefault(origem, {})
        self.adjacencia[origem][destino] = peso

    def remover_vertice(self, vertice_id: int) -> None:
        vertice_id = self._validar_id(vertice_id)
        if not self.existe_vertice(vertice_id):
            raise ValueError(f"O vertice {vertice_id} nao existe.")

        self.vertices.pop(vertice_id, None)
        self.adjacencia.pop(vertice_id, None)

        for vizinhos in self.adjacencia.values():
            vizinhos.pop(vertice_id, None)

    def remover_aresta(self, origem: int, destino: int) -> None:
        origem = self._validar_id(origem)
        destino = self._validar_id(destino)
        if not self.existe_aresta(origem, destino):
            raise ValueError(f"A aresta {origem} -> {destino} nao existe.")

        self.adjacencia[origem].pop(destino, None)

    def mostrar_grafo(self) -> str:
        if not self.vertices:
            return "Grafo vazio."

        linhas = [
            "Lista de adjacencia do BookLog:",
            f"Tipo do grafo: {self.tipo} (orientado com peso na aresta)",
            f"Quantidade de vertices: {len(self.vertices)}",
            f"Quantidade de arestas: {len(self.obter_arestas())}",
            "-" * 70,
        ]

        for vertice_id in sorted(self.vertices):
            titulo = self.vertices[vertice_id]["titulo"]
            vizinhos = self.adjacencia.get(vertice_id, {})
            if not vizinhos:
                descricao = "(sem arestas de saida)"
            else:
                partes = []
                for destino, peso in sorted(vizinhos.items(), key=lambda item: (-item[1], item[0])):
                    titulo_destino = self.vertices[destino]["titulo"]
                    partes.append(f"{destino} \"{titulo_destino}\" [peso {peso}]")
                descricao = "; ".join(partes)
            linhas.append(f"{vertice_id:02d} \"{titulo}\" -> {descricao}")

        return "\n".join(linhas)

    def obter_vertices(self) -> list[dict[str, object]]:
        return [self.vertices[vertice_id].copy() for vertice_id in sorted(self.vertices)]

    def obter_arestas(self) -> list[tuple[int, int, int]]:
        arestas: list[tuple[int, int, int]] = []
        for origem in sorted(self.adjacencia):
            for destino in sorted(self.adjacencia[origem]):
                arestas.append((origem, destino, self.adjacencia[origem][destino]))
        return arestas

    def existe_vertice(self, vertice_id: int) -> bool:
        return vertice_id in self.vertices

    def existe_aresta(self, origem: int, destino: int) -> bool:
        return origem in self.adjacencia and destino in self.adjacencia[origem]

    def obter_vizinhos(self, vertice_id: int) -> list[tuple[int, int]]:
        vertice_id = self._validar_id(vertice_id)
        if not self.existe_vertice(vertice_id):
            raise ValueError(f"O vertice {vertice_id} nao existe.")
        return sorted(self.adjacencia.get(vertice_id, {}).items(), key=lambda item: (-item[1], item[0]))

    def obter_titulo(self, vertice_id: int) -> str:
        if not self.existe_vertice(vertice_id):
            raise ValueError(f"O vertice {vertice_id} nao existe.")
        return str(self.vertices[vertice_id]["titulo"])

    @staticmethod
    def _validar_id(vertice_id: int) -> int:
        if not isinstance(vertice_id, int):
            raise ValueError("O id do vertice deve ser inteiro.")
        if vertice_id < 0:
            raise ValueError("O id do vertice nao pode ser negativo.")
        return vertice_id

    @staticmethod
    def _validar_peso(peso: int) -> int:
        if not isinstance(peso, int):
            raise ValueError("O peso da aresta deve ser inteiro.")
        if peso < 1 or peso > 100:
            raise ValueError("O peso da aresta deve estar entre 1 e 100.")
        return peso
