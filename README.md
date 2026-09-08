# Sistema de Boletim do Aluno

Aplicação de terminal em Python que recebe duas notas e a frequência de um aluno, valida as entradas e aplica regras para calcular média, conceito e situação final.

## Objetivo

Este é um projeto de fundamentos de programação. Ele demonstra organização em funções, validação de dados e implementação de regras de negócio simples, sem banco de dados ou interface gráfica.

## Regras aplicadas

| Critério | Situação |
| --- | --- |
| Frequência abaixo de 75% | Reprovado por falta |
| Média a partir de 7 e frequência suficiente | Aprovado |
| Média a partir de 5 e abaixo de 7 | Recuperação |
| Média abaixo de 5 e frequência suficiente | Reprovado por nota |

O conceito é definido pela média:

| Média | Conceito |
| --- | --- |
| 9,0 a 10,0 | Excelente |
| 7,0 a 8,9 | Bom |
| 5,0 a 6,9 | Regular |
| 0,0 a 4,9 | Insuficiente |

## Funcionalidades

- valida nome vazio;
- aceita números com vírgula ou ponto;
- restringe notas ao intervalo de 0 a 10;
- restringe frequência ao intervalo de 0% a 100%;
- calcula média, conceito e situação;
- apresenta um resumo formatado no terminal.

## Estrutura

```text
sistema-boletim-aluno/
|-- Aula.py
|-- .gitignore
`-- README.md
```

O código usa apenas a biblioteca padrão do Python e não requer instalação de dependências.

## Como executar

```bash
git clone https://github.com/josepedrosoaresdesouzanetto-max/sistema-boletim-aluno.git
cd sistema-boletim-aluno
python Aula.py
```

Também é possível usar `py Aula.py` no Windows ou `python3 Aula.py` em sistemas que adotam esse comando.

## Exemplo

```text
Digite o nome do aluno: Ana
Digite a primeira nota: 8
Digite a segunda nota: 9
Digite a frequência do aluno em %: 90

===== RESULTADO DO ALUNO =====
Aluno: Ana
Nota 1: 8.0
Nota 2: 9.0
Média: 8.50
Frequência: 90.0%
Conceito: Bom
Situação: Aprovado
```

## Limitações

- Processa um aluno por execução.
- Não persiste os dados.
- Não possui testes automatizados.
- Foi criado para demonstrar fundamentos; não é um sistema acadêmico completo.

## Autor

Desenvolvido por [José Pedro Netto](https://github.com/josepedrosoaresdesouzanetto-max).
