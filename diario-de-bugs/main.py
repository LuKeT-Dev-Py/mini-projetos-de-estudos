from diario_bugs import *

menu = ['1 - Cadastrar',
        '2 - Listar',
        '3 - Listar Bugs abertos',
        '4 - Marcar bug como resolvido',
        '0 - Sair'
        ]

bugs_encontrados = []

while True:
    print(menu)
    escolha = input('Qual numero deseja: ')
    try:
        escolha = int(escolha)
    except ValueError:
        print('Digite um valor inteiro valido!')
        continue
    except:
        print('ERRO!!! Tente novamente.')
        continue

    if escolha == 1:
        titulo = input("Qual é o título do bug? ")
        novo_bug = criar_bug(titulo)
        if novo_bug is None:
            print('Bug inválido tente novamente.')
            continue
        bugs_encontrados.append(novo_bug)
    elif escolha == 2:
        if not bugs_encontrados:
            print("Não possui bugs.")
            continue
        for bugs in bugs_encontrados:
            print(formatar_bug(bugs))
    elif escolha == 3:
        abertos = filtrar_bugs_abertos(bugs_encontrados)
        if abertos:
            for bugs in abertos:
                print(formatar_bug(bugs))
        else:
            print('Nenhum bug aberto.')
    elif escolha == 4:
        if not bugs_encontrados:
            print('Nenhum bug encontrado!')
            continue
        else:
            for i, bug in enumerate(bugs_encontrados, start=1):
                print(formatar_bug(bug), i)
            numero = input('Qual bug deseja escolher? ')
            try:
                numero = int(numero)
            except ValueError:
                print('Digite um valor inteiro valido!')
                continue
            except:
                print('ERRO!!! Tente novamente.')
                continue
            if resolver_bug(bugs_encontrados, numero):
                print('Bug resolvido')
                continue
            else:
                print('Numero invalido')
                continue
    elif escolha == 0:
        break
    else:
        print('Opção invalida tente novamente.')
        continue

