"""Tu control. Las dos funciones devuelven True si el resumen lo dice, y False si no.

frases es la lista de frases de un resumen, cada una como texto.
nombra(frase, dato) da True si la frase trae ese dato. Con un dato vacío, da True.
"""
from comun import nombra


def esta_hecho(id_evento, dato, frases):
    """¿Alguna frase nombra el evento y su dato?"""
    return False  # falta escribirla


def esta_relacion(ids, dato, frases):
    """¿Alguna frase junta todos los eventos con el dato que comparten?"""
    return False  # falta escribirla
