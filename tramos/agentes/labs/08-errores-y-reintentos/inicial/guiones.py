"""El fake model y sus guiones. Las respuestas están inventadas para la clase."""


def pide(id_, equipo, accion):
    return {"tipo": "herramienta", "id": id_, "nombre": "crear_tarea",
            "argumentos": {"equipo": equipo, "accion": accion}}


UNA = ("Creá una tarea para actualizar E-2.",
       [pide("1", "E-2", "actualizar"),
        {"tipo": "respuesta", "texto": "Quedó creada la tarea para actualizar E-2."}])

GUIONES = {
    "rechaza": ("Creá una tarea para revisar el equipo de Recepción.",
                [pide("1", "E-9", "revisar"),
                 pide("2", "E-3", "revisar"),
                 {"tipo": "respuesta", "texto": "Quedó creada la tarea para revisar E-3."}]),
    "dos-iguales": ("Hay que limpiar E-1 hoy y otra vez el viernes. Creá las dos tareas.",
                    [pide("1", "E-1", "limpiar"),
                     pide("2", "E-1", "limpiar"),
                     {"tipo": "respuesta", "texto": "Quedaron creadas las dos tareas de E-1."}]),
}
for caso in ("bien", "ocupada", "muda", "perdida", "siempre-ocupada", "siempre-muda", "tarde", "corte"):
    GUIONES[caso] = UNA


def fake_model(guion):
    """Arma un modelo que contesta con un guion, en orden."""

    def modelo(mensajes, herramientas):
        contestadas = sum(1 for mensaje in mensajes if mensaje["rol"] == "modelo")
        return dict(guion[contestadas])

    return modelo
