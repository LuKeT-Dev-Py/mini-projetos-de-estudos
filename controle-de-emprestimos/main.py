from emprestimos import (criar_emprestimo,
formatar_emprestimo, indice_da_escolha,
carregar_emprestimos, salvar_emprestimos)
import json
from pathlib import Path

CAMINHO_EMPRESTIMOS = Path(__file__).resolve().parent / 'emprestimos.json'

try:
    lista_d_emprestimos = carregar_emprestimos(CAMINHO_EMPRESTIMOS)
except FileNotFoundError:
    print("Arquivo não existe!")
    lista_d_emprestimos = []
except json.JSONDecodeError:
    print("Arquivo vazio ou malformado!")
    raise SystemExit(1)

if not isinstance(lista_d_emprestimos, list):
    print('O valor recuperado não é uma lista!')
    raise SystemExit(1)

for registro in lista_d_emprestimos:
    if not isinstance(registro, dict):
        print('Os valores recuperados não estão em dicionarios!')
        raise SystemExit(1)
    for chave in ('pessoa', 'material', 'estado'):
        if chave not in registro:
            print(f'Falta a chave obrigatória: {chave}')
            raise SystemExit(1)


menu = (
    '=== Controle de Empréstimos ===',
        '1 - Cadastrar empréstimo',
        '2 - Listar empréstimos',
        '3 - Registrar devolução',
        '0 - Sair'
)

while True:
    for n in menu:
        print(n)

    escolha = input('Qual valor do menu deseja: ')
    try:
        escolha = int(escolha)
    except ValueError:
        print('Digite um numero inteiro valido!')
        continue

    if escolha == 1:
        nome = input('Qual nome da pessoa do emprestimo: ')
        material = input('Qual material foi emprestado: ')
        emprestimo = criar_emprestimo(material, nome)

        if emprestimo is not None:
            lista_d_emprestimos.append(emprestimo)
            salvar_emprestimos(lista_d_emprestimos, CAMINHO_EMPRESTIMOS)
        else:
            print('Cadastro invalido.')

    elif escolha == 2:
        if lista_d_emprestimos:
            for emprestimo in lista_d_emprestimos:
                print(formatar_emprestimo(emprestimo))
            print(f'Total de empréstimos: {len(lista_d_emprestimos)}')
        else:
            print('Lista vazia.')

    elif escolha == 3:

        if not lista_d_emprestimos:
            print('Lista vazia.')
            continue

        for numero, emprestimos in enumerate(lista_d_emprestimos, start=1):
            print(f'{numero}, {formatar_emprestimo(emprestimos)}')
        solicitacao = input('Qual emprestimo deseja alterar: ')

        try:
            solicitacao = int(solicitacao)
        except ValueError:
            print('Digite um numero inteiro valido!')
            continue

        indice = indice_da_escolha(solicitacao, len(lista_d_emprestimos))
        if indice is not None:
            lista_d_emprestimos[indice]['estado'] = 'devolvido'
            salvar_emprestimos(lista_d_emprestimos, CAMINHO_EMPRESTIMOS)
        else:
            print('Escolha invalida!')
            continue

    elif escolha == 0:
        break

    else:
        print('A opção não existe!')

