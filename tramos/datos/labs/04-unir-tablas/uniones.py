#!/usr/bin/env python3
"""Prepara las bases de la clase, corre una consulta o comprueba las tuyas."""
import random
import sqlite3
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
BASES = ("ejemplo", "agrupacion", "accesos")
PEDIDOS = {
    "1-con-socio.sql": "Los préstamos que encuentran socio: id, equipo, nombre del socio.",
    "2-todos-los-prestamos.sql": "Todos los préstamos, con o sin socio: id, equipo, nombre del socio.",
    "3-todos-los-socios.sql": "Todos los socios, con o sin préstamos: número, nombre, equipo.",
    "4-prestamos-sin-socio.sql": "Solo los préstamos que no encuentran socio: id, equipo, columna socio.",
    "5-socios-sin-prestamos.sql": "Solo los socios sin préstamos: número, nombre.",
}


class Falla(Exception):
    """Algo que quien estudia puede corregir."""


def abrir(base):
    """Abre una base que ya existe, solo para leer."""
    base = Path(base)
    if not base.is_file():
        raise Falla(f"No existe {base}. ¿Corriste preparar.sh?")
    return sqlite3.connect(base.resolve().as_uri() + "?mode=ro", uri=True)


def consultar(conexion, archivo):
    """Corre la única consulta de un archivo. Devuelve columnas y filas."""
    try:
        texto = Path(archivo).read_text(encoding="utf-8-sig")
    except OSError as error:
        raise Falla(f"No pude leer {archivo}: {error.strerror}") from None
    try:
        cursor = conexion.execute(texto)
        filas = cursor.fetchall()
    except (sqlite3.Error, sqlite3.Warning) as error:
        raise Falla(f"SQLite no pudo correr la consulta: {error}") from None
    if cursor.description is None:
        raise Falla("todavía no hay una consulta SELECT")
    return [columna[0] for columna in cursor.description], filas


def mostrar(columnas, filas):
    """Imprime las filas en columnas, con NULL a la vista."""
    tabla = [columnas] + [
        ["NULL" if valor is None else str(valor) for valor in fila] for fila in filas
    ]
    anchos = [max(len(fila[i]) for fila in tabla) for i in range(len(columnas))]
    tabla.insert(1, ["-" * ancho for ancho in anchos])
    for fila in tabla:
        print("  ".join(valor.ljust(ancho) for valor, ancho in zip(fila, anchos)).rstrip())
    print("1 fila" if len(filas) == 1 else f"{len(filas)} filas")


def preparar():
    if TRABAJO.is_symlink() or TRABAJO.exists():
        if TRABAJO.is_symlink() or not TRABAJO.is_dir() or any(TRABAJO.iterdir()):
            raise Falla("Ya hay algo en trabajo. Guardalo en otro lugar antes de empezar de nuevo.")
    TRABAJO.mkdir(exist_ok=True)
    for nombre in BASES:
        conexion = sqlite3.connect(TRABAJO / f"{nombre}.db")
        conexion.executescript((AQUI / f"{nombre}.sql").read_text(encoding="utf-8"))
        conexion.commit()
        conexion.close()
    for archivo, pedido in PEDIDOS.items():
        (TRABAJO / archivo).write_text(f"-- {pedido}\n", encoding="utf-8")
    print("Listo: tres bases y cinco archivos para tus consultas en trabajo/.")


def esperado(conexion):
    """Arma cada resultado comparando fila por fila, sin usar JOIN."""
    socios = conexion.execute("SELECT numero, nombre FROM socios").fetchall()
    prestamos = conexion.execute("SELECT id, equipo, socio FROM prestamos").fetchall()
    flechas = [
        (prestamo, socio) for prestamo in prestamos for socio in socios
        if prestamo[2] is not None and prestamo[2] == socio[0]
    ]
    con_socio = {prestamo[0] for prestamo, _ in flechas}
    con_prestamo = {socio[0] for _, socio in flechas}
    solos = [p for p in prestamos if p[0] not in con_socio]
    quietos = [s for s in socios if s[0] not in con_prestamo]
    unidos = [(p[0], p[1], s[1]) for p, s in flechas]
    return {
        "1-con-socio.sql": unidos,
        "2-todos-los-prestamos.sql": unidos + [(p[0], p[1], None) for p in solos],
        "3-todos-los-socios.sql": [(s[0], s[1], p[1]) for p, s in flechas]
        + [(s[0], s[1], None) for s in quietos],
        "4-prestamos-sin-socio.sql": solos,
        "5-socios-sin-prestamos.sql": quietos,
    }


def otra_base():
    """Las mismas tablas con otros datos, distintos en cada corrida."""
    azar = random.Random()
    numeros = azar.sample(range(200, 300), 7)
    nombres = ["Ana", "Ana", "Félix", "Gala", "Hugo", "Irma", "Leo"]
    barrios = [None, "Sur", None, "Norte", "Centro", "Sur", "Norte"]
    # Los dos primeros repiten nombre y tienen préstamos; los dos últimos no tienen.
    duenios = numeros[:5] + [azar.choice(numeros[:5]) for _ in range(azar.randint(1, 4))]
    duenios += [None] * azar.randint(1, 3) + [azar.randint(300, 400)]
    azar.shuffle(duenios)
    ids = azar.sample(range(500, 900), len(duenios))
    conexion = sqlite3.connect(":memory:")
    conexion.execute("CREATE TABLE socios (numero INTEGER PRIMARY KEY, nombre TEXT NOT NULL, barrio TEXT)")
    conexion.execute(
        "CREATE TABLE prestamos (id INTEGER PRIMARY KEY, equipo TEXT NOT NULL, socio INTEGER, anotado TEXT NOT NULL)"
    )
    conexion.executemany("INSERT INTO socios VALUES (?, ?, ?)", zip(numeros, nombres, barrios))
    conexion.executemany(
        "INSERT INTO prestamos VALUES (?, ?, ?, ?)",
        [(i, f"Equipo {i}", socio, azar.choice(nombres)) for i, socio in zip(ids, duenios)],
    )
    conexion.commit()
    conexion.execute("PRAGMA query_only = ON")
    return conexion


def comparar(conexion, archivo, buenas):
    """Devuelve None si las filas coinciden, sin mirar el orden; si no, qué pasó."""
    columnas, filas = consultar(conexion, archivo)
    if filas and buenas and len(columnas) != len(buenas[0]):
        return f"trae {len(columnas)} columnas y se pidieron {len(buenas[0])}"
    faltan = sum((Counter(buenas) - Counter(filas)).values())
    sobran = sum((Counter(filas) - Counter(buenas)).values())
    if faltan or sobran:
        return f"no son las filas pedidas (faltan {faltan}, sobran {sobran})"
    return None


def comprobar():
    propia, otra = abrir(TRABAJO / "agrupacion.db"), otra_base()
    mal = 0
    for archivo in PEDIDOS:
        ruta = TRABAJO / archivo
        try:
            problema = comparar(propia, ruta, esperado(propia)[archivo])
            if problema is None:
                problema = comparar(otra, ruta, esperado(otra)[archivo])
                if problema:
                    problema = f"anda con estos datos, pero con otros {problema}"
        except Falla as error:
            problema = str(error)
        mal += problema is not None
        print(f"bien  {archivo}" if problema is None else f"MAL   {archivo}: {problema}")
    print("Las cinco consultas traen lo pedido." if not mal else f"Para revisar: {mal} de {len(PEDIDOS)}.")
    return 1 if mal else 0


def main(argumentos):
    if argumentos == ["preparar"]:
        preparar()
    elif argumentos == ["comprobar"]:
        return comprobar()
    elif len(argumentos) == 3 and argumentos[0] == "correr":
        mostrar(*consultar(abrir(argumentos[1]), argumentos[2]))
    else:
        print("Uso: uniones.py preparar | correr <base> <consulta.sql> | comprobar", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except Falla as error:
        print(error, file=sys.stderr)
        sys.exit(2)
