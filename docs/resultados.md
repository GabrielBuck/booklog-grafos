# Resultados do BookLog

## Visão geral

O BookLog usa um grafo direcionado ponderado para representar recomendações de livros. Cada vértice é uma obra, cada aresta indica uma sugestão de leitura e o peso mostra a força dessa relação.

## Resumo do grafo

| Item | Resultado |
|---|---:|
| Tipo do grafo | 6 - orientado com peso na aresta |
| Vértices | 85 |
| Arestas | 336 |
| Estrutura usada | Lista de adjacência |
| Linguagem | Python |

## Imagem geral da modelagem

![Visão geral do grafo](../assets/grafo-resumo.svg)

## Solução principal

A cadeia de recomendação é a solução principal do BookLog. O usuário informa um livro inicial e uma quantidade máxima de recomendações. A partir desse ponto, o sistema escolhe a aresta de maior peso para um livro ainda não visitado, evitando repetições na sequência. O processo termina quando o limite é atingido ou quando não existe próximo livro disponível.

## Técnicas aplicadas na Parte 3

| Técnica | Objetivo | Resultado esperado |
|---|---|---|
| Cadeia de recomendação | Resolver o problema principal | Gera sequência de livros recomendados |
| Grau dos vértices | Identificar livros mais conectados | Mostra hubs de recomendação |
| Coloração gulosa | Separar grupos sem conflito na base não orientada | Indica quantidade de cores usadas |
| Propriedades eulerianas | Verificar equilíbrio entre entrada e saída | Indica se há circuito ou percurso euleriano |
| Investigação hamiltoniana | Tentar encontrar caminho que visite todos os vértices | Mostra maior caminho encontrado pela heurística |

## Principais saídas

### Conexidade

- Conexidade: C1 - grafo fracamente conexo, mas não unilateralmente conexo.
- Componentes fortemente conexas: 6.

### Graus

- Maior grau de saída: `7 "Quatro"` com grau 5.
- Maior grau de entrada: `67 "A Vida Invisivel de Addie LaRue"` com grau 6.
- Maior grau total: `53 "O Verao que Mudou Minha Vida"` com grau 10.
- Média de grau de saída: 3,95.
- Média de grau de entrada: 3,95.

### Coloração

- A coloração foi aplicada sobre o grafo subjacente não orientado.
- Cores utilizadas: 5.
- Validação: nenhuma inconsistência encontrada.

### Euleriano

- Circuito euleriano: não.
- Percurso euleriano aberto: não.
- Motivo principal: existem vários vértices com diferença entre grau de entrada e grau de saída.

### Hamiltoniano

- Método: busca gulosa por maior peso em vértices ainda não visitados.
- Resultado: não foi encontrado caminho hamiltoniano pela heurística.
- Maior caminho encontrado: 63 vértices.
- Observação: a heurística não prova inexistência matemática de caminho hamiltoniano.

### Exemplo de cadeia de recomendação

```text
Livro inicial: 0 "Jogos Vorazes"
1. 0 "Jogos Vorazes" -> 1 "Em Chamas" [peso 98]
2. 1 "Em Chamas" -> 2 "A Esperanca" [peso 96]
3. 2 "A Esperanca" -> 3 "A Cantiga dos Passaros e das Serpentes" [peso 94]
4. 3 "A Cantiga dos Passaros e das Serpentes" -> 4 "Divergente" [peso 92]
5. 4 "Divergente" -> 5 "Insurgente" [peso 98]
```

## Interpretação dos resultados

Os resultados mostram que o grafo possui muitos caminhos possíveis de recomendação. A base não se limita a sequências lineares de séries, pois também conecta livros por gênero, popularidade e proximidade temática.

Alguns livros aparecem como pontos mais conectados e funcionam como passagens importantes entre grupos de leitura. Isso é útil para entender quais obras podem levar o leitor a regiões diferentes do grafo.

A coloração, a análise euleriana e a investigação hamiltoniana ajudam a observar características estruturais do problema. Elas não substituem a cadeia de recomendação, mas complementam a análise do grafo para a Parte 3.

## Arquivos relacionados

- `grafo.txt`
- `src/main.py`
- `src/analises.py`
- `scripts/validar_projeto.py`
- `scripts/gerar_resultados.py`
- `resultados/analise_grafo.txt`
