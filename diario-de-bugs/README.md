# Diário de Bugs

Miniprojeto em Python para registrar e acompanhar bugs no terminal. Foi desenvolvido durante a prática de programação para exercitar listas de dicionários, funções em módulos separados, validação de entradas e atualização de registros.

## O que o programa faz

| Opção | Ação |
| --- | --- |
| `1` | Cadastrar um bug pelo título. Todo registro começa com o status `aberto`. |
| `2` | Listar todos os bugs na ordem em que foram cadastrados. |
| `3` | Listar apenas os bugs com status `aberto`. |
| `4` | Mostrar a lista numerada e marcar o bug escolhido como `resolvido`. |
| `0` | Encerrar o programa. |

O programa remove os espaços das extremidades do título e rejeita títulos vazios ou compostos apenas por espaços. Ao escolher um bug para resolver, entradas que não são inteiros e números fora da lista não alteram os registros.

## Como executar

A versão publicada foi conferida com **Python 3.12.16**, sem instalar dependências externas.

```bash
git clone https://github.com/LuKeT-Dev-Py/mini-projetos-de-estudos.git
cd mini-projetos-de-estudos/diario-de-bugs
python3 main.py
```

Se o repositório já estiver clonado, entre na pasta `diario-de-bugs` antes de executar. No Windows, você também pode usar `py main.py` nessa pasta.

## Exemplo de uso

1. Escolha `1` e cadastre `Menu não abre`. Depois cadastre `Título não aparece`.
2. Escolha `4` e informe `2` para resolver o segundo bug.
3. Com a opção `2`, a listagem fica assim:

   ```text
   Menu não abre — aberto
   Título não aparece — resolvido
   ```

4. Com a opção `3`, aparece apenas `Menu não abre — aberto`.
5. Use `0` no menu principal para sair.

## Organização dos arquivos

- [`main.py`](main.py): apresenta o menu, lê as entradas e chama as funções do diário.
- [`diario_bugs.py`](diario_bugs.py): limpa títulos, cria e formata registros, filtra bugs abertos e altera o status pelo número exibido no menu.

## Armazenamento

Os registros ficam em memória durante a sessão. Ao fechar e abrir o programa, o diário começa vazio.

[Voltar ao índice dos miniprojetos](../README.md)
