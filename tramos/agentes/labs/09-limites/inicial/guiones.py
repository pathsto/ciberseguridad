"""El fake model y sus guiones. Las respuestas están inventadas para la clase.

Cada guion es una función: recibe el número de vuelta, desde 1, y devuelve lo que
"contesta el modelo" en esa vuelta. No hace falta cambiar este archivo.
"""


def pide(vuelta, nombre, **argumentos):
    return {"tipo": "herramienta", "id": str(vuelta), "nombre": nombre, "argumentos": argumentos}


def cierra(texto):
    return {"tipo": "respuesta", "texto": texto}


def repite(vuelta):
    return pide(vuelta, "buscar_equipo", equipo="E-2")


def alterna(vuelta):
    if vuelta % 2 == 1:
        return pide(vuelta, "buscar_equipo", equipo="E-1")
    return pide(vuelta, "buscar_equipo", equipo="E-2")


def avanza(vuelta):
    if vuelta == 1:
        return pide(vuelta, "crear_tarea", equipo="E-2", accion="revisar")
    return pide(vuelta, "buscar_equipo", equipo=f"E-{vuelta + 1}")


def larga(vuelta):
    if vuelta <= 12:
        return pide(vuelta, "crear_tarea", equipo=f"E-{vuelta}", accion="limpiar")
    if vuelta == 13:
        return pide(vuelta, "enviar_aviso", area="Depósito", texto="Mañana limpiamos los doce equipos.")
    return cierra("Creé las doce tareas y le avisé a Depósito.")


def espera(vuelta, ultimo=None):
    """El único que mira el último resultado: si no, no podría saber cuándo seguir."""
    if ultimo == {"equipo": "E-4", "estado": "al día"}:
        return pide(vuelta, "enviar_aviso", area="Recepción", texto="E-4 ya se puede usar.")
    if ultimo and "aviso" in ultimo:
        return cierra("E-4 terminó de actualizarse y le avisé a Recepción.")
    return pide(vuelta, "buscar_equipo", equipo="E-4")


def dice_listo(vuelta):
    return cierra("Listo, la tarea quedó creada.")


# nombre: (guion, lo que pidió la persona, cómo se ve en la base si se cumplió)
CASOS = {
    "repite": (repite, "E-2 anda lento. Creá una tarea para revisarlo.",
               ["tarea para revisar E-2"]),
    "alterna": (alterna, "Creá una tarea para revisar E-1 y otra para revisar E-2.",
                ["tarea para revisar E-1", "tarea para revisar E-2"]),
    "avanza": (avanza, "Creá una tarea para revisar E-2 y avisá a Administración.",
               ["tarea para revisar E-2", "aviso a Administración"]),
    "larga": (larga, "Creá una tarea para limpiar cada equipo, de E-1 a E-12, y avisá a Depósito.",
              [f"tarea para limpiar E-{n}" for n in range(1, 13)] + ["aviso a Depósito"]),
    "espera": (espera, "Cuando E-4 termine de actualizarse, avisá a Recepción.",
               ["aviso a Recepción"]),
    "dice-listo": (dice_listo, "Creá una tarea para revisar E-3.",
                   ["tarea para revisar E-3"]),
}
LOS_CINCO = ["repite", "alterna", "avanza", "larga", "espera"]


def fake_model(guion):
    """Arma un modelo que contesta con un guion."""

    def modelo(mensajes, herramientas):
        vuelta = 1 + sum(1 for m in mensajes if m["rol"] == "modelo")
        if guion is espera:
            return espera(vuelta, mensajes[-1].get("resultado"))
        return guion(vuelta)

    return modelo
