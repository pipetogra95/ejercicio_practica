def contar_recursivo(lista):
    if not lista:
        return 0
    return 1 + contar_recursivo(lista[1:])
