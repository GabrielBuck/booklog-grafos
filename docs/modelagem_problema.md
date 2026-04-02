# Modelagem do problema BookLog

## Visao geral

O BookLog modela um sistema de recomendacao de livros usando grafos. A proposta central e representar como uma leitura pode levar a outra por afinidade de serie, genero, tom narrativo, comunidade leitora e popularidade.

## Vertices

Cada vertice representa um livro.

Cada vertice armazena:

- `id`: identificador numerico unico
- `titulo`: nome do livro

Exemplos de vertices do dominio:

- `0 "Jogos Vorazes"`
- `15 "A Selecao"`
- `45 "A Hipotese do Amor"`

## Arestas

Cada aresta direcionada representa uma recomendacao entre dois livros.

Cada aresta armazena:

- `origem`
- `destino`
- `peso`

Exemplo:

- `0 1 98`

Interpretacao: quem gostou de `Jogos Vorazes` recebe uma recomendacao forte para `Em Chamas`, com intensidade `98`.

## Pesos

O peso da aresta varia de 1 a 100 e representa a forca da recomendacao. Quanto maior o valor, mais forte e mais prioritaria e a sugestao.

## Direcionamento

O grafo e direcionado porque a recomendacao pode nao ser simetrica. Um livro pode encaminhar naturalmente o leitor para outro, sem que o retorno faca o mesmo sentido com a mesma intensidade.

## Ideia da cadeia infinita

A funcionalidade extra do projeto percorre o grafo a partir de um livro inicial e escolhe, a cada passo, a aresta de maior peso ainda disponivel para um vertice que ainda nao apareceu na cadeia. Isso gera uma trilha de leitura simples, didatica e coerente com o conceito de recomendacao sucessiva.

## Por que o tipo 6 foi escolhido

O tipo 6 foi escolhido porque o problema exige:

- orientacao nas recomendacoes
- peso nas arestas
- leitura simples do arquivo `grafo.txt`
- aderencia direta ao enunciado da disciplina

Assim, o tipo 6 representa corretamente o dominio do BookLog: um grafo orientado com peso na aresta.
