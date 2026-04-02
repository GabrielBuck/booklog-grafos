# BookLog - Sistema de Recomendacao de Livros por Grafos

## Disciplina

Teoria dos Grafos - Turma 6G  
Universidade Presbiteriana Mackenzie

## Integrantes

- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828

## Visao geral

O BookLog modela recomendacoes de livros por meio de um grafo direcionado com pesos nas arestas. A ideia central e representar o caminho de leitura que costuma surgir em comunidades leitoras: quem termina um livro tende a buscar outro por afinidade de genero, continuidade de serie, estilo narrativo ou popularidade entre leitores.

A aplicacao foi feita para rodar no terminal e segue a estrutura pedida na disciplina. Alem de ler e gravar o arquivo do grafo, o programa permite alterar vertices e arestas, exibir a lista de adjacencia, analisar a conexidade do digrafo e gerar uma cadeia de recomendacao a partir de um livro inicial.

## Problema abordado

Na pratica, recomendacoes de leitura nao acontecem de forma aleatoria. Elas costumam surgir de relacoes entre obras: livros da mesma serie, universos parecidos, temas proximos ou titulos frequentemente associados por leitores. O BookLog traduz esse comportamento para um grafo, em que cada relacao de recomendacao aponta de um livro para outro com uma intensidade associada.

Com isso, o projeto transforma um problema cotidiano em uma estrutura formal que pode ser armazenada, manipulada e analisada com conceitos de Teoria dos Grafos.

## Modelagem em grafo

- Vertices: livros.
- Arestas direcionadas: recomendacoes entre livros.
- Pesos: forca da recomendacao, em escala de 1 a 100.
- Tipo do grafo: tipo 6, ou seja, grafo orientado com peso na aresta.

Cada vertice guarda um identificador numerico e o titulo do livro. Cada aresta registra origem, destino e peso. A implementacao usa lista de adjacencia com dicionarios, o que deixa a manipulacao do grafo simples e adequada ao porte do trabalho.

## Funcionalidades implementadas

- Ler dados do arquivo `grafo.txt`
- Gravar dados no arquivo `grafo.txt`
- Inserir vertice
- Inserir aresta
- Remover vertice
- Remover aresta
- Mostrar conteudo do arquivo
- Mostrar grafo
- Apresentar conexidade e grafo reduzido
- Gerar cadeia de recomendacao de livros
- Encerrar aplicacao

## Estrutura do repositorio

- `grafo.txt`: base inicial do grafo no formato exigido pelo enunciado.
- `src/`: codigo-fonte da aplicacao.
- `src/main.py`: menu principal e integracao das funcoes.
- `src/grafo.py`: estrutura do grafo e operacoes sobre vertices e arestas.
- `src/arquivo_grafo.py`: leitura, gravacao e exibicao do arquivo `grafo.txt`.
- `src/algoritmos.py`: conexidade, componentes fortemente conexas, grafo reduzido e cadeia de recomendacao.
- `src/interface.py`: apresentacao do menu e funcoes auxiliares de entrada e saida.
- `docs/`: materiais de apoio para entrega, relatorio e testes.
- `exemplos/`: exemplo textual da saida do menu.

## Como executar

1. Abrir o terminal na raiz do repositorio.
2. Executar:

```bash
python src/main.py
```

Se o comando `python` nao estiver disponivel, basta usar o executavel equivalente do Python 3 instalado na maquina.

## Exemplo de uso

Um uso comum da aplicacao e:

1. Ler o arquivo `grafo.txt`.
2. Mostrar o grafo em lista de adjacencia.
3. Consultar a conexidade e o grafo reduzido.
4. Informar o id de um livro inicial e a quantidade maxima de recomendacoes para gerar a cadeia.

## ODS contemplados

### ODS 4 - Educacao de Qualidade

O projeto se relaciona com o ODS 4 por incentivar a descoberta de novas leituras e organizar recomendacoes de forma clara. Mesmo sendo um trabalho academico, a ideia pode ser aplicada em contextos de apoio a leitura, ampliando o contato com obras de diferentes estilos e series.

### ODS 10 - Reducao das Desigualdades

O BookLog tambem dialoga com o ODS 10 ao propor um mecanismo simples e transparente de recomendacao. Em vez de depender apenas de listas fechadas ou curadorias pouco visiveis, o grafo torna explicitas as relacoes entre livros e pode servir de base para indicacoes mais acessiveis.

## Situacao atual

O repositorio ja conta com uma base funcional para testes no terminal. O grafo inicial possui 85 vertices e 336 arestas, o menu esta operante e as funcionalidades principais do enunciado foram implementadas.

## Observacoes para a entrega

- Finalizar o relatorio no formato pedido pela disciplina.
- Registrar os prints dos testes do menu.
- Produzir a modelagem visual do grafo no Graph Online ou em ferramenta semelhante.
- Publicar o repositorio em modo publico no GitHub.
