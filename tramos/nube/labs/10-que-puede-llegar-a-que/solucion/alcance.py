"""¿Qué puede llegar a qué? Contesta una conexión con lo que dice el archivo de una red."""
from ipaddress import ip_address, ip_network

from piezas import LLEGA, SIN_DIRECCION, SIN_PERMISO, SIN_RUTA, lados, reglas_que_aplican


def contiene(rango, direccion):
    """¿La dirección está dentro del rango? Los dos llegan como texto: "10.20.1.0/24" y "10.20.1.10"."""
    return ip_address(direccion) in ip_network(rango)


def hay_ruta(red, maquina, direccion):
    """¿Alguna ruta de la subred de esta máquina contiene esa dirección?"""
    for ruta in red["rutas"]:
        if maquina["subred"] in ruta["subredes"] and contiene(ruta["destino"], direccion):
            return True
    return False


def decide(reglas):
    """De las reglas que hablan de esta conexión, la que decide. Si no hay ninguna, None."""
    elegida = None
    for regla in reglas:
        if elegida is None or regla["prioridad"] < elegida["prioridad"]:
            elegida = regla
        elif regla["prioridad"] == elegida["prioridad"] and regla["accion"] == "rechazar":
            elegida = regla
    return elegida


def permiso(red, maquina, sentido, otra, puerto):
    """Ya está hecha. Devuelve si se permite, y el id de la regla que decidió, o None si fue lo de por defecto."""
    regla = decide(reglas_que_aplican(red, maquina, sentido, otra, puerto, contiene))
    if regla is None:
        return red["por_defecto"][sentido] == "permitir", None
    return regla["accion"] == "permitir", regla["id"]


def contestar(red, desde, hacia, puerto):
    """Devuelve dos cosas: el resultado y el id de la regla que decidió, o None."""
    partes = lados(red, desde, hacia)
    # Paso 1, ya hecho: si la otra punta está en internet, esta máquina necesita una dirección pública.
    for maquina, sentido, otra in partes:
        if otra["maquina"] is None and maquina["publica"] is None:
            return SIN_DIRECCION, None
    for maquina, sentido, otra in partes:
        if not hay_ruta(red, maquina, otra["direccion"]):
            return SIN_RUTA, None
    for maquina, sentido, otra in partes:
        permitido, regla = permiso(red, maquina, sentido, otra, puerto)
        if not permitido:
            return SIN_PERMISO, regla
    return LLEGA, regla
