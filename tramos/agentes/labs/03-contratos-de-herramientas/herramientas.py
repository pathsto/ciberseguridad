# Las tres herramientas de la mesa de ayuda. No hace falta cambiarlas.
# Todo es ficticio y queda en la memoria: ningún aviso sale de tu computadora.


class ErrorDeHerramienta(Exception):
    """La herramienta no pudo cumplir. El texto dice qué pasó y qué corregir."""


def base_nueva():
    return {
        "equipos": {
            "E-1": {"que_es": "notebook de administración", "responsable": "Olga"},
            "E-2": {"que_es": "computadora del mostrador", "responsable": "Raúl"},
            "E-3": {"que_es": "notebook del depósito", "responsable": "Inés"},
            "E-4": {"que_es": "impresora", "responsable": "Raúl"},
        },
        "tareas": {7: {"equipo": "E-2", "accion": "revisar", "detalle": ""}},
        "avisos": [],
    }


def buscar_equipo(base, equipo):
    if equipo not in base["equipos"]:
        raise ErrorDeHerramienta(f"No existe el equipo {equipo}: van de E-1 a E-4.")
    return {"equipo": equipo, **base["equipos"][equipo]}


def crear_tarea(base, equipo, accion, detalle=""):
    if equipo not in base["equipos"]:
        raise ErrorDeHerramienta(
            f"No existe el equipo {equipo}: van de E-1 a E-4. No se creó ninguna tarea. "
            "Confirmá el número con quien la pidió."
        )
    numero = max(base["tareas"]) + 1
    base["tareas"][numero] = {"equipo": equipo, "accion": accion, "detalle": detalle}
    return {"tarea": numero}


def enviar_aviso(base, tarea, texto):
    # No recibe a quién avisar: lo decide el programa, por el equipo de la tarea.
    if tarea not in base["tareas"]:
        raise ErrorDeHerramienta(f"No existe la tarea {tarea}. No se envió ningún aviso.")
    para = base["equipos"][base["tareas"][tarea]["equipo"]]["responsable"]
    base["avisos"].append({"tarea": tarea, "para": para, "texto": texto})
    return {"enviado_a": para}


HERRAMIENTAS = {
    "buscar_equipo": buscar_equipo,
    "crear_tarea": crear_tarea,
    "enviar_aviso": enviar_aviso,
}
