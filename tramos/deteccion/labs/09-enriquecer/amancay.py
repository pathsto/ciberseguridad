"""Muestra los papeles de la Biblioteca Rodante Amancay y consulta su base. Datos inventados.

  python3 amancay.py mostrar ARCHIVO.csv
  python3 amancay.py ver            lo que da trabajo/contexto.sql, sin las fuentes
  python3 amancay.py ver AL-06      una alerta, con la fuente y la fecha de cada dato
  python3 amancay.py consultar "SELECT ..."
"""
import csv
import os
import re
import sqlite3
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or LAB / "trabajo")
TABLAS = {
    "alertas": ("id", "hora", "regla", "equipo", "actor", "direccion", "evento"),
    "inventario": ("id", "equipo", "dueno", "importancia", "desde", "hasta", "anotado"),
    "cuentas": ("id", "cuenta", "identidad", "rol", "desde", "hasta", "anotado"),
    "cambios": ("id", "equipo", "que", "cuenta", "desde", "hasta", "anotado"),
    "sospechosas": ("id", "direccion", "uso", "motivo", "desde", "vence", "anotado"),
    "fuentes": ("fuente", "que_es", "al_dia"),
}
# Cada dato que se agrega, con las columnas que dicen de dónde salió y de cuándo es.
DATOS = (("dueno", "inventario_fuente", "inventario_fecha"),
         ("importancia", "inventario_fuente", "inventario_fecha"),
         ("cuenta", "cuenta_fuente", "cuenta_fecha"),
         ("cambio", "cambio_fuente", "cambio_fecha"),
         ("direccion", "direccion_fuente", "direccion_fecha"))


class Aviso(Exception):
    """Algo para corregir, dicho sin el detalle interno de Python."""


def leer(tabla):
    """Las filas de datos/TABLA.csv. Un campo vacío es NULL."""
    with open(LAB / "datos" / f"{tabla}.csv", encoding="utf-8", newline="") as f:
        return [tuple(e[c] or None for c in TABLAS[tabla]) for e in csv.DictReader(f)]


def llenar(con, filas):
    """Crea las tablas y les carga esas filas: {tabla: [fila, ...]}."""
    for tabla, columnas in TABLAS.items():
        con.execute(f"CREATE TABLE {tabla} ({', '.join(columnas)})")
        con.executemany(f"INSERT INTO {tabla} VALUES ({','.join('?' * len(columnas))})", filas[tabla])
    con.commit()


def abrir_base():
    base = TRABAJO / "amancay.db"
    if not base.is_file():
        raise Aviso("No encuentro la base. Empezá con: bash preparar.sh")
    return sqlite3.connect(f"{base.resolve().as_uri()}?mode=ro", uri=True)


def leer_contexto():
    try:
        return (TRABAJO / "contexto.sql").read_text(encoding="utf-8-sig")
    except OSError:
        raise Aviso("No encuentro contexto.sql.") from None


def correr(con, sql):
    """Corre una sola consulta de lectura y devuelve los nombres de las columnas y las filas."""
    try:
        cursor = con.execute(sql)
        if cursor.description is None:
            raise Aviso("Eso no es una consulta: tiene que empezar con SELECT.")
        return [d[0].lower() for d in cursor.description], cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as e:
        raise Aviso(f"SQLite no pudo correr la consulta: {e}") from None


def pedir(columnas, nombres):
    """Las posiciones de esas columnas. Cada una tiene que estar una sola vez."""
    for n in nombres:
        if columnas.count(n) != 1:
            raise Aviso(f"Tiene que haber una columna que se llame {n}, y una sola.")
    return [columnas.index(n) for n in nombres]


def escribir(columnas, filas):
    textos = [list(columnas)] + [["NULL" if v is None else str(v) for v in f] for f in filas]
    anchos = [max(len(t[i]) for t in textos) for i in range(len(columnas))]
    for t in textos:
        print("  ".join(v.ljust(a) for v, a in zip(t, anchos)).rstrip())


def contar(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


def mostrar(archivo):
    try:
        with open(archivo, encoding="utf-8", newline="") as f:
            columnas, *filas = csv.reader(f)
    except (OSError, ValueError):
        raise Aviso(f"No puedo abrir {archivo}.") from None
    escribir(columnas, [[v or "-" for v in f] for f in filas])


def ver(alerta=None):
    columnas, filas = correr(abrir_base(), leer_contexto())
    if alerta is None:
        nombres = ["id"] + [d[0] for d in DATOS]
        lugar = pedir(columnas, nombres)
        escribir(nombres, [[f[n] for n in lugar] for f in filas])
        distintas = len({f[lugar[0]] for f in filas})
        print(f"({contar(len(filas), 'fila', 'filas')}, {contar(distintas, 'alerta distinta', 'alertas distintas')})")
        return
    lugar = pedir(columnas, ["id"])[0]
    suyas = [f for f in filas if str(f[lugar]).lower() == alerta.lower()]
    if not suyas:
        raise Aviso(f"{alerta} no sale en la consulta.")
    for f in suyas:
        print(f[lugar])
        escribir(("dato", "valor", "fuente", "fecha"),
                 [[d[0]] + [f[n] for n in pedir(columnas, d)] for d in DATOS])


def consultar(sql):
    con = abrir_base()
    # Lo que da contexto.sql se puede consultar con el nombre «contexto». No se guarda en la base.
    if re.search(r"\bcontexto\b", sql):
        try:
            con.execute("CREATE TEMP VIEW contexto AS " + leer_contexto())
        except (sqlite3.Error, sqlite3.Warning) as e:
            raise Aviso(f"No pude usar contexto.sql: {e}") from None
    columnas, filas = correr(con, sql)
    escribir(columnas, filas)
    print(f"({contar(len(filas), 'fila', 'filas')})")


def main(args):
    ordenes = {"mostrar": (mostrar, (1,)), "ver": (ver, (0, 1)), "consultar": (consultar, (1,))}
    if not args or args[0] not in ordenes or len(args) - 1 not in ordenes[args[0]][1]:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    try:
        ordenes[args[0]][0](*args[1:])
    except Aviso as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
