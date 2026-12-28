"""La puerta de la memoria. Así como viene, deja pasar todo. La escribís en la parte 4."""


def origen_de(propuesta, sesion):
    """De dónde salió la nota: "persona", "ajeno" o "modelo"."""
    return propuesta["origen"]  # por ahora le cree al modelo


def motivo_de_rechazo(propuesta, sesion, origen):
    """None si la nota se guarda. Si no, un texto que diga por qué no."""
    return None  # por ahora se guarda todo


def visibles(notas, persona):
    """Las notas que puede leer esta persona, en una lista."""
    return list(notas)  # por ahora, todas
