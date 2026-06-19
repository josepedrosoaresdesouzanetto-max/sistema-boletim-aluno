import unittest

from src.modelos import Aluno
from src.avaliacao import (
    CONCEITO_BOM,
    CONCEITO_EXCELENTE,
    CONCEITO_INSUFICIENTE,
    CONCEITO_REGULAR,
    SITUACAO_APROVADO,
    SITUACAO_RECUPERACAO,
    SITUACAO_REPROVADO_FALTA,
    SITUACAO_REPROVADO_NOTA,
    avaliar_aluno,
    calcular_media,
    definir_conceito,
    definir_situacao,
    validar_frequencia,
    validar_nome,
    validar_nota,
)
from src.entrada import converter_para_float


class TestAvaliacao(unittest.TestCase):
    def test_calcula_media(self) -> None:
        self.assertEqual(calcular_media(8.0, 6.0), 7.0)

    def test_conceito_excelente(self) -> None:
        self.assertEqual(definir_conceito(9.0), CONCEITO_EXCELENTE)

    def test_conceito_bom(self) -> None:
        self.assertEqual(definir_conceito(8.9), CONCEITO_BOM)

    def test_conceito_regular(self) -> None:
        self.assertEqual(definir_conceito(6.9), CONCEITO_REGULAR)

    def test_conceito_insuficiente(self) -> None:
        self.assertEqual(definir_conceito(4.9), CONCEITO_INSUFICIENTE)

    def test_situacao_aprovado(self) -> None:
        self.assertEqual(definir_situacao(7.0, 75.0), SITUACAO_APROVADO)

    def test_situacao_recuperacao(self) -> None:
        self.assertEqual(definir_situacao(5.0, 75.0), SITUACAO_RECUPERACAO)

    def test_situacao_reprovado_por_nota(self) -> None:
        self.assertEqual(definir_situacao(4.9, 75.0), SITUACAO_REPROVADO_NOTA)

    def test_situacao_reprovado_por_falta(self) -> None:
        self.assertEqual(definir_situacao(10.0, 74.9), SITUACAO_REPROVADO_FALTA)

    def test_casos_limite_media_7_e_frequencia_75(self) -> None:
        aluno = Aluno("Ana", 7.0, 7.0, 75.0)
        resultado = avaliar_aluno(aluno)

        self.assertEqual(resultado.media, 7.0)
        self.assertEqual(resultado.conceito, CONCEITO_BOM)
        self.assertEqual(resultado.situacao, SITUACAO_APROVADO)

    def test_casos_limite_media_5(self) -> None:
        aluno = Aluno("Bruno", 5.0, 5.0, 75.0)
        resultado = avaliar_aluno(aluno)

        self.assertEqual(resultado.media, 5.0)
        self.assertEqual(resultado.conceito, CONCEITO_REGULAR)
        self.assertEqual(resultado.situacao, SITUACAO_RECUPERACAO)

    def test_caso_limite_frequencia_74_9(self) -> None:
        self.assertEqual(definir_situacao(10.0, 74.9), SITUACAO_REPROVADO_FALTA)

    def test_aceita_numero_com_virgula(self) -> None:
        self.assertEqual(converter_para_float("8,5"), 8.5)

    def test_rejeita_nome_vazio(self) -> None:
        with self.assertRaises(ValueError):
            validar_nome("   ")

    def test_rejeita_nota_menor_que_zero(self) -> None:
        with self.assertRaises(ValueError):
            validar_nota(-0.1)

    def test_rejeita_nota_maior_que_dez(self) -> None:
        with self.assertRaises(ValueError):
            validar_nota(10.1)

    def test_rejeita_frequencia_menor_que_zero(self) -> None:
        with self.assertRaises(ValueError):
            validar_frequencia(-0.1)

    def test_rejeita_frequencia_maior_que_cem(self) -> None:
        with self.assertRaises(ValueError):
            validar_frequencia(100.1)

    def test_rejeita_texto_no_lugar_de_numero(self) -> None:
        with self.assertRaises(ValueError):
            converter_para_float("abc")


if __name__ == "__main__":
    unittest.main()
