"""Decides what is missing to reach what was asked for. It is the first program you complete."""


def decidir(pedido, copias):
    """Gets the request and the list of running copies, from oldest to newest. Returns a list of orders."""
    pedidas = pedido["spec"]["replicas"]  # how many were asked for
    corren = len(copias)  # how many are running
    ordenes = []  # orders

    # COMPLETE 1. If fewer are running than asked for, add "crear" (create) once for each missing copy.

    # COMPLETE 2. If more are running than asked for, add "borrar NAME" (delete) for each extra copy.
    # The name of a copy is copia["nombre"].

    return ordenes
