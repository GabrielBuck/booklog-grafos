# BookLog - Sistema de Recomendacao de Livros por Grafos

## Disciplina

Teoria dos Grafos - Turma 6G  
Universidade Presbiteriana Mackenzie

## Integrantes

- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828

## Visao geral do projeto

O BookLog e um projeto academico que modela um sistema de recomendacao de livros por meio de grafos direcionados ponderados. A proposta parte da ideia de consumo continuo de conteudo, semelhante a feeds infinitos, em que cada interacao conduz o usuario para uma nova sugestao. No contexto do projeto, essa logica foi adaptada para o dominio literario, permitindo representar livros e recomendacoes de forma estruturada e analisavel.

A aplicacao foi desenvolvida para execucao em terminal, com foco em clareza, legibilidade e aderencia ao enunciado da disciplina. Alem da manipulacao do grafo em memoria, o sistema tambem permite persistir os dados em arquivo texto e aplicar analises de conexidade e recomendacao encadeada.

## Problema abordado

Leitores geralmente escolhem novas obras com base em afinidade de genero, continuacao de series, interesse tematico, influencias de comunidades leitoras e similaridade percebida entre livros. Essas relacoes nem sempre sao simetricas: um livro pode sugerir naturalmente a leitura de outro, sem que o caminho inverso tenha a mesma forca.

O projeto busca representar esse comportamento como um grafo, no qual recomendacoes entre livros sao modeladas como relacoes direcionadas com pesos. A partir dessa estrutura, o BookLog consegue armazenar uma base literaria coerente e produzir cadeias de recomendacao, mostrando como a teoria dos grafos pode ser aplicada a um problema real de descoberta de leitura.

## Modelagem em grafo

- Vertices: representam livros do acervo modelado.
- Arestas direcionadas: representam recomendacoes entre livros.
- Pesos: representam a forca da recomendacao em uma escala de 1 a 100.
- Tipo do grafo: tipo 6, isto e, grafo orientado com peso na aresta.

Cada vertice possui identificador numerico e titulo do livro. Cada aresta registra origem, destino e peso. A implementacao utiliza lista de adjacencia com dicionarios, o que favorece simplicidade, legibilidade e manipulacao direta dos dados durante a execucao da aplicacao.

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

- `README.md`: apresentacao geral do projeto, modelagem, execucao e observacoes de entrega.
- `grafo.txt`: base inicial do grafo no formato exigido pela disciplina.
- `requirements.txt`: arquivo simples de referencia, sem dependencias externas obrigatorias.
- `src/`: codigo-fonte principal da aplicacao.
- `src/main.py`: ponto de entrada e integracao do menu.
- `src/grafo.py`: classe do grafo com vertices e lista de adjacencia.
- `src/arquivo_grafo.py`: leitura, gravacao e exibicao do arquivo `grafo.txt`.
- `src/algoritmos.py`: algoritmos de busca, conexidade, componentes fortemente conexas, grafo reduzido e cadeia de recomendacao.
- `src/interface.py`: organizacao das mensagens e entradas do terminal.
- `docs/`: documentacao de apoio para entrega, relatorio e testes.
- `exemplos/`: exemplo textual da aparencia do menu no terminal.

## Como executar

1. Abrir um terminal na raiz do projeto.
2. Executar o comando:

```bash
python src/main.py
```

Caso o comando `python` nao esteja disponivel no ambiente, deve-se utilizar o executavel equivalente do Python 3 configurado na maquina.

## Exemplo de uso

Ao iniciar a aplicacao, o usuario visualiza um menu textual com as opcoes de manipulacao do grafo. O fluxo mais comum consiste em carregar o arquivo `grafo.txt`, visualizar a lista de adjacencia, consultar a conexidade do grafo e, por fim, gerar uma cadeia de recomendacao a partir do id de um livro inicial e de uma quantidade maxima de recomendacoes desejada.

## ODS contemplados

### ODS 4 - Educacao de Qualidade

O BookLog se relaciona com o ODS 4 ao incentivar o acesso orientado a leitura e a descoberta de novas obras. Ao estruturar recomendacoes de forma compreensivel e navegavel, o projeto contribui para a ampliacao de repertorio literario e para o uso da tecnologia como apoio a experiencias educacionais e culturais baseadas em livros.

### ODS 10 - Reducao das Desigualdades

O projeto tambem dialoga com o ODS 10 ao propor uma forma simples e transparente de organizacao de recomendacoes, reduzindo barreiras de acesso a sugestoes de leitura por afinidade. Em um contexto mais amplo, a modelagem pode servir de base para sistemas que promovam descoberta mais democratica de obras, sem depender exclusivamente de curadorias opacas ou de alto custo.

## Situacao atual do projeto

O projeto ja possui uma base funcional completa para manipulacao do grafo, leitura e gravacao de arquivo, exibicao em terminal, analise de conexidade e geracao de cadeia de recomendacao. Essa estrutura permite executar testes, produzir prints para o relatorio e evoluir o sistema com refinamentos finais de apresentacao e documentacao.

## Observacoes para a entrega

- Elaborar e revisar o relatorio final no template da disciplina.
- Registrar prints de testes das opcoes do menu.
- Produzir a modelagem visual do grafo no Graph Online ou em ferramenta similar.
- Publicar o repositorio em um GitHub publico, conforme exigencia do enunciado.
