# Sistema Boletim Aluno

Sistema academico em Python para avaliar notas, frequencia, media, conceito e situacao final de um aluno pelo terminal.

## Descricao curta para GitHub

Sistema de boletim em Python para avaliar um aluno por execucao, com validacao de notas e frequencia, calculo de media, conceito, situacao final, testes automatizados com unittest e documentacao didatica.

## Descricao detalhada

O **Sistema Boletim Aluno** e um projeto de estudo criado para praticar fundamentos de Python, organizacao de codigo, validacao de entrada, testes automatizados, Git, GitHub e trabalho com branches.

O sistema roda no terminal, solicita os dados de um unico aluno, valida as informacoes digitadas, calcula a media, define o conceito e apresenta a situacao final do aluno em um relatorio formatado.

## Contexto da aula

Este projeto foi desenvolvido como uma evolucao de uma aula sobre:

- Python
- Git
- GitHub
- Branches
- Commits
- Push
- Pull Request
- Organizacao profissional de projetos

A ideia e transformar um exercicio simples de boletim em um projeto mais completo, com estrutura de pastas, separacao de responsabilidades, testes e documentacao.

## Objetivo

Criar um sistema simples, didatico e profissional para avaliar um aluno por execucao, usando apenas Python puro e a biblioteca padrao.

## Funcionalidades

- Solicita o nome do aluno.
- Solicita a primeira nota.
- Solicita a segunda nota.
- Solicita a frequencia em porcentagem.
- Aceita numeros com ponto ou virgula.
- Valida nome vazio.
- Valida nota menor que 0.
- Valida nota maior que 10.
- Valida frequencia menor que 0.
- Valida frequencia maior que 100.
- Valida texto digitado no lugar de numero.
- Calcula a media.
- Define o conceito.
- Define a situacao final.
- Exibe um relatorio final formatado.
- Encerra apos avaliar um unico aluno.

## Regras de avaliacao

| Condicao | Situacao final |
| --- | --- |
| Frequencia menor que 75% | Reprovado por falta |
| Frequencia maior ou igual a 75% e media maior ou igual a 7 | Aprovado |
| Frequencia maior ou igual a 75% e media maior ou igual a 5 e menor que 7 | Recuperacao |
| Frequencia maior ou igual a 75% e media menor que 5 | Reprovado por nota |

## Regras de conceito

| Media | Conceito |
| --- | --- |
| 9.0 ate 10.0 | Excelente |
| 7.0 ate 8.9 | Bom |
| 5.0 ate 6.9 | Regular |
| Abaixo de 5.0 | Insuficiente |

## Tecnologias utilizadas

- Python 3
- Biblioteca padrao do Python
- `dataclasses`
- `unittest`
- Git
- GitHub

## Conceitos praticados

- Entrada e saida de dados pelo terminal.
- Conversao de textos para numeros.
- Validacao robusta de dados.
- Funcoes pequenas e com responsabilidade unica.
- Type hints.
- Dataclasses.
- Constantes para regras de negocio.
- Separacao de responsabilidades por arquivo.
- Testes automatizados com `unittest`.
- Documentacao tecnica em Markdown.
- Versionamento com Git.
- Preparacao para uso de GitHub e Pull Requests.

## Estrutura de pastas

```text
sistema-boletim-aluno/
+-- README.md
+-- .gitignore
+-- AGENTS.md
+-- Aula.py
+-- main.py
+-- src/
|   +-- __init__.py
|   +-- aluno.py
|   +-- modelos.py
|   +-- avaliacao.py
|   +-- entrada.py
|   +-- relatorio.py
+-- tests/
    +-- __init__.py
    +-- test_avaliacao.py
```

## Explicacao dos arquivos

### `main.py`

Arquivo de entrada do sistema. Ele chama as funcoes responsaveis por coletar dados, avaliar o aluno e exibir o relatorio.

### `Aula.py`

Arquivo de compatibilidade para executar o projeto com o nome usado na aula. Ele chama o mesmo fluxo principal de `main.py`.

### `src/modelos.py`

Contem as dataclasses `Aluno` e `ResultadoAvaliacao`, usadas para representar os dados do aluno e o resultado da avaliacao.

### `src/aluno.py`

Mantem compatibilidade com importacoes antigas, redirecionando para `src/modelos.py`.

### `src/avaliacao.py`

Contem as regras de negocio do sistema:

- calculo da media;
- definicao de conceito;
- definicao da situacao final;
- validacao de nome, nota e frequencia.

### `src/entrada.py`

Cuida da entrada de dados pelo terminal. Tambem converte numeros digitados com virgula para o formato aceito pelo Python.

### `src/relatorio.py`

Monta o relatorio final formatado para exibicao no terminal.

### `tests/test_avaliacao.py`

Contem os testes automatizados do sistema usando `unittest`.

### `.gitignore`

Lista arquivos e pastas que nao devem ser versionados, como caches, ambientes virtuais e arquivos de configuracao local.

### `AGENTS.md`

Documento com instrucoes para futuras alteracoes feitas com apoio do Codex.

## Como executar no Windows

Abra o PowerShell ou o terminal dentro da pasta do projeto e execute:

```powershell
python main.py
```

Tambem pode funcionar com:

```powershell
py main.py
```

Para compatibilidade com a aula:

```powershell
py Aula.py
```

Se estiver em outra pasta, entre primeiro no projeto:

```powershell
cd sistema-boletim-aluno
python main.py
```

## Como executar em Linux ou macOS

Abra o terminal dentro da pasta do projeto e execute:

```bash
python3 main.py
```

Se estiver em outra pasta:

```bash
cd sistema-boletim-aluno
python3 main.py
```

## Como rodar os testes

No diretorio raiz do projeto, execute:

```bash
python -m unittest discover
```

Em Linux ou macOS:

```bash
python3 -m unittest discover
```

## Exemplo de uso

```text
Sistema de Boletim Academico
Informe os dados de um aluno para avaliacao.

Nome do aluno: Maria Silva
Primeira nota: 8,5
Segunda nota: 7.5
Frequencia (%): 90
```

## Exemplo de saida

```text
========================================
        RELATORIO FINAL DO ALUNO
========================================
Nome: Maria Silva
Primeira nota: 8.5
Segunda nota: 7.5
Frequencia: 90.0%
----------------------------------------
Media: 8.0
Conceito: Bom
Situacao final: Aprovado
========================================
```

## Git, branch, commit, push e Pull Request aplicados ao projeto

### Git

Git e a ferramenta usada para controlar o historico do projeto. Com ele, cada alteracao importante pode ser registrada.

Comando usado para iniciar o repositorio local:

```bash
git init
```

### Branch

Uma branch e uma linha de desenvolvimento. Ela permite criar uma versao paralela do codigo para desenvolver uma funcionalidade sem alterar diretamente a branch principal.

Exemplo:

```bash
git switch -c minha-nova-funcionalidade
```

### Commit

Um commit registra uma etapa do desenvolvimento.

Exemplo:

```bash
git add .
git commit -m "Cria sistema de boletim academico"
```

### Push

O push envia os commits locais para o GitHub.

Exemplo:

```bash
git push origin main
```

Neste projeto, o push so deve ser feito com autorizacao do usuario. Nao use `--force`, porque isso pode sobrescrever historico no GitHub.

### Pull Request

Um Pull Request e uma proposta de alteracao. Ele permite revisar o codigo antes de juntar uma branch com a branch principal.

Fluxo comum:

```bash
git switch -c melhoria-validacao
git add .
git commit -m "Melhora validacao de entrada"
git push origin melhoria-validacao
```

Depois disso, o Pull Request pode ser aberto no GitHub.

## Como explicar o projeto para o professor

Este projeto recebe os dados de um unico aluno, valida as entradas digitadas, calcula a media entre duas notas e usa regras simples para definir conceito e situacao final.

A melhoria principal foi separar o codigo em partes claras:

- `entrada.py` cuida do que o usuario digita.
- `avaliacao.py` concentra as regras de negocio.
- `modelos.py` define os dados do aluno e do resultado.
- `relatorio.py` monta a saida final.
- `tests/test_avaliacao.py` prova que as regras principais funcionam.

Assim, o sistema continua simples para explicar em aula, mas fica mais organizado, testavel e parecido com um projeto real de portfolio.

## Possiveis melhorias futuras

- Permitir avaliar varios alunos em uma unica execucao.
- Salvar relatorios em arquivo `.txt`.
- Exportar resultados para CSV.
- Adicionar menu interativo.
- Criar mais testes para a camada de entrada.
- Adicionar suporte a disciplinas.
- Criar relatorio com data e hora da avaliacao.

## Autor

Projeto desenvolvido por Jose Pedro Soares de Souza Netto, com apoio do Codex.

## Status do projeto

Concluido para o escopo atual:

- sistema de terminal;
- avaliacao de um unico aluno;
- validacoes principais;
- testes automatizados;
- documentacao;
- preparacao para Git e GitHub.
