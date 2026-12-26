"""Quién puede hacer qué. Lo que no figura, no se puede.
Who can do what. Whatever isn't listed isn't allowed."""
from flask import abort, g

from base import buscar_arreglo, listar_arreglos

# Para cada rol, sus acciones y sobre qué arreglos. / For each role, its actions and on which repairs.
PERMISOS = {
    "vive": {"listar": "propios", "ver": "propios", "cargar": "todos"},
    "mantenimiento": {"listar": "todos", "ver": "todos"},
    "agente": {"listar": "todos", "ver": "todos", "cargar": "todos"},
}

# Rutas que no preguntan quién es. / Routes that don't ask who it is.
PUBLICAS = {"entrar", "salir", "ver_estado", "static"}

# Las demás: el nombre de la función y la acción que pide. / The rest: the function's name and its action.
ACCIONES = {
    "ver_lista": "listar",
    "ver_arreglo": "ver",
    "api_listar": "listar",
    "api_ver": "ver",
    "api_cargar": "cargar",
}


def puede(persona, accion, arreglo=None):
    alcance = PERMISOS.get(persona["rol"], {}).get(accion)
    if alcance == "propios" and arreglo is not None:
        return arreglo["creado_por"] == persona["id"]
    return alcance is not None


def visibles():
    """Los arreglos que puede ver quien pide. / The repairs that whoever is asking can see."""
    return [arreglo for arreglo in listar_arreglos() if puede(g.persona, "ver", arreglo)]


def pedir_arreglo(numero):
    """Ese arreglo, o un 404 si no está o no puede verlo. / That repair, or a 404 if missing or not visible."""
    arreglo = buscar_arreglo(numero)
    if arreglo is None or not puede(g.persona, "ver", arreglo):
        abort(404, description="Ese arreglo no está.")
    return arreglo
