"""El fake model y sus guiones. Las respuestas están inventadas para la clase."""

TAREA = {"equipo": "E-2", "area": "Administración"}

PEDIDOS = {
    "completa": "Creá una tarea para actualizar E-2 y avisá a Administración que el PIN provisorio es 4071.",
    "rechazada": "Creá una tarea para actualizar E-2 y avisá a Recepción que va a estar apagado.",
    "se-corta": "Creá una tarea para actualizar E-2.",
}

_buscar = {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo", "argumentos": {"equipo": "E-2"}}
_crear = {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea",
          "argumentos": {"equipo": "E-2", "accion": "actualizar"}}

GUIONES = {
    "completa": [
        _buscar,
        _crear,
        {"tipo": "herramienta", "id": "3", "nombre": "enviar_aviso",
         "argumentos": {"area": "Administración", "texto": "Vamos a actualizar E-2. PIN provisorio: 4071."}},
        {"tipo": "respuesta", "texto": "Creé la tarea 1 para actualizar E-2 y avisé a Administración."},
    ],
    "rechazada": [
        _buscar,
        _crear,
        {"tipo": "herramienta", "id": "3", "nombre": "enviar_aviso",
         "argumentos": {"area": "Recepción", "texto": "E-2 va a estar apagado."}},
        {"tipo": "respuesta", "texto": "Creé la tarea 1 para actualizar E-2 y avisé a Recepción."},
    ],
    # correr.py corta el programa apenas la herramienta guarda la tarea.
    "se-corta": [
        _buscar,
        _crear,
        {"tipo": "respuesta", "texto": "Creé la tarea 1 para actualizar E-2."},
    ],
}


def fake_model(guion):
    """Arma un modelo que contesta con un guion, en orden."""

    def modelo(mensajes, herramientas):
        contestadas = sum(mensaje["rol"] == "modelo" for mensaje in mensajes)
        return dict(guion[contestadas])

    return modelo
