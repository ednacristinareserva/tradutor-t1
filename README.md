# Tradutor

## 1. Sobre o projeto

O Tradutor de aqquecimento é um tradutor desenvolvido em Python que converte expressões aritméticas para notação pós-fixa, gerando comandos intermediários que podem ser executados por um interpretador baseado em pilha.

O projeto foi desenvolvido para a disciplina de Compiladores e contempla as etapas de análise léxica, análise sintática e interpretação.

A implementação permite trabalhar com números, identificadores, atribuição de variáveis e operações aritméticas, incluindo soma, subtração, multiplicação e divisão.

## 2. Integrante

- **Discente:** Edna Cristina Durans Santos

## 3. Tecnologias utilizadas

- Linguagem: Python 3
- Ambiente de desenvolvimento: Visual Studio Code
- Controle de versão: Git e GitHub

## 4. Estrutura do projeto

```text
tradutor-t1/
├── scanner.py
├── parser.py
├── interpreter.py
├── main.py
└── README.md
```

Descrição dos arquivos:

- `scanner.py`: realiza a análise léxica, identificando números, identificadores, palavras reservadas e operadores.
- `parser.py`: realiza a análise sintática, verifica a estrutura das expressões e gera os comandos em notação pós-fixa.
- `interpreter.py`: executa os comandos gerados pelo parser utilizando uma pilha e armazenamento de variáveis.
- `main.py`: arquivo principal responsável por executar o tradutor.

## 5. Funcionalidades implementadas

### Análise léxica — Scanner

- Reconhecimento de números inteiros, inclusive com múltiplos dígitos.
- Reconhecimento de identificadores.
- Reconhecimento das palavras reservadas `let` e `print`.
- Reconhecimento dos operadores `+`, `-`, `*` e `/`.
- Reconhecimento do operador de atribuição `=`.
- Reconhecimento do ponto e vírgula.
- Ignora espaços em branco e quebras de linha.

### Análise sintática — Parser

- Análise de expressões aritméticas.
- Atribuição de valores a variáveis com `let`.
- Impressão de resultados com `print`.
- Geração de comandos em notação pós-fixa.
- Respeito à precedência dos operadores: multiplicação e divisão antes de soma e subtração.

### Interpretação — Interpreter

- Execução de comandos utilizando uma pilha.
- Armazenamento e recuperação de variáveis.
- Execução das operações de soma (`add`), subtração (`sub`), multiplicação (`mul`) e divisão (`div`).
- Impressão dos resultados com o comando `print`.
- Verificação da quantidade de valores disponíveis na pilha antes das operações matemáticas.
- Tratamento de divisão por zero.

## 6. Como executar

É necessário ter o Python 3 instalado.

Execute os comandos na raiz do projeto.

### Executar o tradutor

```bash
python main.py
```

O programa processará a expressão definida no arquivo `main.py`, exibirá os comandos gerados e apresentará o resultado da execução.

### Exemplo de entrada

```text
let a = 42 + 5;
print a + 6;
```

### Exemplo de saída

```text
push 42
push 5
add
pop a
push a
push 6
add
print
```

Resultado da execução:

```text
53
```

## 7. Validação e testes

Foram realizados testes de execução para verificar o funcionamento das funcionalidades implementadas.

### Teste de precedência dos operadores

Entrada:

```text
print 10 + 5 * 2;
```

Comandos gerados:

```text
push 10
push 5
push 2
mul
add
print
```

Resultado esperado: `20`.

### Teste de divisão e soma

Entrada:

```text
print 20 / 4 + 3;
```

Comandos gerados:

```text
push 20
push 4
div
push 3
add
print
```

Resultado esperado: `8.0`.

### Teste de subtração

Entrada:

```text
print 100 - 25;
```

Resultado esperado: `75`.

### Teste de atribuição e impressão de variáveis

Entrada:

```text
let a = 42 + 5;
print a + 6;
```

Resultado esperado: `53`.

### Teste de proteção da pilha

Foi testada uma operação matemática com quantidade insuficiente de valores na pilha.

Comandos executados:

```text
push 10
add
```

Resultado esperado: geração da exceção `RuntimeError`, com a mensagem `Pilha sem valores suficientes`.

Os testes realizados confirmaram o funcionamento das quatro operações aritméticas, a precedência dos operadores, a atribuição e impressão de variáveis e a verificação de valores disponíveis na pilha.

## 8. Controle de versão

O projeto utiliza Git e GitHub para controle de versão.

As alterações foram registradas por meio de commits incrementais, documentando a evolução da implementação, desde a estrutura inicial até a inclusão das operações aritméticas e melhorias no interpretador.

## 9. Repositório

[Tradutor t1 — GitHub](https://github.com/ednacristinareserva/tradutor-t1)

## 10. Referências

- Material didático da disciplina de Compiladores.
- Conteúdos de análise léxica, análise sintática e interpretação de expressões aritméticas.