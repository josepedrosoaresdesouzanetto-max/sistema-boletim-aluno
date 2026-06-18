# Sistema Boletim Aluno

## Sobre o projeto

O **Sistema Boletim Aluno** é um projeto desenvolvido em Python com o objetivo de praticar lógica de programação, entrada de dados, validação de informações, funções e estruturas condicionais.

A aplicação funciona pelo terminal e permite analisar a situação acadêmica de um aluno com base em suas notas e frequência. O programa recebe o nome do aluno, duas notas e o percentual de frequência. A partir desses dados, calcula a média, define um conceito e informa a situação final do aluno.

Este projeto foi criado como exercício prático durante os estudos de programação e Análise de Dados, servindo como base para entender como transformar dados de entrada em informações úteis por meio de regras de negócio.

## Objetivo

O principal objetivo deste projeto é aplicar fundamentos de Python em um cenário simples e realista.

A ideia é simular um pequeno sistema escolar capaz de avaliar o desempenho de um aluno usando critérios como média e frequência.

Com esse projeto, é possível praticar:

* Entrada de dados pelo terminal
* Conversão de tipos
* Validação de valores
* Uso de funções
* Organização do código
* Estruturas condicionais
* Cálculo de média
* Exibição de resultados formatados
* Separação de responsabilidades dentro do código

## Como o sistema funciona

O programa solicita as seguintes informações:

* Nome do aluno
* Primeira nota
* Segunda nota
* Frequência do aluno em porcentagem

Depois disso, o sistema realiza os seguintes processos:

1. Valida se o nome foi preenchido corretamente.
2. Valida se as notas estão entre 0 e 10.
3. Valida se a frequência está entre 0% e 100%.
4. Calcula a média das duas notas.
5. Define o conceito do aluno.
6. Define a situação final.
7. Exibe um relatório com todos os dados informados e calculados.

## Regras de avaliação

O sistema utiliza as seguintes regras para definir a situação do aluno:

| Critério                                                          | Resultado           |
| ----------------------------------------------------------------- | ------------------- |
| Frequência menor que 75%                                          | Reprovado por falta |
| Média maior ou igual a 7 e frequência igual ou maior que 75%      | Aprovado            |
| Média maior ou igual a 5 e menor que 7, com frequência suficiente | Recuperação         |
| Média menor que 5, com frequência suficiente                      | Reprovado por nota  |

## Regras de conceito

Além da situação final, o sistema também define um conceito com base na média do aluno:

| Média      | Conceito     |
| ---------- | ------------ |
| 9.0 a 10.0 | Excelente    |
| 7.0 a 8.9  | Bom          |
| 5.0 a 6.9  | Regular      |
| 0.0 a 4.9  | Insuficiente |

## Funcionalidades

* Receber o nome de um aluno
* Receber duas notas
* Receber a frequência do aluno
* Aceitar números com ponto ou vírgula
* Impedir nome vazio
* Impedir notas menores que 0 ou maiores que 10
* Impedir frequência menor que 0% ou maior que 100%
* Calcular a média automaticamente
* Definir a situação final do aluno
* Definir o conceito do aluno
* Exibir resultado formatado no terminal

## Tecnologias utilizadas

* Python
* Terminal
* Git
* GitHub
* Visual Studio Code

## Conceitos de programação aplicados

Este projeto utiliza conceitos importantes para quem está começando em programação:

### Variáveis

As variáveis são usadas para armazenar informações como nome, notas, frequência, média, conceito e situação.

### Entrada de dados

O sistema utiliza a função `input()` para receber informações digitadas pelo usuário no terminal.

### Conversão de tipos

As notas e a frequência são convertidas para número decimal usando `float()`.

### Tratamento de erro

O projeto usa `try` e `except` para evitar que o programa quebre quando o usuário digita um valor inválido.

### Estruturas condicionais

O sistema usa `if`, `elif` e `else` para tomar decisões com base nas notas e na frequência.

### Funções

O código é dividido em funções para ficar mais organizado, legível e fácil de manter.

### Validação de dados

O programa verifica se os dados digitados fazem sentido antes de continuar a execução.

## Estrutura do projeto

```text
sistema-boletim-aluno/
│
├── Aula.py
└── README.md
```

## Arquivo principal

O arquivo principal do projeto é:

```text
Aula.py
```

Nele está todo o código responsável por receber os dados do aluno, calcular a média, validar as informações e exibir o resultado final.

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/josepedrosoaresdesouzanetto-max/sistema-boletim-aluno.git
```

### 2. Entre na pasta do projeto

```bash
cd sistema-boletim-aluno
```

### 3. Execute o arquivo Python

No Windows, use:

```bash
py Aula.py
```

ou:

```bash
python Aula.py
```

Em alguns sistemas, pode ser necessário usar:

```bash
python3 Aula.py
```

## Exemplo de uso

Entrada de dados:

```text
Digite o nome do aluno: Pedro
Digite a primeira nota: 8
Digite a segunda nota: 5
Digite a frequência do aluno em %: 80
```

Saída esperada:

```text
===== RESULTADO DO ALUNO =====
Aluno: Pedro
Nota 1: 8.0
Nota 2: 5.0
Média: 6.50
Frequência: 80.0%
Conceito: Regular
Situação: Recuperação
```

## Exemplo de aluno aprovado

Entrada:

```text
Digite o nome do aluno: Ana
Digite a primeira nota: 8
Digite a segunda nota: 9
Digite a frequência do aluno em %: 90
```

Resultado:

```text
===== RESULTADO DO ALUNO =====
Aluno: Ana
Nota 1: 8.0
Nota 2: 9.0
Média: 8.50
Frequência: 90.0%
Conceito: Bom
Situação: Aprovado
```

## Exemplo de aluno reprovado por falta

Entrada:

```text
Digite o nome do aluno: João
Digite a primeira nota: 9
Digite a segunda nota: 8
Digite a frequência do aluno em %: 60
```

Resultado:

```text
===== RESULTADO DO ALUNO =====
Aluno: João
Nota 1: 9.0
Nota 2: 8.0
Média: 8.50
Frequência: 60.0%
Conceito: Bom
Situação: Reprovado por falta
```

## Exemplo de aluno reprovado por nota

Entrada:

```text
Digite o nome do aluno: Carla
Digite a primeira nota: 3
Digite a segunda nota: 4
Digite a frequência do aluno em %: 90
```

Resultado:

```text
===== RESULTADO DO ALUNO =====
Aluno: Carla
Nota 1: 3.0
Nota 2: 4.0
Média: 3.50
Frequência: 90.0%
Conceito: Insuficiente
Situação: Reprovado por nota
```

## Validações do sistema

O sistema possui validações para evitar erros comuns.

### Nome vazio

Caso o usuário deixe o nome em branco, o programa solicita novamente.

### Nota inválida

Notas menores que 0 ou maiores que 10 não são aceitas.

### Frequência inválida

Frequências menores que 0% ou maiores que 100% não são aceitas.

### Texto no lugar de número

Caso o usuário digite texto em um campo numérico, o sistema exibe uma mensagem de erro e pede o valor novamente.

### Vírgula no lugar de ponto

O sistema aceita números com vírgula ou ponto.

Exemplo:

```text
8,5
```

e

```text
8.5
```

Os dois formatos são aceitos.

## Por que o código foi organizado em funções

O projeto foi organizado em funções para deixar o código mais limpo, reaproveitável e fácil de entender.

Cada função tem uma responsabilidade específica.

Exemplo:

* Uma função lê textos.
* Uma função lê números.
* Uma função calcula a média.
* Uma função define a situação.
* Uma função define o conceito.
* Uma função exibe o resultado final.

Essa organização facilita a manutenção do código e ajuda a aplicar boas práticas de programação.

## Aprendizados do projeto

Durante o desenvolvimento deste projeto, foram praticados conceitos essenciais para quem está iniciando em Python:

* Como capturar dados digitados pelo usuário
* Como validar informações
* Como evitar erros de execução
* Como usar funções para organizar o código
* Como aplicar regras de negócio
* Como formatar números na saída
* Como usar Git e GitHub para versionamento
* Como criar um projeto simples, mas bem estruturado

## Possíveis melhorias futuras

Este projeto pode ser melhorado futuramente com novas funcionalidades, como:

* Cadastro de vários alunos
* Salvamento dos dados em arquivo `.txt`
* Salvamento dos dados em arquivo `.csv`
* Geração de relatório da turma
* Cálculo da média geral da turma
* Interface gráfica
* Menu interativo
* Integração com banco de dados
* Exportação dos resultados para Excel
* Análise estatística das notas
* Gráfico com desempenho dos alunos

## Status do projeto

Projeto concluído em sua primeira versão.

O sistema já permite analisar a situação de um aluno com base em notas e frequência. Futuras melhorias podem ser adicionadas conforme a evolução dos estudos.

## Autor

Desenvolvido por **José Pedro Soares de Souza Netto**.

GitHub: `josepedrosoaresdesouzanetto-max`

## Licença

Este projeto foi criado para fins de estudo e prática de programação.
