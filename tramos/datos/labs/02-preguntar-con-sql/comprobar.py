"""Comprueba trabajo/p1.sql a p4.sql con los doce equipos y con una tabla más grande.

La tabla grande tiene todas las combinaciones de lugar, exposición, criticidad y
fecha: ahí se ve si una condición acertaba solo por los datos que había.
Las dos bases se arman en memoria. No toca trabajo/funicular.db.
"""
import os
import sqlite3
import sys
from itertools import product
from pathlib import Path

LUGARES = ["base", "media", "taller", "cima"]
FECHAS = ["2024-06-30", "2025-12-31", "2026-01-01", "2026-03-10"]
# Un bit por combinación: dice si esa fila corresponde al pedido.
CORRESPONDE = {1: 0xfc0fc0000000, 2: 0xffffffffffc0, 4: 0x000eb0eb0eb0}
COLUMNAS = "nombre, lugar, expuesto, actualizado, criticidad"


def corresponde(pedido, fila):
    _, _, lugar, expuesto, actualizado, criticidad = fila
    n = LUGARES.index(lugar) * 2 + (expuesto == "si")
    n = (n * 3 + criticidad - 1) * 2 + (actualizado < "2026")
    return CORRESPONDE[pedido] >> n & 1 == 1


def base_chica():
    base = sqlite3.connect(":memory:")
    base.executescript(Path("funicular.sql").read_text(encoding="utf-8"))
    return base


def base_grande():
    combinaciones = product(LUGARES, ["si", "no"], [1, 2, 3], FECHAS)
    filas = []
    for i, (lugar, expuesto, criticidad, fecha) in enumerate(combinaciones, 1):
        n = i * 37 % 97  # del 1 al 96, sin repetir y mezclados
        filas.append((n, f"equipo-{n}", lugar, expuesto, fecha, criticidad))
    base = sqlite3.connect(":memory:")
    # Sin clave y cargada al revés: el orden de carga no ayuda a quien no lo pide.
    # Los mismos tipos que funicular.sql: SQLite los usa al comparar.
    base.execute("CREATE TABLE equipos (id INTEGER, nombre TEXT, lugar TEXT, "
                 "expuesto TEXT, actualizado TEXT, criticidad INTEGER)")
    base.executemany("INSERT INTO equipos VALUES (?, ?, ?, ?, ?, ?)", sorted(filas, reverse=True))
    return base


def describir(fila):
    n, _, lugar, expuesto, actualizado, criticidad = fila
    return (f"id {n}, lugar {lugar}, expuesto {expuesto}, "
            f"actualizado {actualizado}, criticidad {criticidad}")


def revisar(pedido, sql, base):
    """Devuelve una lista de problemas; vacía si la consulta cumple el pedido."""
    todas = {f[0]: f for f in base.execute(f"SELECT id, {COLUMNAS} FROM equipos")}
    cursor = base.execute(sql)
    if cursor.description is None:
        return ["no hay ninguna consulta SELECT en el archivo"]
    if [c[0].lower() for c in cursor.description] != ["id", "nombre"]:
        return ["tiene que mostrar dos columnas, id y nombre, en ese orden"]
    ids = [f[0] for f in cursor.fetchall()]

    if pedido == 3:
        expuestos = [f for f in todas.values() if f[3] == "si"]
        esperados = [f[0] for f in sorted(expuestos, key=lambda f: (f[4], f[0]))[:3]]
        if ids == esperados:
            return []
        if len(ids) != 3:
            return [f"tienen que salir 3 filas y salieron {len(ids)}"]
        if any(todas[i][3] != "si" for i in ids):
            return ["sale al menos un equipo que no está expuesto"]
        if [todas[i][4] for i in ids] != [todas[i][4] for i in esperados]:
            return ["las fechas no son las tres más viejas, de la más vieja a la más nueva"]
        return ["las fechas están bien, pero falta el orden pedido para los empates"]

    problemas = []
    if len(ids) != len(set(ids)):
        problemas.append("hay filas repetidas")
    esperados = {i for i, f in todas.items() if corresponde(pedido, f)}
    for texto, conjunto in (("de más", set(ids) - esperados), ("que faltan", esperados - set(ids))):
        if conjunto:
            ejemplo = describir(todas[min(conjunto)])
            problemas.append(f"filas {texto}: {len(conjunto)}. Por ejemplo, {ejemplo}")
    return problemas


def main():
    os.chdir(Path(__file__).resolve().parent)
    estado = 0
    for pedido in (1, 2, 3, 4):
        archivo = Path(f"trabajo/p{pedido}.sql")
        try:
            sql = archivo.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as e:
            print(f"No pude leer {archivo}: {e}")
            estado = 2
            continue
        try:
            chica = revisar(pedido, sql, base_chica())
            grande = revisar(pedido, sql, base_grande())
        except (sqlite3.Error, sqlite3.Warning) as e:
            print(f"MAL  p{pedido}: SQLite contestó «{e}»")
            estado = max(estado, 1)
            continue
        if not chica and not grande:
            print(f"bien p{pedido}: cumple con los doce equipos y con la tabla grande")
            continue
        estado = max(estado, 1)
        if chica:
            for problema in chica:
                print(f"MAL  p{pedido}, con los doce equipos: {problema}")
        else:
            for problema in grande:
                print(f"MAL  p{pedido}, bien con los doce equipos y mal con la tabla grande: {problema}")
    return estado


if __name__ == "__main__":
    sys.exit(main())
