"""The rules that stop a plan. The first one is done. Complete the other three and decidir."""
from leer import FRENA, NO_SE_SABE, PASA, acciones, deposito_de, queda, valor

ADMINISTRACION = (22, 3389)
INTERNET = ("0.0.0.0/0", "::/0")
CON_DATOS = ("nube_base", "nube_deposito")


def almacenamiento(cambio, excepciones):
    """D1. A bucket is private, unless it has its written exception."""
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
    """D2. Administration ports are not opened to the whole internet."""
    if not queda(cambio, "nube_regla_entrada"):
        return PASA
    desde, hasta = valor(cambio, "puerto_desde"), valor(cambio, "puerto_hasta")
    origen = valor(cambio, "origen")
    if NO_SE_SABE in (desde, hasta):
        return NO_SE_SABE
    # COMPLETE 1, in this order:
    # - if there is no port from ADMINISTRACION between desde and hasta, it passes (PASA);
    # - if the source (origen) isn't known, it isn't known (NO_SE_SABE);
    # - if the source is in INTERNET, it stops (FRENA); if not, it passes.
    return None


def comodin(cambio):
    """D3. A policy names each action and each bucket. Inside a bucket, the * is fine."""
    if not queda(cambio, "nube_politica"):
        return PASA
    permitidas, rutas = valor(cambio, "acciones"), valor(cambio, "sobre")
    if NO_SE_SABE in (permitidas, rutas):
        return NO_SE_SABE
    # COMPLETE 2.
    # - if any action has a "*", it stops (FRENA);
    # - if the bucket of any path has a "*", it stops. Use deposito_de(ruta);
    # - if not, it passes (PASA).
    return None


def borrado(cambio):
    """D4. No database or bucket is deleted in an ordinary change."""
    # COMPLETE 3. If the type is in CON_DATOS and any of the acciones(cambio) is "delete", it stops. If not, it passes.
    return None


def decidir(resultados):
    """Puts together what the rules answered, in a list, and returns the plan's decision."""
    # COMPLETE 4. If a single rule stops, the plan is stopped. If none stops and one doesn't know, it isn't known. If not, it passes.
    return None
