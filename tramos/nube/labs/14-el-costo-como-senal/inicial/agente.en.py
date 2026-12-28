"""A toy version of the assistant. It asks the model until the model says "listo" (ready)."""

# COMPLETE: how many calls to the model a task can make, at most.
TOPE = None


def atender(tarea, modelo):
    """Returns ("lista", calls) if it finished or ("cortada", calls) if it was cut off."""
    llamadas = 0
    while True:
        # COMPLETE: if it already made TOPE calls, return "cortada" and make no more.
        respuesta = modelo(tarea, llamadas)
        llamadas += 1
        if respuesta == "listo":
            return "lista", llamadas
