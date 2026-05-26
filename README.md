![BookLog - Sistema de Recomendação de Livros por Grafos](assets/booklog-banner.svg)

# BookLog - Sistema de Recomendação de Livros por Grafos

![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-17324d)
![Teoria dos Grafos](https://img.shields.io/badge/Teoria%20dos%20Grafos-6G-2f5d62)
![Grafo Tipo 6](https://img.shields.io/badge/Grafo-Tipo%206-8a3342)
![Vértices](https://img.shields.io/badge/85-v%C3%A9rtices-56616a)
![Arestas](https://img.shields.io/badge/336-arestas-56616a)
![Status](https://img.shields.io/badge/Status-Parte%203%20finalizada-2f5d62)

## Acesso rápido

| Página | Conteúdo |
|---|---|
| [Resultados da Parte 3](docs/resultados.md) | Resumo do grafo, técnicas aplicadas e interpretação das análises |
| [Modelagem do problema](docs/modelagem.md) | Explicação de vértices, arestas, pesos e tipo 6 |
| [Técnicas da Parte 3](docs/parte3.md) | Descrição das análises implementadas no menu |
| [Roteiro de testes](docs/roteiro_testes.md) | Cenários para validar e registrar prints |
| [Checklist de entrega](docs/checklist_entrega.md) | Itens prontos e pendências externas |
| [Resultado completo das análises](resultados/analise_grafo.txt) | Saída gerada pelo script de resultados |
| [Código principal](src/main.py) | Menu e integração da aplicação |

## Informações acadêmicas

- Disciplina: Teoria dos Grafos - Turma 6G
- Instituição: Universidade Presbiteriana Mackenzie
- Professor: Prof. Dr. Ivan Carlos Alcântara de Oliveira
- Integrantes:
  - Gabriel Nottoli Buck - RA 10425384
  - Julia Andrade - RA 10427828

## Descrição

O BookLog é uma aplicação em terminal para modelar recomendações de livros com grafos. Cada livro é um vértice, cada recomendação é uma aresta direcionada e o peso indica a força da indicação entre duas obras.

O grafo é do tipo 6, ou seja, orientado com peso na aresta. A base atual contém 85 vértices e 336 arestas.

![Resumo do grafo](assets/metricas-booklog.svg)

## Modelagem

- Vértices: livros.
- Arestas direcionadas: recomendações entre livros.
- Pesos: força da recomendação, de 1 a 100.
- Estrutura usada no código: lista de adjacência.
- Arquivo principal da base: `grafo.txt`.

## Funcionalidades

- Leitura e gravação do arquivo `grafo.txt`.
- Inserção e remoção de vértices.
- Inserção e remoção de arestas.
- Exibição do conteúdo do arquivo.
- Exibição do grafo em lista de adjacência.
- Classificação de conexidade e geração do grafo reduzido.
- Cadeia de recomendação a partir de um livro inicial.
- Análise de graus dos vértices.
- Coloração gulosa no grafo subjacente não orientado.
- Verificação de propriedades eulerianas.
- Investigação hamiltoniana heurística.
- Resumo geral das análises.

## Técnicas da Parte 3

- Cadeia de recomendação: escolhe, a cada passo, a aresta de maior peso para um livro ainda não visitado.
- Análise de graus: calcula graus de entrada, saída, total, médias e ranking dos livros mais conectados.
- Coloração gulosa: aplica cores no grafo subjacente não orientado e valida conflitos.
- Propriedades eulerianas: verifica conectividade fraca e equilíbrio entre grau de entrada e saída.
- Investigação hamiltoniana: tenta construir um caminho sem repetição usando uma heurística gulosa.

## Resultados

Os principais resultados da Parte 3 estão organizados em [`docs/resultados.md`](docs/resultados.md). O arquivo apresenta o resumo do grafo, as técnicas aplicadas e a interpretação das análises.

## Como executar

```bash
python src/main.py
```

## Como validar

Validar `grafo.txt` e os requisitos mínimos:

```bash
python scripts/validar_projeto.py
```

Gerar o arquivo de resultados:

```bash
python scripts/gerar_resultados.py
```

O resultado é salvo em `resultados/analise_grafo.txt`.

## Estrutura do repositório

```text
README.md
requirements.txt
grafo.txt
.gitignore

assets/
  booklog-logo.svg
  booklog-banner.svg
  grafo-resumo.svg
  metricas-booklog.svg
  fluxo-recomendacao.svg

src/
  main.py
  grafo.py
  arquivo_grafo.py
  algoritmos.py
  interface.py
  analises.py

docs/
  modelagem.md
  parte3.md
  resultados.md
  roteiro_testes.md
  roteiro_video.md
  checklist_entrega.md

exemplos/
  exemplo_menu.txt
  exemplo_cadeia_recomendacao.txt
  exemplo_analises.txt

scripts/
  validar_projeto.py
  gerar_resultados.py

resultados/
  analise_grafo.txt
```

## ODS contemplados

### ODS 4 - Educação de Qualidade

O projeto se relaciona ao ODS 4 por organizar recomendações de leitura e incentivar a descoberta de novas obras. A modelagem pode apoiar atividades de leitura, curadoria e exploração de repertório literário.

### ODS 10 - Redução das Desigualdades

O BookLog também se conecta ao ODS 10 por propor uma forma simples e transparente de recomendação. As relações entre livros ficam visíveis no grafo, o que facilita o acesso a indicações de leitura sem depender apenas de listas fechadas.

## Observações

- O projeto não possui dependências externas obrigatórias.
- A investigação hamiltoniana é heurística e não prova a inexistência de caminho hamiltoniano.
- O relatório final e o vídeo de apresentação são materiais externos ao código e devem seguir o formato solicitado pela disciplina.
