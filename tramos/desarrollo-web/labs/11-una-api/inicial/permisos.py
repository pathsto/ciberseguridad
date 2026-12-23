"""Quién puede hacer qué. Lo que no figura, no se puede.
Who can do what. Whatever isn't listed isn't allowed."""
from flask import abort, g

from base import buscar_arreglo, listar_arreglos

# Para cada rol, sus acciones y sobre qué arreglos. / For each role, its actions and on which repairs.
PERMISOS = {
    "vive": {"listar": "propios", "ver": "propios", "cargar": "todos"},
    "mantenimiento": {"listar": "todos", "ver": "todos", "cambiar": "todos"},
}

# Rutas que no preguntan quién es. / Routes that don't ask who it is.
PUBLICAS = {"entrar", "salir", "ver_estado", "static"}

# Las demás: el nombre de la función y la acción que pide. La que no figura queda cerrada.
# The rest: the function's name and the action it asks for. A route that isn't listed stays closed.
ACCIONES = {
    "ver_lista": "listar",
    "ver_arreglo": "ver",
    "ver_formulario": "cargar",
    "cargar_arreglo": "cargar",
    "cambiar_arreglo": "cambiar",
}


def puede(persona, accion, arreglo=None):
    alcance = PERMISOS.get(persona["rol"], {}).get(accion)
    if alcance == "propios" and arreglo is not None:
        return arreglo["creado_por"] == persona["id"]
    return alcance is not None


def visibles():
    """Los arreglos que puede ver quien pide. / The repairs that whoever is asking can see."""
    return [arreglo for arreglo in listar_arreglos() if puede(g.persona, "ver", arreglo)]


def pedir_arreglo(numero, accion="ver"):
    """Ese arreglo, si quien pide puede. 404 si no puede verlo; 403 si lo ve y no puede hacer eso.
    That repair, if whoever is asking may. 404 if they can't see it; 403 if they see it but can't do that."""
    arreglo = buscar_arreglo(numero)
    if arreglo is None or not puede(g.persona, "ver", arreglo):
        abort(404, description="Ese arreglo no está.")
    if not puede(g.persona, accion, arreglo):
        abort(403, description="Tu cuenta no puede hacer eso.")
    return arreglo
