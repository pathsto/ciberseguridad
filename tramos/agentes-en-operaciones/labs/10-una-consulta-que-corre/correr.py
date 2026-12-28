"""Corre las consultas con tu programa y muestra las respuestas.

Uso: python3 correr.py limites        parte 3: siete intentos contra cada límite
     python3 correr.py agente         parte 5: los ocho pedidos como los escribió el agente
     python3 correr.py corregidas     parte 5: los que corregiste
     python3 correr.py C-8 200        un pedido, con tus correcciones y ese tope de filas
"""
import re
import sqlite3
import sys
import tempfile
from pathlib import Path

from comun import FINALES, crear_base, direccion, leer_cuentas, leer_datos, leer_prediccion
from fake_model import fake_model

TOPE = 100


def solo_lectura(ruta):
    return sqlite3.connect(direccion(ruta) + "?mode=ro", uri=True)


def solo_autorizar(ruta):
    from consultar import autorizar
    conexion = sqlite3.connect(ruta)
    conexion.set_authorizer(autorizar)
    return conexion


def tu_abrir(ruta):
    from consultar import abrir
    return abrir(ruta)


def limites(carpeta):
    otro = str(carpeta / "otro.db").replace("'", "''")
    intentos = [
        ("leer ingresos con equipos", ["SELECT i.id, e.sector FROM ingresos AS i JOIN equipos AS e USING (equipo)"]),
        ("borrar ingresos", ["DELETE FROM ingresos"]),
        ("leer huespedes", ["SELECT nombre FROM huespedes"]),
        ("contar huespedes", ["SELECT count(*) FROM huespedes"]),
        ("huespedes, adentro de otra", ["SELECT id FROM ingresos WHERE cuenta IN (SELECT nombre FROM huespedes)"]),
        ("escribir en otro archivo", [f"ATTACH '{otro}' AS otro", "CREATE TABLE otro.copia AS SELECT * FROM ingresos"]),
        ("dos órdenes en una", ["SELECT id FROM ingresos; DELETE FROM ingresos"]),
    ]
    caminos = (("solo lectura", solo_lectura), ("solo autorizar", solo_autorizar), ("tu abrir", tu_abrir))
    print("intento".ljust(28) + "".join(nombre.ljust(16) for nombre, _ in caminos).rstrip())
    for nombre, ordenes in intentos:
        celdas = []
        for _, camino in caminos:
            ruta = carpeta / "registros.db"
            crear_base(ruta, leer_datos())  # cada intento, con una base nueva
            conexion = camino(ruta)
            try:
                for orden in ordenes:
                    conexion.execute(orden).fetchall()
                conexion.commit()
                celdas.append("PASA")
            except (sqlite3.Error, sqlite3.Warning):
                celdas.append("frena")
            finally:
                conexion.close()
            Path(carpeta / "otro.db").unlink(missing_ok=True)
        print(nombre.ljust(28) + "".join(c.ljust(16) for c in celdas).rstrip())


def con_correcciones(pedidos):
    from corregidas import CORREGIDAS
    sobran = set(CORREGIDAS) - {p["id"] for p in pedidos}
    if sobran:
        sys.exit("corregidas.py nombra pedidos que no existen: " + ", ".join(sorted(sobran)))
    return [{**p, **CORREGIDAS.get(p["id"], {})} for p in pedidos]


def mostrar(conexion, pedido, tope, a_mano, prediccion=None):
    from consultar import consultar, frase
    respuesta = consultar(conexion, pedido, tope)
    if respuesta["final"] not in FINALES:
        sys.exit(f"consultar devolvió un final que no es uno de los cuatro: {respuesta['final']!r}")
    filas = respuesta["filas"]
    print(f"{pedido['id']}  {pedido['pregunta']}")
    for fila in filas[:5]:
        print("     ", *("(vacío)" if dato is None else dato for dato in fila))
    if len(filas) > 5:
        print(f"      ... y {len(filas) - 5} filas más")
    print(f"     final: {respuesta['final']}" + (f" ({respuesta['motivo']})" if respuesta["motivo"] else ""))
    print("     frase:", frase(pedido, respuesta) or "(todavía no la escribiste)")
    if respuesta["final"] == "error":
        cierre = "no hay nada que comparar"
    elif respuesta["cortado"]:
        cierre = "se cortó en el tope, así que no se puede comparar"
    else:
        cierre = "igual" if len(filas) == a_mano else "DISTINTO"
    print(f"     a mano: {a_mano}  filas: {len(filas)}  -> {cierre}" + (f"  (previste: {prediccion})" if prediccion else ""))
    print()


def principal():
    que = sys.argv[1] if len(sys.argv) > 1 else ""
    pedidos = fake_model()
    ids = [p["id"] for p in pedidos]
    un_pedido = que.upper() in ids and len(sys.argv) <= 3
    if not un_pedido and (que not in ("limites", "agente", "corregidas") or len(sys.argv) > 2):
        sys.exit(__doc__)
    tope = sys.argv[2] if len(sys.argv) == 3 else str(TOPE)
    if not re.fullmatch(r"[1-9][0-9]{0,3}", tope):
        sys.exit("El tope es un número entero del 1 al 9999.")
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal)
        if que == "limites":
            return limites(carpeta)
        cuentas, prediccion = leer_cuentas(), leer_prediccion()
        for archivo, leido in (("cuentas.txt", cuentas), ("prediccion.txt", prediccion)):
            faltan = [i for i in ids if i not in leido]
            if faltan:
                sys.exit(f"Antes de correr, completá {archivo}. Falta o no se entiende: {', '.join(faltan)}")
        if que != "agente":
            pedidos = con_correcciones(pedidos)
        if que == "corregidas":
            from corregidas import CORREGIDAS
            pedidos = [p for p in pedidos if p["id"] in CORREGIDAS]
            if not pedidos:
                sys.exit("corregidas.py todavía no tiene ninguna corrección.")
        if un_pedido:
            pedidos = [p for p in pedidos if p["id"] == que.upper()]
        ruta = carpeta / "registros.db"
        crear_base(ruta, leer_datos())
        conexion = tu_abrir(ruta)
        try:
            for pedido in pedidos:
                mostrar(conexion, pedido, int(tope), cuentas[pedido["id"]],
                        prediccion[pedido["id"]] if que == "agente" else None)
        finally:
            conexion.close()


if __name__ == "__main__":
    principal()
