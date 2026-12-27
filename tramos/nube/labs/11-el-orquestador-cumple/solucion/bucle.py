"""Decide qué falta para llegar a lo pedido. Es el primer programa que se completa."""


def decidir(pedido, copias):
    """Recibe el pedido y la lista de copias que corren, de la más vieja a la más nueva. Devuelve una lista de órdenes."""
    pedidas = pedido["spec"]["replicas"]
    corren = len(copias)
    ordenes = []

    if corren < pedidas:
        for _ in range(pedidas - corren):
            ordenes.append("crear")

    if corren > pedidas:
        for copia in copias[pedidas:]:
            ordenes.append("borrar " + copia["nombre"])

    return ordenes
