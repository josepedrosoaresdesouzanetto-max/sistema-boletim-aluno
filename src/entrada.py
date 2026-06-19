from src.modelos import Aluno
from src.avaliacao import validar_frequencia, validar_nome, validar_nota


def converter_para_float(valor: str) -> float:
    """Converte textos numericos com ponto ou virgula para float."""
    valor_normalizado = valor.strip().replace(",", ".")

    try:
        return float(valor_normalizado)
    except ValueError as erro:
        raise ValueError("Digite um numero valido.") from erro


def solicitar_texto_obrigatorio(mensagem: str) -> str:
    """Solicita um texto ate que ele seja valido."""
    while True:
        try:
            return validar_nome(input(mensagem))
        except ValueError as erro:
            print(f"Erro: {erro}")


def solicitar_nota(mensagem: str) -> float:
    """Solicita uma nota ate que ela seja valida."""
    while True:
        try:
            nota = converter_para_float(input(mensagem))
            return validar_nota(nota)
        except ValueError as erro:
            print(f"Erro: {erro}")


def solicitar_frequencia(mensagem: str) -> float:
    """Solicita a frequencia ate que ela seja valida."""
    while True:
        try:
            frequencia = converter_para_float(input(mensagem))
            return validar_frequencia(frequencia)
        except ValueError as erro:
            print(f"Erro: {erro}")


def solicitar_aluno() -> Aluno:
    """Coleta pelo terminal os dados de um unico aluno."""
    nome = solicitar_texto_obrigatorio("Nome do aluno: ")
    primeira_nota = solicitar_nota("Primeira nota: ")
    segunda_nota = solicitar_nota("Segunda nota: ")
    frequencia = solicitar_frequencia("Frequencia (%): ")

    return Aluno(
        nome=nome,
        primeira_nota=primeira_nota,
        segunda_nota=segunda_nota,
        frequencia=frequencia,
    )
