"""La regla de Windows para un archivo. La completás en la parte 4."""


def decidir(token, lista, pedido):
    """Recorre la lista en orden y devuelve dos cosas: el resultado y la entrada.

    token:  diccionario de SID a "habilitado" o "solo-negar".
    lista:  lista de entradas. Cada una tiene "tipo" ("permite" o "niega"),
            "sid" y "permisos" (un conjunto). None si el archivo no tiene lista.
    pedido: conjunto de permisos que pide el programa, por ejemplo {"RD"}.

    Devuelve ("permitido", 2) o ("negado", 1), con el número de la entrada donde
    terminó el recorrido, contando desde 1. Si no la definió ninguna, None.
    """
    faltan = set(pedido)
    # Completá acá.
    return None
