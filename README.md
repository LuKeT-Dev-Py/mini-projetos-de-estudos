# Mini projetos de estudos em Python

Sete aplicações de terminal desenvolvidas por João Antônio (LuKeT-Dev-Py) durante a prática de Python. Cada projeto tem código próprio, exemplos de uso e instruções de execução.

## Escolha um projeto

| Projeto | O que faz | Conceitos aplicados | Armazenamento | Comando na pasta do projeto |
| --- | --- | --- | --- | --- |
| [Controle de Empréstimos](controle-de-emprestimos/) | Cadastra, lista e registra devoluções de materiais, preservando os registros entre execuções. | Funções, dicionários, validação e arquivos JSON. | JSON | `python3 main.py` |
| [Diário de Bugs](diario-de-bugs/) | Registra bugs, filtra os abertos e permite marcar um item como resolvido. | Listas, dicionários, funções, módulos, validação e seleção por número. | Memória | `python3 main.py` |
| [Checklist de Estudos](checklist-de-estudos/) | Cadastra duas tarefas e permite marcá-las como concluídas. | Listas, dicionários, funções, módulos, validação e seleção por índice. | Memória | `python3 tarefas.py` |
| [Lista de Leituras](lista-de-leituras/) | Cadastra títulos e os recupera ao reabrir. | Funções, módulos, validação, exceções e arquivos JSON. | JSON | `python3 main.py` |
| [Analisador de Textos](analisador-de-textos/) | Conta palavras e caracteres e permite novas análises. | Strings, dicionários, funções, módulos e tratamento de entradas. | Sem histórico salvo | `python3 main.py` |
| [Registro de Estudos](registro-de-estudos/) | Registra sessões e soma o tempo estudado. | Listas, dicionários, funções, laços e validações. | Memória | `python3 main.py` |
| [Quiz no Terminal](quiz-no-terminal/) | Apresenta duas perguntas e calcula pontuação e entradas inválidas. | Condicionais, laços, contadores e normalização de strings. | Memória | `python3 main.py` |

Para observar persistência entre execuções, comece pelo Controle de Empréstimos ou pela Lista de Leituras. Para uma demonstração rápida de validação e fluxo no terminal, experimente o Registro de Estudos.

## Como executar

Não há dependências externas. Os exemplos foram conferidos com Python 3.12.14; o Analisador de Textos, o Checklist de Estudos e o Controle de Empréstimos exigem **Python 3.12 ou superior** pela sintaxe utilizada. Veja os requisitos individuais nos READMEs.

Clone uma vez. Depois, entre na pasta do projeto escolhido e use o comando da tabela. Exemplo para o Registro de Estudos:

```bash
git clone https://github.com/LuKeT-Dev-Py/mini-projetos-de-estudos.git
cd mini-projetos-de-estudos
cd registro-de-estudos
python3 main.py
```

No Windows, substitua `python3` por `py` ou `python`, mantendo o nome do arquivo da tabela. Para trocar de projeto, volte à raiz do repositório antes de entrar na outra pasta.

## Escopo

São exercícios de aprendizado com funcionalidades pequenas. Os READMEs apresentam o comportamento atual, as limitações e os exemplos conferidos. Os registros de verificações manuais não equivalem a uma suíte automatizada incluída.

Novos mini projetos serão acrescentados ao índice conforme forem concluídos e conferidos.
