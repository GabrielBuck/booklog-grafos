"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: algoritmos.py
Descricao: Algoritmos de busca, conexidade, componentes e recomendacao.
Historico:
- 2026-04-01 | Gabriel Nottoli Buck e Julia Andrade | Implementacao inicial dos algoritmos principais.
- 2026-04-02 | Gabriel Nottoli Buck e Julia Andrade | Revisao final de texto e consistencia das funcoes.
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations

from grafo import Grafo


def dfs(adjacencia: dict[int, list[int]], origem: int, visitados: set[int] | None = None) -> set[int]:
    if visitados is None:
        visitados = set()

    pilha = [origem]
    while pilha:
        atual = pilha.pop()
        if atual in visitados:
            continue
        visitados.add(atual)
        for vizinho in sorted(adjacencia.get(atual, []), reverse=True):
            if vizinho not in visitados:
                pilha.append(vizinho)
    return visitados


def transposto(grafo: Grafo) -> Grafo:
    grafo_transposto = Grafo(tipo=grafo.tipo)
    for vertice in grafo.obter_vertices():
        grafo_transposto.inserir_vertice(int(vertice["id"]), str(vertice["titulo"]))
    for origem, destino, peso in grafo.obter_arestas():
        grafo_transposto.inserir_aresta(destino, origem, peso)
    return grafo_transposto


def classificar_conexidade(grafo: Grafo) -> dict[str, object]:
    if not grafo.vertices:
        return {
            "categoria": "C0",
            "descricao": "Grafo vazio.",
            "fortemente_conexo": False,
            "unilateralmente_conexo": False,
            "fracamente_conexo": False,
        }

    adj_direcionada = _adjacencia_direcionada(grafo)
    if _fortemente_conexo(grafo, adj_direcionada):
        return {
            "categoria": "C3",
            "descricao": "Grafo fortemente conexo (C3).",
            "fortemente_conexo": True,
            "unilateralmente_conexo": True,
            "fracamente_conexo": True,
        }

    adj_nao_orientada = _adjacencia_nao_orientada(grafo)
    vertices = sorted(grafo.vertices)
    conectados_na_base = dfs(adj_nao_orientada, vertices[0])
    if len(conectados_na_base) != len(vertices):
        return {
            "categoria": "C0",
            "descricao": "Grafo desconexo na base nao orientada (C0).",
            "fortemente_conexo": False,
            "unilateralmente_conexo": False,
            "fracamente_conexo": False,
        }

    alcances = {vertice: dfs(adj_direcionada, vertice) for vertice in vertices}
    for indice, origem in enumerate(vertices):
        for destino in vertices[indice + 1 :]:
            if destino not in alcances[origem] and origem not in alcances[destino]:
                return {
                    "categoria": "C1",
                    "descricao": "Grafo fracamente conexo, mas nao unilateralmente conexo (C1).",
                    "fortemente_conexo": False,
                    "unilateralmente_conexo": False,
                    "fracamente_conexo": True,
                }

    return {
        "categoria": "C2",
        "descricao": "Grafo unilateralmente conexo, mas nao fortemente conexo (C2).",
        "fortemente_conexo": False,
        "unilateralmente_conexo": True,
        "fracamente_conexo": True,
    }


def componentes_fortemente_conexas(grafo: Grafo) -> list[list[int]]:
    if not grafo.vertices:
        return []

    adj = _adjacencia_direcionada(grafo)
    visitados: set[int] = set()
    ordem: list[int] = []

    def dfs_ordem(origem: int) -> None:
        pilha: list[tuple[int, bool]] = [(origem, False)]
        while pilha:
            atual, processado = pilha.pop()
            if processado:
                ordem.append(atual)
                continue
            if atual in visitados:
                continue
            visitados.add(atual)
            pilha.append((atual, True))
            for vizinho in sorted(adj.get(atual, []), reverse=True):
                if vizinho not in visitados:
                    pilha.append((vizinho, False))

    for vertice in sorted(grafo.vertices):
        if vertice not in visitados:
            dfs_ordem(vertice)

    adj_transposto = _adjacencia_direcionada(transposto(grafo))
    visitados.clear()
    componentes: list[list[int]] = []

    for vertice in reversed(ordem):
        if vertice in visitados:
            continue
        componente = sorted(_dfs_com_bloqueio(adj_transposto, vertice, visitados))
        visitados.update(componente)
        componentes.append(componente)

    componentes.sort(key=lambda componente: componente[0])
    return componentes


def grafo_reduzido_textual(grafo: Grafo, componentes: list[list[int]] | None = None) -> str:
    if componentes is None:
        componentes = componentes_fortemente_conexas(grafo)

    if not componentes:
        return "Grafo reduzido indisponivel: grafo vazio."

    indice_componente: dict[int, int] = {}
    for indice, componente in enumerate(componentes):
        for vertice in componente:
            indice_componente[vertice] = indice

    arestas_reduzidas: set[tuple[int, int]] = set()
    for origem, destino, _peso in grafo.obter_arestas():
        componente_origem = indice_componente[origem]
        componente_destino = indice_componente[destino]
        if componente_origem != componente_destino:
            arestas_reduzidas.add((componente_origem, componente_destino))

    linhas = ["Grafo reduzido (componentes fortemente conexas):"]
    for indice, componente in enumerate(componentes, start=1):
        livros = ", ".join(f'{vertice} "{grafo.obter_titulo(vertice)}"' for vertice in componente)
        linhas.append(f"R{indice} = {{{livros}}}")

    linhas.append("-" * 70)
    linhas.append("Arestas entre componentes:")
    if not arestas_reduzidas:
        linhas.append("Sem arestas entre componentes.")
    else:
        for origem, destino in sorted(arestas_reduzidas):
            linhas.append(f"R{origem + 1} -> R{destino + 1}")

    return "\n".join(linhas)


def gerar_cadeia_recomendacao(grafo: Grafo, livro_inicial: int, max_recomendacoes: int) -> dict[str, object]:
    if not grafo.existe_vertice(livro_inicial):
        raise ValueError(f"O livro inicial {livro_inicial} nao existe.")
    if max_recomendacoes <= 0:
        raise ValueError("A quantidade maxima de recomendacoes deve ser maior que zero.")

    visitados = {livro_inicial}
    atual = livro_inicial
    etapas: list[dict[str, object]] = []

    while len(etapas) < max_recomendacoes:
        candidatos = [
            (destino, peso)
            for destino, peso in grafo.obter_vizinhos(atual)
            if destino not in visitados
        ]
        if not candidatos:
            break

        destino, peso = sorted(candidatos, key=lambda item: (-item[1], item[0]))[0]
        etapas.append(
            {
                "origem_id": atual,
                "origem_titulo": grafo.obter_titulo(atual),
                "destino_id": destino,
                "destino_titulo": grafo.obter_titulo(destino),
                "peso": peso,
            }
        )
        visitados.add(destino)
        atual = destino

    motivo = (
        "Limite maximo atingido."
        if len(etapas) == max_recomendacoes
        else "Nao ha mais recomendacoes sem repetir vertices a partir do livro atual."
    )

    return {
        "livro_inicial_id": livro_inicial,
        "livro_inicial_titulo": grafo.obter_titulo(livro_inicial),
        "etapas": etapas,
        "motivo_encerramento": motivo,
    }


def _adjacencia_direcionada(grafo: Grafo) -> dict[int, list[int]]:
    return {
        vertice: sorted(grafo.adjacencia.get(vertice, {}).keys())
        for vertice in sorted(grafo.vertices)
    }


def _adjacencia_nao_orientada(grafo: Grafo) -> dict[int, list[int]]:
    adjacencia = {vertice: set() for vertice in grafo.vertices}
    for origem, destino, _peso in grafo.obter_arestas():
        adjacencia[origem].add(destino)
        adjacencia[destino].add(origem)
    return {vertice: sorted(vizinhos) for vertice, vizinhos in adjacencia.items()}


def _fortemente_conexo(grafo: Grafo, adjacencia: dict[int, list[int]]) -> bool:
    vertices = sorted(grafo.vertices)
    origem = vertices[0]
    if len(dfs(adjacencia, origem)) != len(vertices):
        return False
    adj_transposto = _adjacencia_direcionada(transposto(grafo))
    return len(dfs(adj_transposto, origem)) == len(vertices)


def _dfs_com_bloqueio(adjacencia: dict[int, list[int]], origem: int, bloqueados: set[int]) -> set[int]:
    visitados: set[int] = set()
    pilha = [origem]

    while pilha:
        atual = pilha.pop()
        if atual in visitados or atual in bloqueados:
            continue
        visitados.add(atual)
        for vizinho in sorted(adjacencia.get(atual, []), reverse=True):
            if vizinho not in visitados and vizinho not in bloqueados:
                pilha.append(vizinho)

    return visitados
