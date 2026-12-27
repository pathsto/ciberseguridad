"""Las reglas que frenan un plan. La primera está hecha. Completá las otras tres y decidir."""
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
    # COMPLETAR 1, en este orden:
    # - si entre desde y hasta no hay ningún puerto de ADMINISTRACION, pasa;
    # - si el origen no se sabe, no se sabe;
    # - si el origen está en INTERNET, frena; si no, pasa.
    return None


def comodin(cambio):
    """D3. Una política nombra cada acción y cada depósito. Adentro de un depósito, el * vale."""
    if not queda(cambio, "nube_politica"):
        return PASA
    permitidas, rutas = valor(cambio, "acciones"), valor(cambio, "sobre")
    if NO_SE_SABE in (permitidas, rutas):
        return NO_SE_SABE
    # COMPLETAR 2.
    # - si alguna acción tiene un "*", frena;
    # - si el depósito de alguna ruta tiene un "*", frena. Usá deposito_de(ruta);
    # - si no, pasa.
    return None


def borrado(cambio):
    """D4. Ninguna base ni depósito se borra en un cambio común."""
    # COMPLETAR 3. Si el tipo está en CON_DATOS y alguna de las acciones(cambio) es "delete", frena. Si no, pasa.
    return None


def decidir(resultados):
    """Junta lo que contestaron las reglas, en una lista, y devuelve la decisión del plan."""
    # COMPLETAR 4. Si una sola regla frena, el plan se frena. Si ninguna frena y alguna no sabe, no se sabe. Si no, pasa.
    return None
