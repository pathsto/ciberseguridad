# Tu programa. Decide si una acción espera a una persona y si un sí sirve para ejecutarla.
#
# Un pedido es un diccionario:
#   {"tipo": "herramienta", "id": "1", "nombre": "enviar_aviso", "argumentos": {"area": "...", "texto": "..."}}
# Una confirmación guardada es otro:
#   {"numero": 1, "herramienta": "enviar_aviso", "argumentos": {...}, "vence": 610,
#    "respuesta": None, "usada": False}
# La respuesta es None (nadie contestó), "si" o "no". Las horas son minutos: 610 son las 10:10.

MINUTOS = 10  # cuánto dura una confirmación desde que se muestra


def hay_que_preguntar(pedido):
    """True si esta acción tiene que esperar a una persona. Lo cambiás en la parte 5."""
    return True


def preparar(pedido, ahora):
    """Paso 1. Arma lo que se guarda y se muestra: la herramienta, una copia de los argumentos y cuándo vence."""
    return {"herramienta": "", "argumentos": {}, "vence": 0}


def revisar(pedido, confirmacion, ahora):
    """Devuelve "" si el pedido se puede ejecutar ahora, o un texto con el motivo si no."""
    # Paso 2. ¿Hay una confirmación? Si no hay ninguna, llega None.

    # Paso 3. ¿Es para la misma herramienta y los mismos argumentos?

    # Paso 4. ¿La persona contestó que sí?

    # Paso 5. ¿Todavía no venció?

    # Paso 6. ¿Está sin usar?

    return ""
