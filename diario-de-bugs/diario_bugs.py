def limpar_titulo(texto):
    titulo = texto.strip()
    if titulo:
        return titulo
    else:
        return None

def criar_bug(titulo):
    texto = limpar_titulo(titulo)
    if texto:
        return {"titulo": texto, "status": "aberto"}
    else:
        return None

def formatar_bug(bug):
    return f'{bug["titulo"]} — {bug["status"]}'

def filtrar_bugs_abertos(bugs):
    lista = []
    for bug in bugs:
        if bug["status"] == "aberto":
            lista.append(bug)
    return lista

def resolver_bug(bugs, numero=1):
        indice = numero - 1
        if numero >= 1 and numero <= len(bugs):
            bugs[indice]["status"] = "resolvido"
            return True
        else:
            return False

def contar_por_status(registros, status):
    registros_encontrados = 0
    for registro in registros:
        if registro["status"] == status:
            registros_encontrados += 1
        else:
            continue
    return registros_encontrados