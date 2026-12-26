"""Qué roles entran a cada parte. Los datos de cada grupo se miran en rutas.py."""

EQUIPO = ("coordinacion", "prestamos", "deposito", "sistemas", "tesoreria")

ROLES = {
    "pedir": ("grupo",),
    "entregar": ("deposito",),
    "devolver": ("deposito",),
    "informe": ("coordinacion", "tesoreria"),
}


def puede(persona, accion):
    """Lo que no figura en ROLES queda abierto a cualquiera que haya entrado."""
    return accion not in ROLES or persona["rol"] in ROLES[accion]
