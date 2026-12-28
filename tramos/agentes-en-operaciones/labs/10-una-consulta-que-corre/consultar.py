"""El programa que corre las consultas del agente. Completá las cuatro funciones, en orden."""
import sqlite3

from comun import completa, direccion

PERMITIDAS = ("ingresos", "equipos")


def autorizar(accion, tabla, columna, base, origen):
    """SQLite la llama mientras prepara cada consulta, una vez por cada cosa que la consulta quiere hacer."""
    # 1. Hoy deja pasar todo. Dejá pasar solo lo que hace falta y rechazá el resto.
    return sqlite3.SQLITE_OK


def abrir(ruta):
    """Abre la base con los dos límites."""
    # 2. Abrila en modo de solo lectura y registrá autorizar.
    conexion = sqlite3.connect(ruta)
    return conexion


def consultar(conexion, pedido, tope=100):
    """Corre el SQL de un pedido y devuelve la respuesta: final, filas, cortado, completa y motivo."""
    sql = pedido["sql"]
    respuesta = {"final": "error", "filas": [], "cortado": False, "completa": completa(pedido), "motivo": ""}
    if ":desde" not in sql or ":hasta" not in sql:
        respuesta["motivo"] = "el SQL no usa :desde y :hasta, y no se sabe qué período miró"
        return respuesta
    # 3. Corré el SQL, guardá hasta `tope` filas, anotá si había más y elegí uno de los cuatro finales.
    return respuesta


def frase(pedido, respuesta):
    """Lo que lee la persona: qué se buscó, dónde, entre qué horas y cuántas filas hubo."""
    # 4. Armala con los datos del pedido y de la respuesta.
    return ""
