APROVACAO = 7.0
RECUPERACAO = 5.0
FREQUENCIA_MINIMA = 75.0


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto:
            return texto

        print("Erro: o nome não pode ficar vazio.")


def ler_numero(mensagem, minimo, maximo):
    while True:
        valor_digitado = input(mensagem).replace(",", ".").strip()

        try:
            valor = float(valor_digitado)

            if minimo <= valor <= maximo:
                return valor

            print(f"Erro: digite um valor entre {minimo} e {maximo}.")

        except ValueError:
            print("Erro: digite apenas números.")


def calcular_media(nota1, nota2):
    return (nota1 + nota2) / 2


def definir_situacao(media, frequencia):
    if frequencia < FREQUENCIA_MINIMA:
        return "Reprovado por falta"

    if media >= APROVACAO:
        return "Aprovado"

    if media >= RECUPERACAO:
        return "Recuperação"

    return "Reprovado por nota"


def definir_conceito(media):
    if media >= 9:
        return "Excelente"

    if media >= 7:
        return "Bom"

    if media >= 5:
        return "Regular"

    return "Insuficiente"


def exibir_resultado(nome, nota1, nota2, frequencia, media, conceito, situacao):
    print("\n===== RESULTADO DO ALUNO =====")
    print(f"Aluno: {nome}")
    print(f"Nota 1: {nota1:.1f}")
    print(f"Nota 2: {nota2:.1f}")
    print(f"Média: {media:.2f}")
    print(f"Frequência: {frequencia:.1f}%")
    print(f"Conceito: {conceito}")
    print(f"Situação: {situacao}")


def main():
    nome = ler_texto("Digite o nome do aluno: ")
    nota1 = ler_numero("Digite a primeira nota: ", 0, 10)
    nota2 = ler_numero("Digite a segunda nota: ", 0, 10)
    frequencia = ler_numero("Digite a frequência do aluno em %: ", 0, 100)

    media = calcular_media(nota1, nota2)
    situacao = definir_situacao(media, frequencia)
    conceito = definir_conceito(media)

    exibir_resultado(nome, nota1, nota2, frequencia, media, conceito, situacao)


if __name__ == "__main__":
    main()
