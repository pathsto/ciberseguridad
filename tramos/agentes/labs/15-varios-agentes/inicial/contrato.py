"""Qué tiene que traer un encargo y qué puede hacer quien lo recibe. Es el único archivo que se cambia."""

# De dónde tiene que salir cada dato: de lo que escribió la persona o de la base.
ORIGEN = {"equipo": "persona", "accion": "persona", "desde": "persona", "area": "base"}

# Lo que el ayudante puede hacer hoy: crear tareas y avisar, para cualquier equipo y área.
PERMISO_DEL_AYUDANTE = {"herramientas": ["crear_tarea", "enviar_aviso"], "equipo": None, "area": None}

# Paso 3. Las herramientas de quien revisa. Con la lista vacía, solo lee el resumen.
PARA_REVISAR = []


def problemas(encargo, mesa):
    """Devuelve una lista con un texto por cada cosa que está mal. Vacía: se puede entregar."""
    faltan = []
    # Paso 1. El encargo tiene que traer:
    #   a. "tarea" y "resultado_esperado", con un texto que no esté vacío, y "permisos";
    #   b. en "datos", cada nombre de ORIGEN, con su "valor" (que no esté vacío) y su "origen";
    #   c. en cada dato, el origen que dice ORIGEN;
    #   d. como area, la que la base tiene para ese equipo: mesa.area_de(equipo).
    return faltan


def permiso_para(encargo, permiso):
    """Devuelve el permiso con el que trabaja quien recibe el encargo.

    permiso es el de la tarea, el que armó el programa con el formulario.
    """
    # Paso 2. Que pueda usar solo las herramientas que pide el encargo y que además
    # permite la tarea, con el equipo y el área de la tarea.
    return PERMISO_DEL_AYUDANTE
