from src.avaliacao import avaliar_aluno
from src.entrada import solicitar_aluno
from src.relatorio import formatar_relatorio


def main() -> None:
    """Executa o fluxo principal do sistema."""
    print("Sistema de Boletim Academico")
    print("Informe os dados de um aluno para avaliacao.\n")

    aluno = solicitar_aluno()
    resultado = avaliar_aluno(aluno)

    print(formatar_relatorio(resultado))


if __name__ == "__main__":
    main()
