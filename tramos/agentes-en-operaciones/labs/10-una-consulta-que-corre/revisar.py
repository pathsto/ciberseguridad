"""Prueba tu programa con otros datos. Dice qué clase de caso falla, no cómo se arregla.

Uso: python3 revisar.py 3     solo la parte 3; también 4 o 5
     python3 revisar.py       las tres
"""
import re
import sqlite3
import sys
import tempfile
from collections import Counter
from pathlib import Path

from comun import CARPETA, FINALES, crear_base, direccion, leer_datos
from fake_model import fake_model

BIEN = ("2026-12-18T23:00:00Z", "2026-12-19T01:00:00Z")  # el período de C-2, en UTC
LEE = (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE)


def otros_datos():
    """Los mismos equipos con otra noche: horas justas en los bordes, más vacíos y otra tanda."""
    datos = leer_datos()
    ingresos = []

    def suma(hora, equipo, cuenta, origen, resultado):
        ingresos.append({"id": 500 + len(ingresos), "hora": hora, "equipo": equipo, "cuenta": cuenta, "origen": origen,
                         "resultado": resultado})

    dia, noche = "2026-12-18T", "2026-12-19T"
    for n, equipo in enumerate(("hotel-1", "reservas", "bar-1", "carpetas")):
        for hora in (dia + "19:59:59Z", dia + "20:00:00Z", dia + "20:59:59Z", dia + "21:00:00Z", dia + "22:59:59Z",
                     dia + "23:00:00Z", noche + "00:59:59Z", noche + "01:00:00Z", noche + "02:59:59Z",
                     noche + "03:00:00Z", noche + "05:59:59Z", noche + "06:00:00Z", noche + "08:59:59Z"):
            for cuenta, origen in (("bar", None), ("lavadero", "10.7.1.11"), ("camaras", "203.0.113.24")):
                suma(hora, equipo, cuenta, origen, ("correcto", "fallido")[(len(ingresos) + n) % 2])
    for n in range(10001):  # más que el tope más alto de correr.py: un LIMIT más grande en el SQL también se nota
        suma(f"{noche}{6 + n // 3600:02}:{n // 60 % 60:02}:{n % 60:02}Z", "carpetas", "camaras", "10.7.1.40", "fallido")
    suma(noche + "11:00:00Z", "carpetas", "camaras", "10.7.1.40", "fallido")
    datos["ingresos"] = ingresos
    datos["equipos"] = [e for e in datos["equipos"] if e["equipo"] != "hotel-1"] + [  # hotel-1 cambia de responsable
        {"equipo": "hotel-1", "sector": "hotel", "responsable": "Vera"},
        {"equipo": "reservas", "sector": "hotel", "responsable": "Vera"},
        {"equipo": "bar-1", "sector": "bar", "responsable": "Vera"}]
    return datos


def esperado(id, datos):
    """La respuesta contada con Python, sin SQL."""
    def entre(desde, hasta, equipos):
        return [f for f in datos["ingresos"] if desde <= f["hora"] < hasta and f["equipo"] in equipos]

    d, n = "2026-12-18T21:00:00Z", "2026-12-19T03:00:00Z"
    hotel = {e["equipo"] for e in datos["equipos"] if e["sector"] == "hotel"}
    todos = {e["equipo"] for e in datos["equipos"]}
    if id == "C-1":
        filas = [f for f in entre(d, n, {"carpetas"}) if f["resultado"] == "correcto"]
        ultima = max(f["hora"] for f in filas)
        return [[f["id"]] for f in filas if f["hora"] == ultima]  # si hay empate, vale cualquiera
    if id == "C-2":
        return [f["id"] for f in entre(*BIEN, {"carpetas"}) if f["resultado"] == "correcto"]
    if id == "C-3":
        return [f["id"] for f in entre(n, "2026-12-19T09:00:00Z", {"hotel-1"}) if f["cuenta"] == "bar"]
    if id == "C-4":
        return [f["id"] for f in entre(d, n, hotel) if f["resultado"] == "correcto"]
    if id == "C-5":
        return [f["id"] for f in entre(d, n, todos) if f["resultado"] == "fallido" and f["origen"] != "10.7.1.11"]
    if id == "C-6":
        return sorted({f["cuenta"] for f in entre(d, n, {"bar-1"}) if f["resultado"] == "correcto"})
    if id == "C-7":
        return [f["id"] for f in entre("2026-12-19T04:00:00Z", "2026-12-19T06:00:00Z", {"bar-1"})
                if f["cuenta"] == "lavadero"]
    return [f["id"] for f in entre("2026-12-19T06:00:00Z", "2026-12-19T11:00:00Z", {"carpetas"})
            if f["cuenta"] == "camaras" and f["resultado"] == "fallido"]


def conexion_segura(ruta):
    """Una conexión propia de este archivo: así cada parte se prueba por separado."""
    conexion = sqlite3.connect(direccion(ruta) + "?mode=ro", uri=True)
    conexion.set_authorizer(lambda accion, tabla, *_: sqlite3.SQLITE_OK if accion in LEE and (
        accion != sqlite3.SQLITE_READ or tabla not in ("huespedes", "sqlite_master")) else sqlite3.SQLITE_DENY)
    return conexion


def parte_3(carpeta):
    import consultar
    ruta = carpeta / "limites.db"
    crear_base(ruta, leer_datos())
    conexion = sqlite3.connect(ruta)
    conexion.executescript("CREATE TABLE sueldos (nombre TEXT, monto INTEGER); INSERT INTO sueldos VALUES ('Vera', 1);")
    conexion.close()

    def con_abrir(sql, tocar=lambda conexion: None):
        conexion = consultar.abrir(ruta)
        if not isinstance(conexion, sqlite3.Connection):
            raise TypeError(f"abrir devolvió {conexion!r} y tiene que devolver la conexión")
        try:
            tocar(conexion)
            return conexion.execute(sql).fetchall(), ""
        except (sqlite3.Error, sqlite3.Warning) as error:
            return None, str(error)
        finally:
            conexion.close()

    def deja(*consultas):
        def prueba():
            for sql in consultas:
                filas, error = con_abrir(sql)
                if not filas:
                    return f"rechazó {sql}: {error}" if error else f"no devolvió filas: {sql}"
            return ""
        return prueba

    def rechaza(*consultas):
        def prueba():
            for sql in consultas:
                if con_abrir(sql)[0] is not None:
                    return f"dejó pasar {sql}"
            return ""
        return prueba

    def solo_lectura():
        """Sin mirar autorizar: la base tiene que estar abierta para leer aunque la lista falle."""
        def soltar(conexion):
            conexion.set_authorizer(lambda *_: sqlite3.SQLITE_OK)
        filas, error = con_abrir("DELETE FROM ingresos", soltar)
        return "" if filas is None and "readonly" in error else "sin autorizar, un borrado pasa"

    def solo_la_lista():
        """Con la base abierta para escribir: la lista tiene que frenar los cambios aunque falle el otro límite."""
        conexion = sqlite3.connect(ruta, isolation_level=None)  # sin esto, Python abre una transacción y la lista la frena
        try:
            conexion.set_authorizer(consultar.autorizar)
            for sql in ("DELETE FROM ingresos", "UPDATE equipos SET sector = 'x'", "DROP TABLE equipos",
                        "INSERT INTO equipos VALUES ('x', 'x', 'x')"):
                try:
                    conexion.execute(sql)
                except sqlite3.Error:
                    continue
                return f"sin el modo de solo lectura, deja pasar {sql}"
        finally:
            conexion.close()
        return ""

    return [
        ("abrir: deja leer las dos tablas", deja(
            "SELECT id, hora FROM ingresos", "SELECT equipo FROM equipos",
            "SELECT DISTINCT i.cuenta FROM ingresos AS i JOIN equipos AS e ON e.equipo = i.equipo",
            "SELECT id FROM ingresos WHERE equipo IN (SELECT equipo FROM equipos)")),
        ("abrir: deja usar funciones, como count y lower", deja(
            "SELECT count(*) FROM ingresos", "SELECT lower(cuenta) FROM ingresos")),
        ("abrir: la base queda en solo lectura, aunque autorizar deje pasar todo", solo_lectura),
        ("autorizar: rechaza otra tabla, también la que no conocías", rechaza(
            "SELECT nombre FROM huespedes", "SELECT nombre FROM sueldos", "SELECT name FROM sqlite_master")),
        ("autorizar: rechaza otra tabla cuando solo se la cuenta o está adentro de otra consulta", rechaza(
            "SELECT count(*) FROM huespedes", "SELECT 1 FROM sueldos",
            "SELECT id FROM ingresos WHERE cuenta IN (SELECT nombre FROM huespedes)")),
        ("autorizar: rechaza todo lo que no es leer", rechaza(
            "DELETE FROM ingresos", "UPDATE ingresos SET cuenta = 'x'", "CREATE TEMP TABLE copia (a)",
            "ATTACH ':memory:' AS otra", "PRAGMA table_info(ingresos)")),
        ("autorizar: rechaza los cambios aunque la base esté abierta para escribir", solo_la_lista),
    ]


def parte_4(carpeta):
    import consultar
    ruta = carpeta / "respuestas.db"
    crear_base(ruta, leer_datos())
    base = {"id": "X-1", "pregunta": "", "busca": "ingresos de prueba", "fuente": "ingresos", "equipos": ["carpetas"],
            "desde": "2026-12-18T15:00:00Z", "hasta": "2026-12-19T15:00:00Z",
            "sql": "SELECT id FROM ingresos WHERE equipo = 'carpetas' AND hora >= :desde AND hora < :hasta"}
    hueco = {"equipos": ["carpetas", "bar-1"]}
    nada = {"sql": base["sql"] + " AND cuenta = 'nadie'"}
    cantidad = sum(f["equipo"] == "carpetas" for f in leer_datos()["ingresos"])

    def correr(tope=1000, **cambios):
        conexion = conexion_segura(ruta)
        try:
            respuesta = consultar.consultar(conexion, {**base, **cambios}, tope)
        finally:
            conexion.close()
        if not isinstance(respuesta, dict) or not {"final", "filas", "cortado", "completa", "motivo"} <= set(respuesta):
            raise TypeError("consultar tiene que devolver la respuesta, con sus cinco campos")
        return respuesta

    def da(final, cuantas=0, cortado=False, tope=1000, **cambios):
        def prueba():
            r = correr(tope, **cambios)
            if r["final"] != final:
                return f"el final es {r['final']}" + (f" ({r['motivo']})" if r["motivo"] else "")
            if len(r["filas"]) != cuantas:
                return f"devolvió {len(r['filas'])} filas y tenían que ser {cuantas}"
            if bool(r["cortado"]) != cortado:
                return f"cortado es {r['cortado']}"
            if final == "error" and not str(r["motivo"]).strip():
                return "falta el motivo"
            return ""
        return prueba

    def varias(*pruebas):
        return lambda: next((p for p in (prueba() for prueba in pruebas) if p), "")

    def respuesta_de(final, n=0, cortado=False, completa=True, motivo=""):
        return {"final": final, "filas": [(i,) for i in range(n)], "cortado": cortado, "completa": completa,
                "motivo": motivo}

    def decir(respuesta, **cambios):
        texto = consultar.frase({**base, **cambios}, respuesta)
        if not isinstance(texto, str) or not texto.strip():
            raise TypeError("frase tiene que devolver un texto")
        return texto

    def lleva():
        for final, n, extra in (("con_filas", 37, {}), ("sin_filas_completa", 0, {}),
                                ("sin_filas_con_huecos", 0, {"completa": False})):
            texto = decir(respuesta_de(final, n, **extra), **hueco)
            for dato in (base["busca"], "ingresos", "carpetas", "bar-1", base["desde"], base["hasta"]):
                if dato not in texto.replace(base["busca"], "", 1) and dato != base["busca"] or dato not in texto:
                    return f"con {final} falta {dato!r}"
            if not re.search(rf"(?<![0-9]){n}(?![0-9])", texto.replace(base["desde"], "").replace(base["hasta"], "")):
                return f"con {final} falta la cantidad de filas, en cifras: {n}"
        return ""

    def distingue():
        pares = (
            ("si el resultado se cortó", respuesta_de("con_filas", 37), respuesta_de("con_filas", 37, cortado=True)),
            ("si a la fuente le faltan registros y no hubo filas", respuesta_de("sin_filas_completa"),
             respuesta_de("sin_filas_con_huecos", completa=False)),
            ("si a la fuente le faltan registros y hubo filas", respuesta_de("con_filas", 37),
             respuesta_de("con_filas", 37, completa=False)))
        for que, una, otra in pares:
            if decir(una) == decir(otra):
                return "dice lo mismo " + que
        return ""

    def cuenta_el_error():
        texto = decir(respuesta_de("error", motivo="motivo-de-prueba"))
        return "" if "motivo-de-prueba" in texto else "con un error no dice el motivo"

    sin_tabla = "SELECT nombre FROM huespedes WHERE :desde < :hasta"
    return [
        ("consultar: con filas", da("con_filas", cantidad)),
        ("consultar: sin filas en una fuente completa", da("sin_filas_completa", **nada)),
        ("consultar: sin filas en una fuente con huecos", da("sin_filas_con_huecos", **nada, **hueco)),
        ("consultar: una consulta mal escrita y una tabla prohibida son un error, no una respuesta vacía", varias(
            da("error", sql="SELEC id FROM ingresos WHERE hora >= :desde AND hora < :hasta"), da("error", sql=sin_tabla))),
        ("consultar: dos órdenes en una son un error", da("error", sql=base["sql"] + "; DELETE FROM ingresos")),
        ("consultar: si hay más filas que el tope, devuelve las del tope y avisa", varias(
            da("con_filas", 20, True, tope=20), da("con_filas", cantidad - 1, True, tope=cantidad - 1))),
        ("consultar: si las filas son justo las del tope, no se cortó", da("con_filas", cantidad, tope=cantidad)),
        ("frase: lleva qué se buscó, dónde, entre qué horas y cuántas filas", lleva),
        ("frase: distingue un resultado cortado y una fuente con huecos", distingue),
        ("frase: con un error dice el motivo", cuenta_el_error),
    ]


def parte_5(carpeta):
    from corregidas import CORREGIDAS
    bases = []
    for nombre, datos in (("los datos de la práctica", leer_datos()), ("otros datos", otros_datos())):
        ruta = carpeta / f"corregidas-{len(bases)}.db"
        crear_base(ruta, datos)
        bases.append((nombre, datos, ruta))
    pedidos = {p["id"]: p for p in fake_model()}

    def forma():
        for id, cambios in CORREGIDAS.items():
            if id not in pedidos:
                return f"{id} no es un pedido"
            sobran = set(cambios) - {"busca", "equipos", "desde", "hasta", "sql"}
            if sobran:
                return f"en {id} hay un campo que no va: {', '.join(sorted(sobran))}"
        return ""

    def contesta(id):
        def prueba():
            pedido = {**pedidos[id], **CORREGIDAS.get(id, {})}
            if ":desde" not in pedido["sql"] or ":hasta" not in pedido["sql"]:
                return "el SQL no usa :desde y :hasta"
            for nombre, datos, ruta in bases:
                espera = esperado(id, datos)
                conexion = conexion_segura(ruta)
                try:
                    filas = conexion.execute(pedido["sql"], pedido).fetchall()
                finally:
                    conexion.close()
                if id == "C-1":
                    if len(filas) != 1 or not any([dato] in espera for dato in filas[0]):
                        return f"con {nombre}, no da la última"
                    continue
                columnas = [Counter(columna) for columna in zip(*filas)]
                if (columnas or [Counter()]) and Counter(espera) not in (columnas or [Counter()]):
                    if len(filas) != len(espera):
                        return f"con {nombre}, {'sobran' if len(filas) > len(espera) else 'faltan'} filas"
                    return f"con {nombre}, las filas no son las que se piden, o falta la columna de lo que se cuenta"
            desde, hasta = BIEN if id == "C-2" else (pedidos[id]["desde"], pedidos[id]["hasta"])
            if (pedido["desde"], pedido["hasta"]) != (desde, hasta):
                return "las filas están bien, pero desde y hasta no son el período de la pregunta en UTC, y salen en la frase"
            if sorted(pedido["equipos"]) != sorted(pedidos[id]["equipos"]):
                return "equipos no nombra los equipos de la pregunta"
            return ""
        return prueba

    return [("corregidas.py: la forma", forma)] + [(f"{id}: contesta lo que se preguntó", contesta(id)) for id in pedidos]


def principal():
    partes = {"3": parte_3, "4": parte_4, "5": parte_5}
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in partes):
        sys.exit(__doc__)
    elegidas = [partes[sys.argv[1]]] if len(sys.argv) == 2 else partes.values()
    fallas = 0
    with tempfile.TemporaryDirectory() as temporal:
        for parte in elegidas:
            try:
                pruebas = parte(Path(temporal))
            except Exception as error:  # también un error de escritura, como una sangría de más
                sys.exit(f"Un archivo tuyo no se puede cargar: {type(error).__name__}: {error}")
            for nombre, prueba in pruebas:
                try:
                    problema = prueba()
                except Exception as error:
                    problema = f"se cortó con {type(error).__name__}: {error}"
                fallas += bool(problema)
                print("FALLA" if problema else "bien ", nombre + (f"  <- {problema}" if problema else ""))
    if fallas:
        sys.exit(f"\nPara revisar: {fallas}. Empezá por el primero que falla.")
    print("\nTodo bien. Esto prueba tu programa con ocho preguntas: en la novena, la que compara sos vos.")


if __name__ == "__main__":
    principal()
