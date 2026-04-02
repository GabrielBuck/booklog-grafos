# Modelagem do problema - BookLog

## Visao geral

O BookLog representa recomendacoes de leitura por meio de um grafo. A ideia e mostrar como livros podem se conectar por afinidade de serie, genero, tema ou interesse recorrente entre leitores.

## Vertices

Cada vertice representa um livro e armazena:

- `id`: identificador numerico unico
- `titulo`: nome do livro

Exemplos de vertices do dominio:

- `0 "Jogos Vorazes"`
- `15 "A Selecao"`
- `45 "A Hipotese do Amor"`

## Arestas

Cada aresta direcionada representa uma recomendacao entre dois livros e armazena:

- `origem`
- `destino`
- `peso`

Exemplo:

- `0 1 98`

Interpretacao: quem gostou de `Jogos Vorazes` recebe uma recomendacao forte para `Em Chamas`, com peso `98`.

## Pesos

O peso da aresta varia de 1 a 100 e representa a forca da recomendacao. Quanto maior o valor, maior a prioridade daquela sugestao.

## Direcionamento

O grafo e direcionado porque a recomendacao nem sempre e simetrica. Um livro pode levar naturalmente a outro, sem que o caminho inverso tenha o mesmo sentido ou a mesma intensidade.

## Cadeia de recomendacao

A funcionalidade extra percorre o grafo a partir de um livro inicial e escolhe, a cada passo, a aresta de maior peso ainda disponivel para um vertice que ainda nao apareceu na cadeia. O resultado e uma sequencia de recomendacoes encadeadas sem repeticao imediata de livros.

## Por que o tipo 6 foi escolhido

O tipo 6 foi escolhido porque o problema exige:

- orientacao nas recomendacoes
- peso nas arestas
- leitura simples do arquivo `grafo.txt`
- aderencia direta ao enunciado da disciplina

Assim, o tipo 6 representa corretamente o BookLog como um grafo orientado com peso na aresta.
