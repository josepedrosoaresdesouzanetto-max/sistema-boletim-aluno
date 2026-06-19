from src.modelos import ResultadoAvaliacao


def formatar_relatorio(resultado: ResultadoAvaliacao) -> str:
    """Monta o relatorio final da avaliacao academica."""
    aluno = resultado.aluno

    return (
        "\n"
        "========================================\n"
        "        RELATORIO FINAL DO ALUNO        \n"
        "========================================\n"
        f"Nome: {aluno.nome}\n"
        f"Primeira nota: {aluno.primeira_nota:.1f}\n"
        f"Segunda nota: {aluno.segunda_nota:.1f}\n"
        f"Frequencia: {aluno.frequencia:.1f}%\n"
        "----------------------------------------\n"
        f"Media: {resultado.media:.1f}\n"
        f"Conceito: {resultado.conceito}\n"
        f"Situacao final: {resultado.situacao}\n"
        "========================================"
    )
