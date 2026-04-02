# Estrutura sugerida para o relatorio

## Capa

- Universidade Presbiteriana Mackenzie
- Disciplina: Teoria dos Grafos - Turma 6G
- Titulo provisorio: BookLog - Recomendacao de Livros com Grafos
- Integrantes:
  - Gabriel Nottoli Buck - RA 10425384
  - Julia Andrade - RA 10427828
- Data de entrega

## 1. Introducao

Texto-base:

> Este relatorio apresenta o projeto BookLog, desenvolvido na disciplina de Teoria dos Grafos, com o objetivo de modelar um problema real de recomendacao de livros a partir de um grafo direcionado e ponderado. A proposta busca representar relacoes de afinidade entre obras populares e disponibilizar uma aplicacao de console capaz de ler, gravar, exibir e analisar o grafo construido.

## 2. Descricao detalhada do problema

Texto-base:

> O problema escolhido pelo grupo consiste em recomendar livros de forma encadeada, simulando o comportamento de leitores que partem de uma obra conhecida e seguem para novas leituras com base em afinidades de genero, serie, tematica, popularidade e comunidade leitora. O desafio e representar essas recomendacoes como relacoes direcionadas, preservando a intensidade de cada sugestao.

Sugestoes de subsecoes:

- 2.1 Contexto do problema
- 2.2 Relevancia pratica
- 2.3 Recorte escolhido para a base de livros
- 2.4 Justificativa para o uso de grafos

## 3. Modelagem do grafo

Texto-base:

> No BookLog, cada livro foi modelado como um vertice identificado por um id numerico e por um titulo textual. As recomendacoes entre livros foram modeladas como arestas direcionadas, nas quais o sentido indica a sugestao de leitura e o peso representa a intensidade dessa recomendacao.

Subsecoes sugeridas:

- 3.1 Definicao dos vertices
- 3.2 Definicao das arestas
- 3.3 Interpretacao dos pesos
- 3.4 Tipo do grafo adotado (tipo 6)
- 3.5 Estrutura de dados escolhida: lista de adjacencia
- 3.6 Imagem do grafo no Graph Online

## 4. ODS contemplados e justificativa

Texto-base:

> O projeto dialoga com o ODS 4, por incentivar o acesso orientado a leitura e a descoberta de obras, e com o ODS 10, por servir como base para recomendacoes mais transparentes e acessiveis, reduzindo barreiras para localizar leituras por afinidade.

Subsecoes sugeridas:

- 4.1 ODS 4 - Educacao de Qualidade
- 4.2 ODS 10 - Reducao das Desigualdades

## 5. Implementacao da aplicacao

Itens sugeridos:

- Linguagem utilizada
- Organizacao dos arquivos
- Leitura e gravacao de `grafo.txt`
- Menu de opcoes
- Algoritmos de conexidade e componentes
- Funcionalidade extra de cadeia de recomendacao

## 6. Testes

Texto-base:

> A validacao do sistema foi realizada por meio de testes manuais no terminal, cobrindo todas as opcoes do menu, inclusive a leitura e gravacao do arquivo, a manipulacao de vertices e arestas, a exibicao do grafo, a analise de conexidade e a geracao da cadeia de recomendacao.

Subsecoes sugeridas:

- 6.1 Metodologia de teste
- 6.2 Prints das opcoes do menu
- 6.3 Dois cenarios por opcao
- 6.4 Principais resultados observados

## 7. Conclusao

Texto-base:

> O BookLog demonstrou que um sistema simples de recomendacao de livros pode ser modelado e analisado com grafos direcionados ponderados, permitindo nao apenas a representacao dos dados, mas tambem a exploracao de propriedades estruturais do grafo e de cadeias de recomendacao.

## Apendice

- Link do repositorio GitHub publico
- Link para video ou apresentacao, quando existir
