"""Qué datos se aceptan. / Which data is accepted."""

CAMPOS = ("titulo", "detalle", "sector")
SECTORES = ("Escalera", "Garaje", "Lavadero", "Patio", "Terraza")
ESTADOS = ("nuevo", "en_curso", "cerrado")


def limpiar(formulario):
    """Los tres campos, sin espacios en las puntas. Lo demás se ignora.
    The three fields, without spaces at the ends. Everything else is ignored."""
    return {campo: formulario.get(campo, "").strip() for campo in CAMPOS}


def buscar_errores(datos):
    """Un mensaje por cada campo que no cumple. / One message for each field that breaks a rule."""
    errores = {}
    if not datos["titulo"]:
        errores["titulo"] = "Escribí un título."
    elif len(datos["titulo"]) > 80:
        errores["titulo"] = "El título puede tener hasta 80 caracteres."
    if datos["sector"] not in SECTORES:
        errores["sector"] = "Elegí un sector de la lista."
    return errores
