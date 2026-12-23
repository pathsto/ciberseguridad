"""El programa que rodea al modelo: el harness. Faltan los cuatro pasos."""

TOPE = 10  # si algo sale mal, el programa corta en vez de girar para siempre


def atender(modelo, pedido, herramientas, funciones):
    """Atiende un pedido y devuelve la lista de mensajes."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, herramientas)

        # Paso 1. Agregá a mensajes lo que contestó el modelo, con "rol": "modelo".

        # Paso 2. Si es una respuesta final, devolvé mensajes.

        # Paso 3. Si no, es un pedido de herramienta. Si el nombre está en funciones,
        # ejecutá esa función con los argumentos y guardá en resultado lo que devuelve.
        # Si no está, resultado es {"error": "no existe la herramienta NOMBRE"}.

        # Paso 4. Agregá a mensajes el resultado: "rol": "herramienta", "id" (el del
        # pedido) y "resultado".

    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
