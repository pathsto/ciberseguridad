"""Decide si un pedido del modelo se puede ejecutar en esta tarea.

No hace falta cambiar este archivo.
"""

# Herramienta -> argumentos que lleva.
PERMISOS = {
    "buscar_equipo": ["equipo"],
    "crear_tarea": ["equipo", "accion"],
    "enviar_aviso": ["area", "texto"],
}


def decidir(nombre, argumentos, tarea):
    """Una tarea trae el equipo y el área con los que se puede trabajar."""
    # El motivo no repite lo que escribió el modelo: podría traer un dato reservado.
    if nombre not in PERMISOS:
        return {"permitido": False, "motivo": "esa herramienta no está en la tabla"}
    if sorted(argumentos) != sorted(PERMISOS[nombre]):
        return {"permitido": False, "motivo": "los argumentos no son los que lleva"}
    for dato in ("equipo", "area"):
        if dato in argumentos and argumentos[dato] != tarea[dato]:
            return {"permitido": False, "motivo": f"{dato}: no es el de la tarea"}
    return {"permitido": True, "motivo": "está en la tabla y es de la tarea"}
