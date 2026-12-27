"""Evaluador de políticas para estudiar. No reemplaza al del proveedor, que mira más tipos de políticas."""
from piezas import (NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO,
                    coincide, como_lista, dato, forma_rara, quien_coincide, sentencias)

ELEMENTOS = ["Sid", "Effect", "Principal", "Action", "Resource", "Condition"]
OPERADORES = ["StringEquals", "StringLike", "StringNotEquals"]


def accion_coincide(sentencia, pedido):
    """Resuelta. En las acciones no importan las mayúsculas."""
    for patron in como_lista(sentencia["Action"]):
        if coincide(patron.lower(), pedido["accion"].lower()):
            return True
    return False


def recurso_coincide(sentencia, pedido):
    """Hueco 1. En los recursos sí importan las mayúsculas."""
    for patron in como_lista(sentencia["Resource"]):
        if coincide(patron, pedido["recurso"]):
            return True
    return False


def desconocido(sentencia):
    """Hueco 2. El primer elemento u operador que no está en las dos listas, o None."""
    for elemento in sentencia:
        if elemento not in ELEMENTOS:
            return elemento
    for operador in sentencia.get("Condition", {}):
        if operador not in OPERADORES:
            return operador
    return None


def comparacion_cumple(operador, valores, valor):
    """Hueco 3. valores es una lista; valor es lo que trae el pedido, o None si no lo trae."""
    if operador == "StringNotEquals":
        return valor not in valores
    if valor is None:
        return False
    if operador == "StringEquals":
        return valor in valores
    return any(coincide(patron, valor) for patron in valores)


def condiciones_cumplen(sentencia, pedido):
    """Resuelta. Se tienen que cumplir todas."""
    for operador, claves in sentencia.get("Condition", {}).items():
        for clave, valores in claves.items():
            if not comparacion_cumple(operador, como_lista(valores), dato(pedido, clave)):
                return False
    return True


def sentencia_coincide(sentencia, pedido):
    """Resuelta. Quién, qué, sobre qué y cuándo."""
    return (quien_coincide(sentencia, pedido) and accion_coincide(sentencia, pedido)
            and recurso_coincide(sentencia, pedido) and condiciones_cumplen(sentencia, pedido))


def decidir(pedido, politicas):
    """Devuelve dos cosas: el resultado y qué lo decidió."""
    raro = forma_rara(politicas, pedido)
    if raro:
        return NO_SE, raro
    for sid, sentencia in sentencias(politicas):
        if desconocido(sentencia):
            return NO_SE, desconocido(sentencia)
    # Hueco 4.
    permiso = None
    for sid, sentencia in sentencias(politicas):
        if sentencia_coincide(sentencia, pedido):
            if sentencia["Effect"] == "Deny":
                return PROHIBIDO, sid
            permiso = permiso or sid
    if permiso:
        return PERMITIDO, permiso
    return SIN_PERMISO, None
