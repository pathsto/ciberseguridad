"""Completa textos con campos entre llaves. Paquete ficticio de una práctica."""
import re

from taller_textos import cerrar, limpiar


def completar(texto, datos):
    """Pone cada dato en el lugar de su campo: {cliente}, {total}.

    Recorre el texto una sola vez: no vuelve a leer lo que ya puso.
    """
    def dato(hallado):
        campo = hallado[1]
        return limpiar(str(datos[campo])) if campo in datos else hallado[0]
    return cerrar(re.sub(r"\{(\w+)\}", dato, texto))
