"""Una versión de juguete del asistente. Le pregunta al modelo hasta que el modelo diga «listo»."""

# Cuántas llamadas al modelo puede hacer una tarea, como máximo.
TOPE = 30


def atender(tarea, modelo):
    """Devuelve ("lista", llamadas) o ("cortada", llamadas)."""
    llamadas = 0
    while True:
        if llamadas >= TOPE:
            return "cortada", llamadas
        respuesta = modelo(tarea, llamadas)
        llamadas += 1
        if respuesta == "listo":
            return "lista", llamadas
