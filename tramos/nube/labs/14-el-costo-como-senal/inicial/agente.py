"""Una versión de juguete del asistente. Le pregunta al modelo hasta que el modelo diga «listo»."""

# COMPLETAR: cuántas llamadas al modelo puede hacer una tarea, como máximo.
TOPE = None


def atender(tarea, modelo):
    """Devuelve ("lista", llamadas) o ("cortada", llamadas)."""
    llamadas = 0
    while True:
        # COMPLETAR: si ya hizo TOPE llamadas, devolver "cortada" y no hacer ninguna más.
        respuesta = modelo(tarea, llamadas)
        llamadas += 1
        if respuesta == "listo":
            return "lista", llamadas
