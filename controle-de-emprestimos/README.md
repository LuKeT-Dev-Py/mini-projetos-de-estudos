# Controle de Empréstimos

Programa de terminal para registrar empréstimos de materiais, consultar a lista e registrar devoluções.

## Como iniciar

No terminal, entre na pasta do projeto e execute:

```sh
python3 main.py
```

O programa requer Python 3.12 ou superior e usa apenas a biblioteca padrão. Foi testado com Python 3.12.3 pelo autor e conferido com Python 3.12.16 durante a revisão.

## Menu

- **1 — Cadastrar empréstimo.** Digite o nome da pessoa e, em seguida, o nome do material.
- **2 — Listar empréstimos.** Consulte os materiais, as pessoas e o estado de cada empréstimo.
- **3 — Registrar devolução.** Digite o número do empréstimo mostrado na lista dessa opção.
- **0 — Sair.** Encerre o programa.

Os dados ficam em `emprestimos.json`, na pasta do projeto. Se o arquivo ainda não existir, o programa avisa e abre com a lista vazia. O primeiro cadastro cria o arquivo, e cada devolução é salva na hora.

Para revisar com dados fictícios, copie `main.py` e `emprestimos.py` para uma pasta vazia e execute o comando nessa pasta. Cadastre um empréstimo, registre a devolução, saia e abra o programa novamente. Use a opção **2** para conferir se o empréstimo aparece como `devolvido`. O arquivo `emprestimos.json` é local e está no `.gitignore`.

Se o arquivo estiver vazio, contiver JSON malformado ou tiver uma estrutura incompatível (por exemplo, `{}` em vez de uma lista), o programa avisa, encerra antes de abrir o menu e preserva o arquivo. Uma lista vazia (`[]`) é válida.
