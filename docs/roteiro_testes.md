# Roteiro de testes manuais

## a) Ler dados do arquivo grafo.txt

1. Executar a aplicacao e escolher `a`.
   Resultado esperado: mensagem com quantidade de vertices e arestas carregados.
2. Renomear temporariamente `grafo.txt` e escolher `a`.
   Resultado esperado: mensagem de erro informando arquivo inexistente.

## b) Gravar dados no arquivo grafo.txt

1. Ler o arquivo com `a` e em seguida gravar com `b`.
   Resultado esperado: mensagem de gravacao bem-sucedida.
2. Inserir um novo vertice, gravar com `b` e abrir o conteudo com `g`.
   Resultado esperado: novo vertice aparecendo no arquivo.

## c) Inserir vertice

1. Inserir um vertice com id novo e titulo valido.
   Resultado esperado: vertice criado com sucesso.
2. Tentar inserir um vertice com id ja existente.
   Resultado esperado: mensagem de erro sobre duplicidade.

## d) Inserir aresta

1. Inserir uma aresta entre dois vertices existentes.
   Resultado esperado: aresta criada com peso informado.
2. Tentar inserir aresta com um vertice inexistente.
   Resultado esperado: mensagem de erro apropriada.

## e) Remover vertice

1. Remover um vertice existente.
   Resultado esperado: vertice removido e arestas associadas apagadas.
2. Tentar remover um vertice inexistente.
   Resultado esperado: mensagem de erro apropriada.

## f) Remover aresta

1. Remover uma aresta existente.
   Resultado esperado: aresta removida com sucesso.
2. Tentar remover uma aresta inexistente.
   Resultado esperado: mensagem de erro apropriada.

## g) Mostrar conteudo do arquivo

1. Ler o arquivo e escolher `g`.
   Resultado esperado: exibicao bruta do `grafo.txt`.
2. Alterar o grafo em memoria, gravar com `b` e escolher `g`.
   Resultado esperado: conteudo atualizado visivel para print.

## h) Mostrar grafo

1. Ler o arquivo e escolher `h`.
   Resultado esperado: lista de adjacencia completa e legivel.
2. Inserir um vertice sem arestas e escolher `h`.
   Resultado esperado: o vertice aparece com a indicacao de sem arestas de saida.

## i) Apresentar a conexidade do grafo e o reduzido

1. Ler o arquivo padrao e escolher `i`.
   Resultado esperado: categoria do grafo, lista de componentes e grafo reduzido textual.
2. Criar um grafo pequeno em memoria com poucos vertices desconectados e escolher `i`.
   Resultado esperado: classificacao mudando para C0.

## j) Encerrar a aplicacao

1. Escolher `j`.
   Resultado esperado: aplicacao encerrada sem erro.
2. Escolher uma opcao invalida e depois `j`.
   Resultado esperado: erro de opcao invalida e encerramento normal depois.

## k) Gerar cadeia de recomendacao de livros

1. Ler o arquivo e escolher `k` com um livro inicial conhecido.
   Resultado esperado: sequencia de recomendacoes com pesos.
2. Escolher `k` com id inexistente.
   Resultado esperado: mensagem de erro informando id invalido.

## l) Analisar graus dos vertices

1. Ler o arquivo e escolher `l`.
   Resultado esperado: maiores graus, medias e top 10 vertices por grau total.
2. Inserir um vertice sem arestas e escolher `l`.
   Resultado esperado: o vertice nao interfere nos maiores graus e aparece com grau zero na estrutura do grafo.

## m) Aplicar coloracao gulosa

1. Ler o arquivo e escolher `m`.
   Resultado esperado: quantidade de cores usadas e grupos por cor.
2. Conferir a linha de validacao.
   Resultado esperado: nenhuma inconsistencia entre vertices adjacentes.

## n) Verificar propriedades eulerianas

1. Ler o arquivo e escolher `n`.
   Resultado esperado: indicacao sobre circuito e percurso euleriano.
2. Conferir a lista de vertices desequilibrados.
   Resultado esperado: vertices com diferenca entre entrada e saida aparecem com seus graus.

## o) Investigar caminho hamiltoniano

1. Ler o arquivo e escolher `o`.
   Resultado esperado: maior caminho encontrado pela heuristica.
2. Conferir a observacao final.
   Resultado esperado: a saida deixa claro que a heuristica nao prova inexistencia.

## p) Gerar resumo das analises do grafo

1. Ler o arquivo e escolher `p`.
   Resultado esperado: resumo curto com tamanho do grafo, conexidade, graus, coloracao, propriedades eulerianas e caminho hamiltoniano.
2. Usar a saida para print do relatorio ou video.
   Resultado esperado: informacoes principais reunidas em uma tela objetiva.
