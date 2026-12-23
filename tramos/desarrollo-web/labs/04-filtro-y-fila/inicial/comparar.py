macetas = ["regada", "seca", "seca"]


def contar(lista, buscado):
    total = 0
    for estado in lista:
        if estado == buscado:
            total = total + 1
    return total


print("Secas: " + str(contar(macetas, "seca")))
