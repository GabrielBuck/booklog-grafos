"""
Projeto: BookLog
Disciplina: Teoria dos Grafos - Turma 6G
Integrantes:
- Gabriel Nottoli Buck - RA 10425384
- Julia Andrade - RA 10427828
Arquivo: interface.py
Descricao: Funcoes de apoio para entrada e saida no terminal.
Historico:
- 2026-04-01 | Gabriel Nottoli Buck e Julia Andrade | Criacao inicial da interface textual.
- 2026-04-02 | Gabriel Nottoli Buck e Julia Andrade | Revisao final do menu e das mensagens exibidas.
- 2026-05-25 | Gabriel Nottoli Buck e Julia Andrade | Revisao final para a Parte 3.
"""

from __future__ import annotations

from pathlib import Path


def exibir_titulo() -> str:
    return "\n".join(
        [
            "=" * 70,
            "BOOKLOG - SISTEMA DE RECOMENDACAO DE LIVROS POR GRAFOS",
            "=" * 70,
        ]
    )


def exibir_menu(caminho_grafo: str) -> str:
    nome_arquivo = Path(caminho_grafo).name or "grafo.txt"
    return "\n".join(
        [
            exibir_titulo(),
            f"Arquivo padrao: {nome_arquivo}",
            "",
            "a) Ler dados do arquivo grafo.txt",
            "b) Gravar dados no arquivo grafo.txt",
            "c) Inserir vertice",
            "d) Inserir aresta",
            "e) Remover vertice",
            "f) Remover aresta",
            "g) Mostrar conteudo do arquivo",
            "h) Mostrar grafo",
            "i) Apresentar a conexidade do grafo e o reduzido",
            "j) Encerrar a aplicacao",
            "k) Gerar cadeia de recomendacao",
            "l) Analisar graus dos vertices",
            "m) Aplicar coloracao gulosa",
            "n) Verificar propriedades eulerianas",
            "o) Investigar caminho hamiltoniano",
            "p) Gerar resumo das analises do grafo",
            "",
            "Escolha uma opcao:",
        ]
    )


def ler_inteiro(mensagem: str) -> int:
    valor = input(mensagem).strip()
    try:
        return int(valor)
    except ValueError as erro:
        raise ValueError("Digite um numero inteiro valido.") from erro


def ler_texto(mensagem: str) -> str:
    valor = input(mensagem).strip()
    if not valor:
        raise ValueError("O texto informado nao pode ser vazio.")
    return valor


def exibir_mensagem(mensagem: str) -> None:
    print("\n" + mensagem + "\n")


def exibir_bloco(titulo: str, conteudo: str) -> None:
    print(f"\n{titulo}")
    print("-" * len(titulo))
    print(conteudo)
    print()
