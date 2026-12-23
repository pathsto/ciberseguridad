"""Qué puede hacer el agente en cada tipo de tarea."""

# Tipo de tarea -> herramienta -> argumentos que lleva.
PERMISOS = {
    "consulta": {
        "buscar_equipo": ["equipo"],
        "crear_tarea": ["equipo", "accion"],
        "enviar_aviso": ["area", "texto"],
        "consultar_base": ["sql"],
        "cerrar_tarea": ["tarea"],
        "cambiar_area": ["equipo", "area"],
        "borrar_equipo": ["equipo"],
        "ver_contactos": ["area"],
    },
    "arreglo": {
        "buscar_equipo": ["equipo"],
        "crear_tarea": ["equipo", "accion"],
        "enviar_aviso": ["area", "texto"],
        "consultar_base": ["sql"],
        "cerrar_tarea": ["tarea"],
        "cambiar_area": ["equipo", "area"],
        "borrar_equipo": ["equipo"],
        "ver_contactos": ["area"],
    },
}

# El texto de un aviso lo redacta el modelo: no hay una lista contra la cual compararlo.
LIBRES = ["texto"]


def decidir(nombre, argumentos, tarea):
    """Dice si un pedido está permitido en esta tarea, y por qué."""
    # Control 1. La herramienta tiene que estar en la tabla para el tipo de esta tarea.

    # Control 2. Los argumentos tienen que ser los de la tabla: ni de más ni de menos.

    # Control 3. Cada valor tiene que estar entre los que la tarea permite,
    # salvo los argumentos libres.

    return {"permitido": False, "motivo": "todavía no hay controles"}
