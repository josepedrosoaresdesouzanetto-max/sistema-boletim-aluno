from dataclasses import dataclass


@dataclass(frozen=True)
class Aluno:
    """Representa os dados informados para avaliar um aluno."""

    nome: str
    primeira_nota: float
    segunda_nota: float
    frequencia: float


@dataclass(frozen=True)
class ResultadoAvaliacao:
    """Representa o resultado final da avaliacao academica."""

    aluno: Aluno
    media: float
    conceito: str
    situacao: str
