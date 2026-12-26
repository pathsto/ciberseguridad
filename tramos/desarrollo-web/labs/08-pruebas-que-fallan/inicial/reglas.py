"""Qué acepta el servidor en un arreglo nuevo. / What the server accepts in a new repair."""

SECTORES = ["Escalera", "Garaje", "Lavadero", "Patio", "Terraza"]


def limpiar(formulario):
    return {campo: formulario.get(campo, "").strip() for campo in ("titulo", "detalle", "sector")}


def buscar_errores(datos):
    errores = {}
    if not datos["titulo"]:
        errores["titulo"] = "Escribí un título."
    elif len(datos["titulo"]) > 80:
        errores["titulo"] = "El título puede tener hasta 80 caracteres."
    if datos["sector"] not in SECTORES:
        errores["sector"] = "Elegí un sector de la lista."
    return errores
