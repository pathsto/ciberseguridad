"""Decide qué falta para llegar a lo pedido. Es el primer programa que se completa."""


def decidir(pedido, copias):
    """Recibe el pedido y la lista de copias que corren, de la más vieja a la más nueva. Devuelve una lista de órdenes."""
    pedidas = pedido["spec"]["replicas"]
    corren = len(copias)
    ordenes = []

    # COMPLETAR 1. Si corren menos de las pedidas, agregá "crear" una vez por cada copia que falta.

    # COMPLETAR 2. Si corren más de las pedidas, agregá "borrar NOMBRE" por cada copia que sobra.
    # El nombre de una copia es copia["nombre"].

    return ordenes
