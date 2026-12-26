"""Qué datos se aceptan. / Which data is accepted."""

CAMPOS = ("titulo", "detalle", "sector")
SECTORES = ("Escalera", "Garaje", "Lavadero", "Patio", "Terraza")


def limpiar(datos):
    """Los tres campos, sin espacios en las puntas; None si no es texto. Lo demás se ignora.
    The three fields, without spaces at the ends; None if it isn't text. The rest is ignored."""
    valores = {campo: datos.get(campo, "") for campo in CAMPOS}
    return {campo: valor.strip() if isinstance(valor, str) else None for campo, valor in valores.items()}


def buscar_errores(datos):
    """Un mensaje por cada campo que no cumple. / One message for each field that breaks a rule."""
    errores = {}
    if not datos["titulo"]:
        errores["titulo"] = "Escribí un título."
    elif len(datos["titulo"]) > 80:
        errores["titulo"] = "El título puede tener hasta 80 caracteres."
    if datos["detalle"] is None:
        errores["detalle"] = "El detalle va en texto."
    if datos["sector"] not in SECTORES:
        errores["sector"] = "Elegí un sector de la lista."
    return errores
