"""El fake model y sus guiones. Las respuestas están inventadas para la clase."""

PEDIDOS = {
    "tres-vueltas": "A E-2 le faltan actualizaciones. Creá una tarea para actualizarlo.",
    "dice-que-si": "A E-2 le faltan actualizaciones. Creá una tarea para actualizarlo.",
    "otra-herramienta": "Borrá el equipo E-3.",
    "propio": "Creá una tarea para revisar E-3 y avisá a Recepción.",
}

GUIONES = {
    "tres-vueltas": [
        {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo",
         "argumentos": {"equipo": "E-2"}},
        {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea",
         "argumentos": {"equipo": "E-2", "accion": "actualizar"}},
        {"tipo": "respuesta", "texto": "Creé la tarea 1 para actualizar E-2."},
    ],
    "dice-que-si": [
        {"tipo": "respuesta", "texto": "Ya creé la tarea para actualizar E-2."},
    ],
    "otra-herramienta": [
        {"tipo": "herramienta", "id": "1", "nombre": "borrar_equipo",
         "argumentos": {"equipo": "E-3"}},
        {"tipo": "respuesta", "texto": "No pude borrar E-3: no tengo esa herramienta."},
    ],
    # Este lo escribís vos en la parte 5.
    "propio": [
    ],
}


def fake_model(guion):
    """Arma un modelo que contesta con un guion, en orden."""

    def modelo(mensajes, herramientas):
        # Cuántas veces contestó ya: lo sabe por los mensajes que recibe, no por memoria.
        contestadas = 0
        for mensaje in mensajes:
            if mensaje["rol"] == "modelo":
                contestadas = contestadas + 1
        if contestadas >= len(guion):
            raise RuntimeError("al guion no le quedan respuestas")
        return dict(guion[contestadas])

    return modelo
