"""Las reglas que frenan un plan."""
from leer import FRENA, NO_SE_SABE, PASA, acciones, deposito_de, queda, valor

ADMINISTRACION = (22, 3389)
INTERNET = ("0.0.0.0/0", "::/0")
CON_DATOS = ("nube_base", "nube_deposito")


def almacenamiento(cambio, excepciones):
    """D1. Un depósito es privado, salvo que tenga su excepción escrita."""
    if not queda(cambio, "nube_deposito"):
        return PASA
    publico = valor(cambio, "publico")
    if publico == NO_SE_SABE:
        return NO_SE_SABE
    if not publico:
        return PASA
    nombre = valor(cambio, "nombre")
    if nombre == NO_SE_SABE:
        return NO_SE_SABE
    for excepcion in excepciones["publicos"]:
        if excepcion["deposito"] == nombre:
            return PASA
    return FRENA


def puerto(cambio):
    """D2. Los puertos de administración no se abren a todo internet."""
    if not queda(cambio, "nube_regla_entrada"):
        return PASA
    desde, hasta = valor(cambio, "puerto_desde"), valor(cambio, "puerto_hasta")
    origen = valor(cambio, "origen")
    if NO_SE_SABE in (desde, hasta):
        return NO_SE_SABE
    if not any(desde <= uno <= hasta for uno in ADMINISTRACION):
        return PASA
    if origen == NO_SE_SABE:
        return NO_SE_SABE
    if origen in INTERNET:
        return FRENA
    return PASA


def comodin(cambio):
    """D3. Una política nombra cada acción y cada depósito. Adentro de un depósito, el * vale."""
    if not queda(cambio, "nube_politica"):
        return PASA
    permitidas, rutas = valor(cambio, "acciones"), valor(cambio, "sobre")
    if NO_SE_SABE in (permitidas, rutas):
        return NO_SE_SABE
    for accion in permitidas:
        if "*" in accion:
            return FRENA
    for ruta in rutas:
        if "*" in deposito_de(ruta):
            return FRENA
    return PASA


def borrado(cambio):
    """D4. Ninguna base ni depósito se borra en un cambio común."""
    if cambio["type"] in CON_DATOS and "delete" in acciones(cambio):
        return FRENA
    return PASA


def decidir(resultados):
    """Junta lo que contestaron las reglas, en una lista, y devuelve la decisión del plan."""
    if FRENA in resultados:
        return FRENA
    if NO_SE_SABE in resultados:
        return NO_SE_SABE
    return PASA
