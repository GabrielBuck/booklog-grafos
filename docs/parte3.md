# Parte 3 - Tecnicas aplicadas

## Objetivo

Esta etapa complementa a aplicacao da Parte 2 com tecnicas de Teoria dos Grafos para analisar caracteristicas do problema modelado. A solucao principal continua sendo a cadeia de recomendacao, agora acompanhada de analises que ajudam a interpretar a estrutura do grafo.

## Funcionalidade principal

A opcao `k` gera uma cadeia de recomendacao a partir de um livro inicial. Em cada etapa, o programa escolhe a aresta de maior peso para um livro ainda nao visitado. A cadeia termina quando atinge o limite informado ou quando nao existe mais recomendacao sem repeticao.

## Tecnicas implementadas

As opcoes `l`, `m`, `n` e `o` atendem ao pedido de investigar caracteristicas do grafo:

- `l) Analisar graus dos vertices`: calcula grau de entrada, grau de saida, grau total, medias e ranking dos livros mais conectados.
- `m) Aplicar coloracao gulosa`: aplica coloracao no grafo subjacente nao orientado e valida se vertices adjacentes ficaram com cores diferentes.
- `n) Verificar propriedades eulerianas`: verifica conectividade fraca dos vertices relevantes e compara graus de entrada e saida.
- `o) Investigar caminho hamiltoniano`: usa uma heuristica gulosa para tentar construir um caminho que visite todos os vertices uma unica vez.

## Resumo das analises

A opcao `p` reune os principais resultados em uma saida curta: tamanho do grafo, conexidade, quantidade de componentes, maiores graus, cores usadas, propriedades eulerianas e maior caminho encontrado pela heuristica hamiltoniana.

## Observacao sobre a investigacao hamiltoniana

A opcao hamiltoniana nao faz uma busca exaustiva, pois o grafo tem 85 vertices e esse tipo de busca seria pesado. O resultado deve ser interpretado como uma tentativa heuristica, nao como prova matematica de existencia ou inexistencia.
