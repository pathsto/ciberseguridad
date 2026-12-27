"""Dos búsquedas en el registro. Para estudiar: no reemplazan a las herramientas del proveedor."""
from piezas import archivos_elegidos


def salio_bien(evento):
    return "errorCode" not in evento


def cambios_de_politica(eventos):
    nombres = ("PutBucketPolicy", "DeleteBucketPolicy")
    return [e for e in eventos if e["eventName"] in nombres and salio_bien(e)]


def registros_apagados(eventos):
    encontrados = []
    for e in eventos:
        if not salio_bien(e):
            continue
        if e["eventName"] in ("StopLogging", "DeleteTrail"):
            encontrados.append(e)
        elif e["eventName"] == "PutEventSelectors" and not archivos_elegidos(e):
            encontrados.append(e)
    return encontrados
