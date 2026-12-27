"""A policy evaluator for studying. It does not replace the provider's, which looks at more types of policy."""
from piezas import (NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO,
                    coincide, como_lista, dato, forma_rara, quien_coincide, sentencias)

ELEMENTOS = ["Sid", "Effect", "Principal", "Action", "Resource", "Condition"]
OPERADORES = ["StringEquals", "StringLike", "StringNotEquals"]


def accion_coincide(sentencia, pedido):
    """Action matches. Done for you. In actions, upper and lower case don't matter."""
    for patron in como_lista(sentencia["Action"]):
        if coincide(patron.lower(), pedido["accion"].lower()):
            return True
    return False


def recurso_coincide(sentencia, pedido):
    """Resource matches. Gap 1. In resources, upper and lower case do matter."""
    raise NotImplementedError("gap 1")


def desconocido(sentencia):
    """Unknown. Gap 2. The first element or operator that is not in the two lists, or None."""
    raise NotImplementedError("gap 2")


def comparacion_cumple(operador, valores, valor):
    """Comparison is met. Gap 3. valores (values) is a list; valor (value) is what the request carries, or None if it doesn't carry it."""
    raise NotImplementedError("gap 3")


def condiciones_cumplen(sentencia, pedido):
    """Conditions are met. Done for you. All of them have to be met."""
    for operador, claves in sentencia.get("Condition", {}).items():
        for clave, valores in claves.items():
            if not comparacion_cumple(operador, como_lista(valores), dato(pedido, clave)):
                return False
    return True


def sentencia_coincide(sentencia, pedido):
    """Statement matches. Done for you. Who, what, on what and when."""
    return (quien_coincide(sentencia, pedido) and accion_coincide(sentencia, pedido)
            and recurso_coincide(sentencia, pedido) and condiciones_cumplen(sentencia, pedido))


def decidir(pedido, politicas):
    """Decide. Returns two things: the result and what decided it."""
    raro = forma_rara(politicas, pedido)
    if raro:
        return NO_SE, raro
    for sid, sentencia in sentencias(politicas):
        if desconocido(sentencia):
            return NO_SE, desconocido(sentencia)
    # Gap 4. From here on, everything in the policies can be evaluated.
    # sentencia_coincide(sentencia, pedido) says whether a statement is about this request.
    # Return PROHIBIDO (“it is forbidden”), sid or PERMITIDO (“allowed”), sid or SIN_PERMISO (“there is no permission”), None.
    raise NotImplementedError("gap 4")
