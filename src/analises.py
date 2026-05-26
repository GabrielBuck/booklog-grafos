"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: analises.py
Descricao: Analises da Parte 3: graus, coloracao, propriedades eulerianas e investigacao hamiltoniana.
Historico:
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations

from collections import defaultdict

from algoritmos import classificar_conexidade, componentes_fortemente_conexas, dfs
from grafo import Grafo


def analisar_graus(grafo: Grafo) -> dict[str, object]:
    entrada = {vertice: 0 for vertice in grafo.vertices}
    saida = {vertice: len(grafo.adjacencia.get(vertice, {})) for vertice in grafo.vertices}

    for _origem, destino, _peso in grafo.obter_arestas():
        entrada[destino] += 1

    total = {vertice: entrada[vertice] + saida[vertice] for vertice in grafo.vertices}
    vertices = sorted(grafo.vertices)

    def maior_por(medida: dict[int, int]) -> int | None:
        if not medida:
            return None
        return max(vertices, key=lambda vertice: (medida[vertice], -vertice))

    top_total = sorted(vertices, key=lambda vertice: (-total[vertice], -saida[vertice], vertice))[:10]

    return {
        "entrada": entrada,
        "saida": saida,
        "total": total,
        "maior_saida": maior_por(saida),
        "maior_entrada": maior_por(entrada),
        "maior_total": maior_por(total),
        "media_saida": sum(saida.values()) / len(vertices) if vertices else 0,
        "media_entrada": sum(entrada.values()) / len(vertices) if vertices else 0,
        "top_total": top_total,
    }


def formatar_analise_graus(grafo: Grafo, analise: dict[str, object] | None = None) -> str:
    if analise is None:
        analise = analisar_graus(grafo)

    if not grafo.vertices:
        return "Grafo vazio."

    saida = analise["saida"]
    entrada = analise["entrada"]
    total = analise["total"]

    linhas = [
        "ANALISE DE GRAUS",
        "",
        f"Quantidade de vertices: {len(grafo.vertices)}",
        f"Quantidade de arestas: {len(grafo.obter_arestas())}",
        f"Media de grau de saida: {analise['media_saida']:.2f}",
        f"Media de grau de entrada: {analise['media_entrada']:.2f}",
        "",
    ]

    for titulo, chave, medida in (
        ("Maior grau de saida", "maior_saida", saida),
        ("Maior grau de entrada", "maior_entrada", entrada),
        ("Maior grau total", "maior_total", total),
    ):
        vertice = analise[chave]
        linhas.append(f"{titulo}:")
        linhas.append(f'{vertice} "{grafo.obter_titulo(vertice)}" - grau {medida[vertice]}')
        linhas.append("")

    linhas.append("Top 10 vertices por grau total:")
    for posicao, vertice in enumerate(analise["top_total"], start=1):
        linhas.append(
            f'{posicao}. {vertice} "{grafo.obter_titulo(vertice)}" '
            f"- entrada {entrada[vertice]}, saida {saida[vertice]}, total {total[vertice]}"
        )

    return "\n".join(linhas)


def coloracao_gulosa(grafo: Grafo) -> dict[str, object]:
    adjacencia = _adjacencia_nao_orientada(grafo)
    ordem = sorted(grafo.vertices, key=lambda vertice: (-len(adjacencia[vertice]), vertice))
    cores: dict[int, int] = {}

    for vertice in ordem:
        cores_vizinhas = {cores[vizinho] for vizinho in adjacencia[vertice] if vizinho in cores}
        cor = 1
        while cor in cores_vizinhas:
            cor += 1
        cores[vertice] = cor

    grupos: dict[int, list[int]] = defaultdict(list)
    for vertice, cor in cores.items():
        grupos[cor].append(vertice)

    inconsistencias = []
    for origem, vizinhos in adjacencia.items():
        for destino in vizinhos:
            if origem < destino and cores.get(origem) == cores.get(destino):
                inconsistencias.append((origem, destino))

    return {
        "cores": cores,
        "grupos": {cor: sorted(vertices) for cor, vertices in sorted(grupos.items())},
        "quantidade_cores": max(cores.values()) if cores else 0,
        "inconsistencias": inconsistencias,
    }


def formatar_coloracao(grafo: Grafo, resultado: dict[str, object] | None = None) -> str:
    if resultado is None:
        resultado = coloracao_gulosa(grafo)

    linhas = [
        "COLORACAO GULOSA",
        "",
        "Aplicada sobre o grafo subjacente nao orientado.",
        f"Cores utilizadas: {resultado['quantidade_cores']}",
        "Validacao: "
        + (
            "nenhuma inconsistencia encontrada."
            if not resultado["inconsistencias"]
            else f"{len(resultado['inconsistencias'])} inconsistencias encontradas."
        ),
        "",
    ]

    for cor, vertices in resultado["grupos"].items():
        linhas.append(f"Cor {cor}:")
        for vertice in vertices:
            linhas.append(f'{vertice} "{grafo.obter_titulo(vertice)}"')
        linhas.append("")

    return "\n".join(linhas).rstrip()


def analisar_euleriano(grafo: Grafo) -> dict[str, object]:
    graus = analisar_graus(grafo)
    entrada = graus["entrada"]
    saida = graus["saida"]
    relevantes = [vertice for vertice in grafo.vertices if entrada[vertice] + saida[vertice] > 0]
    conectado_fraco = _conectado_fraco_relevante(grafo, relevantes)

    diferencas = {vertice: saida[vertice] - entrada[vertice] for vertice in relevantes}
    origem_aberta = [vertice for vertice, diferenca in diferencas.items() if diferenca == 1]
    destino_aberto = [vertice for vertice, diferenca in diferencas.items() if diferenca == -1]
    desequilibrados = [vertice for vertice, diferenca in diferencas.items() if diferenca != 0]

    circuito = conectado_fraco and not desequilibrados
    percurso_aberto = (
        conectado_fraco
        and len(origem_aberta) == 1
        and len(destino_aberto) == 1
        and all(diferenca in (-1, 0, 1) for diferenca in diferencas.values())
        and len(desequilibrados) == 2
    )

    if not conectado_fraco:
        motivo = "os vertices com arestas nao estao na mesma componente fraca."
    elif circuito:
        motivo = "todos os vertices relevantes tem grau de entrada igual ao grau de saida."
    elif percurso_aberto:
        motivo = "ha um inicio e um fim possiveis para percurso euleriano aberto."
    else:
        motivo = "existem vertices com diferenca entre grau de entrada e grau de saida."

    return {
        "conectado_fraco": conectado_fraco,
        "circuito": circuito,
        "percurso_aberto": percurso_aberto,
        "desequilibrados": desequilibrados,
        "diferencas": diferencas,
        "entrada": entrada,
        "saida": saida,
        "motivo": motivo,
    }


def formatar_euleriano(grafo: Grafo, resultado: dict[str, object] | None = None) -> str:
    if resultado is None:
        resultado = analisar_euleriano(grafo)

    linhas = [
        "PROPRIEDADES EULERIANAS",
        "",
        f"Vertices relevantes na mesma componente fraca: {_sim_nao(resultado['conectado_fraco'])}",
        f"Circuito euleriano: {_sim_nao(resultado['circuito'])}",
        f"Percurso euleriano aberto: {_sim_nao(resultado['percurso_aberto'])}",
        f"Motivo: {resultado['motivo']}",
        "",
        "Vertices desequilibrados:",
    ]

    if not resultado["desequilibrados"]:
        linhas.append("Nenhum.")
    else:
        for vertice in sorted(resultado["desequilibrados"], key=lambda item: (-abs(resultado["diferencas"][item]), item))[:20]:
            linhas.append(
                f'{vertice} "{grafo.obter_titulo(vertice)}" - '
                f"entrada {resultado['entrada'][vertice]}, saida {resultado['saida'][vertice]}, "
                f"diferenca {resultado['diferencas'][vertice]}"
            )
        if len(resultado["desequilibrados"]) > 20:
            linhas.append(f"... {len(resultado['desequilibrados']) - 20} vertices omitidos.")

    return "\n".join(linhas)


def investigar_hamiltoniano(grafo: Grafo, quantidade_inicios: int = 10) -> dict[str, object]:
    if not grafo.vertices:
        return {
            "encontrou": False,
            "maior_caminho": [],
            "inicio": None,
            "tentativas": 0,
            "metodo": "busca gulosa por maior peso em vertices ainda nao visitados.",
        }

    graus = analisar_graus(grafo)
    candidatos = sorted(
        grafo.vertices,
        key=lambda vertice: (-graus["total"][vertice], -graus["saida"][vertice], vertice),
    )[:quantidade_inicios]

    maior_caminho: list[int] = []
    melhor_inicio = candidatos[0]

    for inicio in candidatos:
        caminho = _caminho_guloso(grafo, inicio)
        if len(caminho) > len(maior_caminho):
            maior_caminho = caminho
            melhor_inicio = inicio
        if len(caminho) == len(grafo.vertices):
            break

    return {
        "encontrou": len(maior_caminho) == len(grafo.vertices),
        "maior_caminho": maior_caminho,
        "inicio": melhor_inicio,
        "tentativas": len(candidatos),
        "metodo": "busca gulosa por maior peso em vertices ainda nao visitados.",
    }


def formatar_hamiltoniano(grafo: Grafo, resultado: dict[str, object] | None = None) -> str:
    if resultado is None:
        resultado = investigar_hamiltoniano(grafo)

    if not grafo.vertices:
        return "INVESTIGACAO HAMILTONIANA\n\nGrafo vazio."

    caminho = resultado["maior_caminho"]
    linhas = [
        "INVESTIGACAO HAMILTONIANA",
        "",
        f"Metodo: {resultado['metodo']}",
        f"Tentativas realizadas: {resultado['tentativas']}",
        "Resultado: "
        + (
            "foi encontrado um caminho que visita todos os vertices."
            if resultado["encontrou"]
            else "nao foi encontrado caminho hamiltoniano pela heuristica."
        ),
        f"Maior caminho encontrado: {len(caminho)} vertices.",
        f'Vertice inicial usado: {resultado["inicio"]} "{grafo.obter_titulo(resultado["inicio"])}"',
        "",
        "Trecho do caminho encontrado:",
        _formatar_caminho(grafo, caminho),
        "",
        "Observacao: o resultado e uma investigacao heuristica, nao uma prova matematica de inexistencia.",
    ]
    return "\n".join(linhas)


def gerar_resumo_analises(grafo: Grafo) -> str:
    if not grafo.vertices:
        return "RESUMO DAS ANALISES DO GRAFO\n\nGrafo vazio."

    graus = analisar_graus(grafo)
    coloracao = coloracao_gulosa(grafo)
    euleriano = analisar_euleriano(grafo)
    hamiltoniano = investigar_hamiltoniano(grafo)
    conexidade = classificar_conexidade(grafo)
    componentes = componentes_fortemente_conexas(grafo)

    maior_saida = graus["maior_saida"]
    maior_entrada = graus["maior_entrada"]

    return "\n".join(
        [
            "RESUMO DAS ANALISES DO GRAFO",
            "",
            f"Tipo do grafo: {grafo.tipo} (orientado com peso na aresta)",
            f"Quantidade de vertices: {len(grafo.vertices)}",
            f"Quantidade de arestas: {len(grafo.obter_arestas())}",
            f"Conexidade: {conexidade['categoria']} - {conexidade['descricao']}",
            f"Componentes fortemente conexas: {len(componentes)}",
            f'Maior grau de saida: {maior_saida} "{grafo.obter_titulo(maior_saida)}" ({graus["saida"][maior_saida]})',
            f'Maior grau de entrada: {maior_entrada} "{grafo.obter_titulo(maior_entrada)}" ({graus["entrada"][maior_entrada]})',
            f"Cores usadas na coloracao gulosa: {coloracao['quantidade_cores']}",
            f"Circuito euleriano: {_sim_nao(euleriano['circuito'])}",
            f"Percurso euleriano aberto: {_sim_nao(euleriano['percurso_aberto'])}",
            f"Maior caminho da investigacao hamiltoniana: {len(hamiltoniano['maior_caminho'])} vertices",
        ]
    )


def _adjacencia_nao_orientada(grafo: Grafo) -> dict[int, set[int]]:
    adjacencia = {vertice: set() for vertice in grafo.vertices}
    for origem, destino, _peso in grafo.obter_arestas():
        adjacencia[origem].add(destino)
        adjacencia[destino].add(origem)
    return adjacencia


def _conectado_fraco_relevante(grafo: Grafo, relevantes: list[int]) -> bool:
    if not relevantes:
        return True
    adjacencia = {vertice: sorted(vizinhos) for vertice, vizinhos in _adjacencia_nao_orientada(grafo).items()}
    visitados = dfs(adjacencia, relevantes[0])
    return all(vertice in visitados for vertice in relevantes)


def _caminho_guloso(grafo: Grafo, inicio: int) -> list[int]:
    visitados = {inicio}
    caminho = [inicio]
    atual = inicio

    while True:
        candidatos = [
            (destino, peso)
            for destino, peso in grafo.obter_vizinhos(atual)
            if destino not in visitados
        ]
        if not candidatos:
            return caminho
        destino, _peso = sorted(candidatos, key=lambda item: (-item[1], item[0]))[0]
        visitados.add(destino)
        caminho.append(destino)
        atual = destino


def _formatar_caminho(grafo: Grafo, caminho: list[int]) -> str:
    if not caminho:
        return "Nenhum caminho encontrado."

    limite = 20
    partes = [f'{vertice} "{grafo.obter_titulo(vertice)}"' for vertice in caminho[:limite]]
    texto = " -> ".join(partes)
    if len(caminho) > limite:
        texto += f" -> ... ({len(caminho) - limite} vertices restantes)"
    return texto


def _sim_nao(valor: bool) -> str:
    return "sim" if valor else "nao"
