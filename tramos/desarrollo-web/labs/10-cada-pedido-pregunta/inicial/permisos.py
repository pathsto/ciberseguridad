"""Quién puede hacer qué. / Who is allowed to do what."""

PUBLICA = "publica"

# Cada ruta, por el nombre de su función, con su acción o con PUBLICA.
# Each route, by the name of its function, with its action or with PUBLICA (public).
RUTAS = {
    "entrar": PUBLICA,
    # Parte 5: faltan las demás. / Part 5: the others are missing.
}

# Acciones que dependen de cuál arreglo sea: las pregunta la ruta, que sabe el número.
# Actions that depend on which repair it is: the route asks, since it knows the number.
SOBRE_UN_ARREGLO = ("ver", "cambiar_estado")


def puede(persona, accion, arreglo=None):
    """True si esa persona puede hacer esa acción, con ese arreglo si hace falta.
    True if that person may do that action, with that repair if one is needed."""
    # Parte 3: todavía deja pasar todo. / Part 3: it still lets everything through.
    return True
