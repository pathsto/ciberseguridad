"""Completa textos con campos entre llaves. Paquete ficticio de una práctica."""
from taller_textos import cerrar, limpiar


def completar(texto, datos):
    """Pone cada dato en el lugar de su campo: {cliente}, {total}."""
    for campo, valor in datos.items():
        texto = texto.replace("{" + campo + "}", limpiar(str(valor)))
    return cerrar(texto)
