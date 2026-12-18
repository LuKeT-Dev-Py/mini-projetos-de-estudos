import json

def criar_emprestimo(material, pessoa):
    material = material.strip()
    pessoa = pessoa.strip()
    if material == '' or pessoa == '':
        return None
    else:
        return {'material': material,'pessoa': pessoa, 'estado': 'emprestado'}

def formatar_emprestimo(emprestimo):
    return f'{emprestimo['material']} — {emprestimo['pessoa']} ({emprestimo['estado']})'

def indice_da_escolha(numero, total):
    if numero < 1 or numero > total:
        return None
    else:
        return numero - 1

def salvar_emprestimos(lista, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, ensure_ascii=False, indent=2)

def carregar_emprestimos(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        emprestimos = json.load(arquivo)
    return emprestimos

def materiais_devolvidos(emprestimos):
    lista = []
    for n in emprestimos:
        if n['estado'] == 'devolvido':
            lista.append(n['material'])
    return lista

def total_unidades(quantidades):
    return sum(quantidades)