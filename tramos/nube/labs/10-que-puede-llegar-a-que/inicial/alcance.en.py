"""What can reach what? Answers a connection with what a network's file says."""
from ipaddress import ip_address, ip_network

from piezas import LLEGA, SIN_DIRECCION, SIN_PERMISO, SIN_RUTA, lados, reglas_que_aplican


def contiene(rango, direccion):
    """Is the address inside the range? Both arrive as text: "10.20.1.0/24" and "10.20.1.10"."""
    raise NotImplementedError("gap 1")  # ip_address converts an address; ip_network, a range. Then, in


def hay_ruta(red, maquina, direccion):
    """Does any route of this machine's subnet contain that address?"""
    raise NotImplementedError("gap 2")  # look at each route: it has to be valid for the subnet and contain the address


def decide(reglas):
    """Of the rules about this connection, the one that decides. If there are none, None."""
    raise NotImplementedError("gap 3")  # the smallest number wins; if they tie, the one that rejects


def permiso(red, maquina, sentido, otra, puerto):
    """Already done. Returns whether it is allowed, and the id of the rule that decided, or None if it was the default."""
    regla = decide(reglas_que_aplican(red, maquina, sentido, otra, puerto, contiene))
    if regla is None:
        return red["por_defecto"][sentido] == "permitir", None
    return regla["accion"] == "permitir", regla["id"]


def contestar(red, desde, hacia, puerto):
    """Returns two things: the result and the id of the rule that decided, or None."""
    partes = lados(red, desde, hacia)
    # Step 1, already done: if the other end is on the internet, this machine needs a public address.
    for maquina, sentido, otra in partes:
        if otra["maquina"] is None and maquina["publica"] is None:
            return SIN_DIRECCION, None
    raise NotImplementedError("gap 4")  # step 2, the route of each side; step 3, the permission of each side
