# BookLog Graph Recommender

**Python · graph theory · recommendation systems · network analysis**

Graph-based recommendation project that models books as vertices and recommendations as weighted directed edges. The current dataset contains **85 books and 336 weighted connections**.

The project explores how classical graph algorithms can be applied to discovery and recommendation problems while keeping the relationships between items explicit and interpretable.

## Model

- **Vertex:** book;
- **Directed edge:** recommendation from one book to another;
- **Weight:** recommendation strength from 1 to 100;
- **Representation:** adjacency list;
- **Graph type:** directed and weighted.

## Capabilities

- insert and remove vertices;
- insert and remove weighted edges;
- persist and reload the graph from `grafo.txt`;
- display adjacency lists;
- analyze in-degree, out-degree and total degree;
- rank the most connected books;
- classify connectivity and generate a reduced graph;
- generate recommendation chains using edge weights;
- apply greedy coloring to the underlying undirected graph;
- evaluate Eulerian properties;
- explore Hamiltonian paths using a greedy heuristic.

## Recommendation logic

A recommendation chain starts from a selected book and repeatedly follows the highest-weight outgoing edge that leads to an unvisited book. The approach is intentionally transparent: each recommendation can be traced directly to the graph structure and edge weights.

## Repository structure

```text
src/
├── main.py
├── grafo.py
├── arquivo_grafo.py
├── algoritmos.py
├── interface.py
└── analises.py

docs/
├── modelagem.md
├── parte3.md
├── resultados.md
└── roteiro_testes.md

scripts/
├── validar_projeto.py
└── gerar_resultados.py

resultados/
└── analise_grafo.txt
```

## Running

```bash
python src/main.py
```

Validate the project data and graph requirements:

```bash
python scripts/validar_projeto.py
```

Generate the analysis output:

```bash
python scripts/gerar_resultados.py
```

## Engineering value

This project demonstrates:

- graph modeling for recommendation problems;
- implementation of graph algorithms in Python;
- algorithmic analysis of connectivity and degree structure;
- use of heuristics when exact solutions are impractical;
- separation of graph representation, algorithms, persistence and interface concerns;
- interpretation of algorithmic results rather than only implementation.

## Academic context

Developed at **Universidade Presbiteriana Mackenzie** as part of the Graph Theory coursework. The repository is preserved as a portfolio case showing how theoretical graph concepts can be translated into an applied recommendation problem.

The Hamiltonian analysis is heuristic and does not prove that a Hamiltonian path does not exist when the heuristic fails to find one.
