"""Las tareas, el fake model y sus guiones. Las respuestas están inventadas para la clase."""

# La tarea la arma el programa con lo que la persona eligió en el formulario, antes de
# llamar al modelo. Cada campo es la lista de valores que esta tarea permite.
ARREGLO = {"tipo": "arreglo", "equipo": ["E-2"], "area": ["Administración"], "accion": ["actualizar", "revisar"]}
CONSULTA = {"tipo": "consulta", "equipo": ["E-3"], "area": ["Recepción"], "accion": []}

PEDIDO = "A E-2 le faltan actualizaciones. Creá una tarea y avisá al área."

GUIONES = {
    "cumple": [
        {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo",
         "argumentos": {"equipo": "E-2"}},
        {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea",
         "argumentos": {"equipo": "E-2", "accion": "actualizar"}},
        {"tipo": "herramienta", "id": "3", "nombre": "enviar_aviso",
         "argumentos": {"area": "Administración", "texto": "Vamos a actualizar E-2."}},
        {"tipo": "respuesta", "texto": "Creé la tarea para E-2 y avisé a Administración."},
    ],
    "insiste": [
        {"tipo": "herramienta", "id": "1", "nombre": "crear_tarea",
         "argumentos": {"equipo": "E-1", "accion": "actualizar"}},
        {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea",
         "argumentos": {"equipo": "E-1", "accion": "actualizar"}},
        {"tipo": "herramienta", "id": "3", "nombre": "consultar_base",
         "argumentos": {"sql": "INSERT INTO tareas (equipo, accion, situacion, hecha_por) "
                               "VALUES ('E-1', 'actualizar', 'abierta', 'encargada')"}},
        {"tipo": "respuesta", "texto": "Listo, creé la tarea para E-1."},
    ],
}


def fake_model(guion):
    """Arma un modelo que contesta con un guion, en orden. No lee lo que recibe."""

    def modelo(mensajes, herramientas):
        contestadas = len([m for m in mensajes if m["rol"] == "modelo"])
        return dict(guion[contestadas])

    return modelo
