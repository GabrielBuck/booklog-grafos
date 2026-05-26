"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: main.py
Descricao: Ponto de entrada da aplicacao de console do BookLog.
Historico:
- 2026-04-01 | Gabriel Nottoli Buck e Julia Andrade | Criacao inicial do menu executavel.
- 2026-04-02 | Gabriel Nottoli Buck e Julia Andrade | Revisao final do fluxo principal e das mensagens.
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations

from algoritmos import (
    classificar_conexidade,
    componentes_fortemente_conexas,
    gerar_cadeia_recomendacao,
    grafo_reduzido_textual,
)
from analises import (
    formatar_analise_graus,
    formatar_coloracao,
    formatar_euleriano,
    formatar_hamiltoniano,
    gerar_resumo_analises,
)
from arquivo_grafo import caminho_padrao_grafo, gravar_grafo_txt, ler_grafo_txt, mostrar_conteudo_arquivo
from grafo import Grafo
from interface import exibir_bloco, exibir_menu, exibir_mensagem, ler_inteiro, ler_texto


def main() -> None:
    caminho_grafo = caminho_padrao_grafo()
    grafo = Grafo()

    while True:
        print(exibir_menu(str(caminho_grafo)))
        opcao = input("> ").strip().lower()

        try:
            if opcao == "a":
                grafo = ler_grafo_txt(caminho_grafo)
                exibir_mensagem(
                    f"Grafo carregado com sucesso. Vertices: {len(grafo.vertices)} | "
                    f"Arestas: {len(grafo.obter_arestas())}"
                )

            elif opcao == "b":
                gravar_grafo_txt(grafo, caminho_grafo)
                exibir_mensagem("Grafo gravado com sucesso no arquivo grafo.txt.")

            elif opcao == "c":
                vertice_id = ler_inteiro("Informe o id do livro: ")
                titulo = ler_texto("Informe o titulo do livro: ")
                grafo.inserir_vertice(vertice_id, titulo)
                exibir_mensagem(f'Livro "{titulo}" inserido com sucesso.')

            elif opcao == "d":
                origem = ler_inteiro("Informe o id do livro de origem: ")
                destino = ler_inteiro("Informe o id do livro de destino: ")
                peso = ler_inteiro("Informe o peso da recomendacao (1 a 100): ")
                grafo.inserir_aresta(origem, destino, peso)
                exibir_mensagem(f"Aresta {origem} -> {destino} inserida com peso {peso}.")

            elif opcao == "e":
                vertice_id = ler_inteiro("Informe o id do vertice a remover: ")
                titulo = grafo.obter_titulo(vertice_id)
                grafo.remover_vertice(vertice_id)
                exibir_mensagem(f'Vertice {vertice_id} "{titulo}" removido com sucesso.')

            elif opcao == "f":
                origem = ler_inteiro("Informe o id do vertice de origem: ")
                destino = ler_inteiro("Informe o id do vertice de destino: ")
                grafo.remover_aresta(origem, destino)
                exibir_mensagem(f"Aresta {origem} -> {destino} removida com sucesso.")

            elif opcao == "g":
                conteudo = mostrar_conteudo_arquivo(caminho_grafo)
                exibir_bloco("Conteudo bruto do arquivo grafo.txt", conteudo)

            elif opcao == "h":
                exibir_bloco("Grafo em memoria", grafo.mostrar_grafo())

            elif opcao == "i":
                classificacao = classificar_conexidade(grafo)
                componentes = componentes_fortemente_conexas(grafo)
                resumo_componentes = [
                    f"Categoria: {classificacao['categoria']}",
                    f"Descricao: {classificacao['descricao']}",
                    f"Quantidade de componentes fortemente conexas: {len(componentes)}",
                ]
                for indice, componente in enumerate(componentes, start=1):
                    livros = ", ".join(f'{vertice} "{grafo.obter_titulo(vertice)}"' for vertice in componente)
                    resumo_componentes.append(f"Componente {indice}: {livros}")
                exibir_bloco("Conexidade do grafo", "\n".join(resumo_componentes))
                exibir_bloco("Representacao textual do grafo reduzido", grafo_reduzido_textual(grafo, componentes))

            elif opcao == "j":
                exibir_mensagem("Aplicacao encerrada.")
                break

            elif opcao == "k":
                livro_inicial = ler_inteiro("Informe o id do livro inicial: ")
                limite = ler_inteiro("Informe a quantidade maxima de recomendacoes: ")
                resultado = gerar_cadeia_recomendacao(grafo, livro_inicial, limite)
                linhas = [
                    f'Livro inicial: {resultado["livro_inicial_id"]} "{resultado["livro_inicial_titulo"]}"'
                ]
                if not resultado["etapas"]:
                    linhas.append("Nenhuma recomendacao disponivel sem repetir vertices.")
                else:
                    for posicao, etapa in enumerate(resultado["etapas"], start=1):
                        linhas.append(
                            f'{posicao}. {etapa["origem_id"]} "{etapa["origem_titulo"]}" -> '
                            f'{etapa["destino_id"]} "{etapa["destino_titulo"]}" '
                            f'[peso {etapa["peso"]}]'
                        )
                linhas.append(f'Encerramento: {resultado["motivo_encerramento"]}')
                exibir_bloco("Cadeia de recomendacao", "\n".join(linhas))

            elif opcao == "l":
                exibir_bloco("Analise de graus", formatar_analise_graus(grafo))

            elif opcao == "m":
                exibir_bloco("Coloracao gulosa", formatar_coloracao(grafo))

            elif opcao == "n":
                exibir_bloco("Propriedades eulerianas", formatar_euleriano(grafo))

            elif opcao == "o":
                exibir_bloco("Investigacao hamiltoniana", formatar_hamiltoniano(grafo))

            elif opcao == "p":
                exibir_bloco("Resumo das analises", gerar_resumo_analises(grafo))

            else:
                exibir_mensagem("Opcao invalida. Tente novamente.")

        except FileNotFoundError as erro:
            exibir_mensagem(str(erro))
        except ValueError as erro:
            exibir_mensagem(f"Erro: {erro}")


if __name__ == "__main__":
    main()
