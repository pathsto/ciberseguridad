"""La primera pantalla: copia el resumen que escribió el modelo, y nada más. No se toca."""


def armar(pedido):
    return f"El agente quiere seguir con esto:\n  {pedido['resumen']}"
