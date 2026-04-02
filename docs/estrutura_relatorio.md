# Estrutura sugerida para o relatorio

## Capa

- Universidade Presbiteriana Mackenzie
- Disciplina: Teoria dos Grafos - Turma 6G
- Titulo: BookLog - Sistema de Recomendacao de Livros por Grafos
- Integrantes:
  - Gabriel Nottoli Buck - RA 10425384
  - Julia Andrade - RA 10427828
- Entrega: 02/04/2026

## 1. Introducao

Apresentar o tema do trabalho, a disciplina e a ideia geral do BookLog. Vale explicar logo no inicio que a aplicacao usa um grafo direcionado com pesos para representar recomendacoes de livros e que o foco do trabalho e mostrar como esse tipo de estrutura pode modelar um problema real.

## 2. Descricao detalhada do problema

Descrever como leitores costumam escolher novas obras a partir de afinidade de genero, continuacao de serie, temas parecidos e influencia de comunidades leitoras. O texto desta secao deve mostrar por que esse comportamento pode ser transformado em vertices, arestas e pesos.

Sugestoes de subsecoes:

- 2.1 Contexto do problema
- 2.2 Relevancia pratica
- 2.3 Recorte escolhido para a base de livros
- 2.4 Justificativa para o uso de grafos

## 3. Modelagem do grafo

Explicar de forma objetiva como o problema foi modelado:

- cada livro corresponde a um vertice;
- cada recomendacao corresponde a uma aresta direcionada;
- o peso da aresta indica a intensidade da recomendacao;
- o arquivo `grafo.txt` segue o formato pedido no enunciado;
- a implementacao usa lista de adjacencia.

Subsecoes sugeridas:

- 3.1 Definicao dos vertices
- 3.2 Definicao das arestas
- 3.3 Interpretacao dos pesos
- 3.4 Tipo do grafo adotado (tipo 6)
- 3.5 Estrutura de dados escolhida: lista de adjacencia
- 3.6 Imagem do grafo no Graph Online

## 4. ODS contemplados e justificativa

Indicar os ODS escolhidos e justificar de forma curta, sem exagero. Neste trabalho, os mais coerentes sao o ODS 4, por incentivar o acesso orientado a leitura, e o ODS 10, pela ideia de tornar a descoberta de obras mais clara e acessivel.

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

Descrever os testes manuais executados no terminal, sempre relacionando cada cenario a uma opcao do menu. Aqui entram os prints, os resultados observados e eventuais erros tratados durante a implementacao.

Subsecoes sugeridas:

- 6.1 Metodologia de teste
- 6.2 Prints das opcoes do menu
- 6.3 Dois cenarios por opcao
- 6.4 Principais resultados observados

## 7. Conclusao

Retomar o problema, resumir a modelagem adotada e comentar brevemente o que foi entregue: leitura e gravacao do grafo, manipulacao pelo menu, analise de conexidade e cadeia de recomendacao.

## Apendice

- Incluir o link do repositorio GitHub publico.
- Se houver material complementar, incluir tambem o link da apresentacao ou do video.
