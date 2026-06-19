# AGENTS.md

## Objetivo do projeto

Este projeto implementa um sistema de boletim academico em Python para avaliar um unico aluno por execucao. O sistema calcula media, conceito e situacao final com base em duas notas e na frequencia informada.

## Como executar

No diretorio raiz do projeto, execute:

```bash
python main.py
```

Em alguns ambientes Linux ou macOS, pode ser necessario usar:

```bash
python3 main.py
```

## Como testar

Execute os testes automatizados com `unittest`:

```bash
python -m unittest discover
```

Ou, em Linux/macOS:

```bash
python3 -m unittest discover
```

## Padroes de codigo

- Use Python puro e biblioteca padrao.
- Mantenha type hints nas funcoes.
- Use dataclasses para estruturas de dados principais.
- Separe responsabilidades por modulo.
- Prefira funcoes pequenas, claras e bem nomeadas.
- Mantenha regras de negocio em constantes quando fizer sentido.
- Escreva testes com `unittest`.

## Restricoes

- Nao criar banco de dados.
- Nao criar interface grafica.
- Nao adicionar bibliotecas externas obrigatorias.
- Nao alterar o escopo para multiplos alunos sem autorizacao.
- Nao misturar entrada de dados, regra de negocio e exibicao no mesmo arquivo.

## Regra sobre Git e GitHub

Nao faca push sem autorizacao explicita do usuario.

Nao use `--force` em comandos Git.

Antes de criar repositorio remoto ou fazer push, confirme:

```bash
gh --version
gh auth status
```

A conta correta deve ser:

```text
josepedrosoaresdesouzanetto-max
```

Se o GitHub CLI nao estiver instalado, se a autenticacao falhar ou se a conta logada for diferente, pare antes do push e explique o que falta configurar.
