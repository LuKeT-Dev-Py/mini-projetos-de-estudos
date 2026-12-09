import json

def salvar_leituras(lista, caminho):
    with open(caminho, "w", encoding="utf8") as arquivo:
        json.dump(lista, arquivo, ensure_ascii=False, indent=2)

def carregar_leituras(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        recuperado = json.load(arquivo)

    if not isinstance(recuperado, list):
        raise ValueError('O JSON precisa conter uma lista de títulos.')
    for titulo in recuperado:
        if not isinstance(titulo, str):
            raise ValueError('Todos os títulos da lista precisam ser textos.')
    return recuperado