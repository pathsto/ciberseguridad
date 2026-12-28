"""¿Qué puede llegar a qué? Contesta una conexión con lo que dice el archivo de una red."""
from ipaddress import ip_address, ip_network

from piezas import LLEGA, SIN_DIRECCION, SIN_PERMISO, SIN_RUTA, lados, reglas_que_aplican


def contiene(rango, direccion):
    """¿La dirección está dentro del rango? Los dos llegan como texto: "10.20.1.0/24" y "10.20.1.10"."""
    raise NotImplementedError("hueco 1")  # ip_address convierte una dirección; ip_network, un rango. Después, in


def hay_ruta(red, maquina, direccion):
    """¿Alguna ruta de la subred de esta máquina contiene esa dirección?"""
    raise NotImplementedError("hueco 2")  # mirá cada ruta: que valga para la subred y que contenga la dirección


def decide(reglas):
    """De las reglas que hablan de esta conexión, la que decide. Si no hay ninguna, None."""
    raise NotImplementedError("hueco 3")  # gana el número más chico; si empatan, la que rechaza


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
    raise NotImplementedError("hueco 4")  # paso 2, la ruta de cada lado; paso 3, el permiso de cada lado
