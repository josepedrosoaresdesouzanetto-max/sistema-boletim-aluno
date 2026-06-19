from src.modelos import Aluno, ResultadoAvaliacao

NOTA_MINIMA = 0.0
NOTA_MAXIMA = 10.0
FREQUENCIA_MINIMA = 0.0
FREQUENCIA_MAXIMA = 100.0
FREQUENCIA_MINIMA_APROVACAO = 75.0
MEDIA_APROVACAO = 7.0
MEDIA_RECUPERACAO = 5.0

CONCEITO_EXCELENTE = "Excelente"
CONCEITO_BOM = "Bom"
CONCEITO_REGULAR = "Regular"
CONCEITO_INSUFICIENTE = "Insuficiente"

SITUACAO_APROVADO = "Aprovado"
SITUACAO_RECUPERACAO = "Recuperacao"
SITUACAO_REPROVADO_NOTA = "Reprovado por nota"
SITUACAO_REPROVADO_FALTA = "Reprovado por falta"


def calcular_media(primeira_nota: float, segunda_nota: float) -> float:
    """Calcula a media simples entre duas notas."""
    return round((primeira_nota + segunda_nota) / 2, 1)


def definir_conceito(media: float) -> str:
    """Define o conceito textual de acordo com a media."""
    if media >= 9.0:
        return CONCEITO_EXCELENTE
    if media >= 7.0:
        return CONCEITO_BOM
    if media >= 5.0:
        return CONCEITO_REGULAR
    return CONCEITO_INSUFICIENTE


def definir_situacao(media: float, frequencia: float) -> str:
    """Define a situacao final considerando frequencia e media."""
    if frequencia < FREQUENCIA_MINIMA_APROVACAO:
        return SITUACAO_REPROVADO_FALTA
    if media >= MEDIA_APROVACAO:
        return SITUACAO_APROVADO
    if media >= MEDIA_RECUPERACAO:
        return SITUACAO_RECUPERACAO
    return SITUACAO_REPROVADO_NOTA


def avaliar_aluno(aluno: Aluno) -> ResultadoAvaliacao:
    """Avalia um aluno e devolve media, conceito e situacao final."""
    media = calcular_media(aluno.primeira_nota, aluno.segunda_nota)
    conceito = definir_conceito(media)
    situacao = definir_situacao(media, aluno.frequencia)

    return ResultadoAvaliacao(
        aluno=aluno,
        media=media,
        conceito=conceito,
        situacao=situacao,
    )


def validar_nome(nome: str) -> str:
    """Valida e normaliza o nome do aluno."""
    nome_tratado = nome.strip()

    if not nome_tratado:
        raise ValueError("O nome do aluno nao pode ficar vazio.")

    return nome_tratado


def validar_nota(nota: float) -> float:
    """Valida se a nota esta dentro do intervalo permitido."""
    if nota < NOTA_MINIMA:
        raise ValueError("A nota nao pode ser menor que 0.")
    if nota > NOTA_MAXIMA:
        raise ValueError("A nota nao pode ser maior que 10.")

    return nota


def validar_frequencia(frequencia: float) -> float:
    """Valida se a frequencia esta dentro do intervalo permitido."""
    if frequencia < FREQUENCIA_MINIMA:
        raise ValueError("A frequencia nao pode ser menor que 0%.")
    if frequencia > FREQUENCIA_MAXIMA:
        raise ValueError("A frequencia nao pode ser maior que 100%.")

    return frequencia
