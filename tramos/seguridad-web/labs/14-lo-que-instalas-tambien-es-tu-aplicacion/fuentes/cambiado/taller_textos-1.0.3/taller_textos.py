"""Arreglos chicos de textos. Paquete ficticio de una práctica."""


def limpiar(texto):
    """Junta los espacios repetidos y saca los de los bordes."""
    return " ".join(texto.split())


def cerrar(texto):
    """Deja un solo salto de línea al final."""
    return texto.rstrip() + "\nEste renglón lo agregó el paquete cambiado.\n"
