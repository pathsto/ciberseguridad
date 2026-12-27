#!/usr/bin/env python3
"""Mira las copias de la base y restaura una en una base nueva. Nunca escribe en una copia.

    python3 base.py ver copia-14              si abre, integrity_check, los precios y las ventas
    python3 base.py ver nueva                 lo mismo, en trabajo/nueva.db
    python3 base.py restaurar copia-14        crea trabajo/nueva.db y carga lo que marcaste «cargar» en decisiones.csv
"""
import re
import sqlite3
import sys
from contextlib import closing

from comun import TRABAJO, Aviso, filas_csv, simple, t
from datos import COLUMNAS_DECISIONES, COPIAS, OPERACIONES, aplicar

NUEVA = TRABAJO / "nueva.db"
DECISIONES = [("ya-esta", r"ya[- ]esta|already"), ("no-cargar", r"no[- ]|not|do[- ]not|don'?t|leave"), ("dudosa", r"dudos|doubt"), ("cargar", r"cargar|load|replay")]


def ruta_de(nombre):
    if nombre != "nueva" and nombre not in COPIAS:
        raise Aviso(t(f"«{nombre}» no es una copia. Son {', '.join(COPIAS)}.", f"“{nombre}” isn't a backup. They are {', '.join(COPIAS)}."))
    ruta = NUEVA if nombre == "nueva" else TRABAJO / "copias" / f"{nombre}.db"
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro {ruta.name}.", f"I can't find {ruta.name}."))
    return ruta


def abrir(ruta):
    """Solo para leer: mode=ro impide que SQLite la cambie."""
    return sqlite3.connect(f"{ruta.as_uri()}?mode=ro", uri=True)


def contenido(base):
    return ({f[0]: f[1:] for f in base.execute("SELECT id, nombre, precio FROM productos")},
            {f[0]: f[1:] for f in base.execute("SELECT id, hora, producto, cantidad, precio FROM ventas")})


def ver(nombre):
    with closing(abrir(ruta_de(nombre))) as base:
        try:
            control = base.execute("PRAGMA integrity_check").fetchone()[0]
            productos, ventas = contenido(base)
        except sqlite3.DatabaseError as error:
            print(t(f"{nombre}: no abre. SQLite dice: {error}", f"{nombre}: doesn't open. SQLite says: {error}"))
            return
    print(f"{nombre}: integrity_check: {control}")
    for i, (producto, precio) in sorted(productos.items()):
        print(f"  {i}  {producto:<17}{precio:>6}")
    print(t(f"  ventas: {len(ventas)}, de la {min(ventas)} a la {max(ventas)}. Total: ", f"  sales: {len(ventas)}, from {min(ventas)} to {max(ventas)}. Total: ") + str(sum(c * p for _, _, c, p in ventas.values())))


def leer_decisiones():
    """{numero: (decision o None, por qué)}"""
    conocidos, salida = {o[0] for o in OPERACIONES}, {}
    for fila in filas_csv("decisiones.csv", COLUMNAS_DECISIONES):
        numero = int(fila["numero"]) if fila["numero"].isdigit() else 0
        if numero not in conocidos or numero in salida:
            raise Aviso(t(f"decisiones.csv: «{fila['numero']}» no está en el registro, o está repetida.", f"decisiones.csv: “{fila['numero']}” isn't in the log, or appears twice."))
        dicho = simple(fila["decision"])
        salida[numero] = (next((d for d, forma in DECISIONES if re.match(forma, dicho)), None), fila["por_que"])
    return salida


def restaurar(nombre):
    if nombre == "nueva":
        raise Aviso(t("Se restaura desde una copia.", "You restore from a backup."))
    decisiones = leer_decisiones()
    with closing(abrir(ruta_de(nombre))) as copia:
        try:
            copia.execute("SELECT count(*) FROM productos").fetchone()
        except sqlite3.DatabaseError as error:
            raise Aviso(t(f"{nombre} no abre: {error}. De ahí no se puede restaurar.", f"{nombre} doesn't open: {error}. You can't restore from it."))
        NUEVA.unlink(missing_ok=True)
        with closing(sqlite3.connect(NUEVA)) as nueva:
            copia.backup(nueva)  # Copia la base entera, página por página.
            print(t(f"nueva.db parte de {nombre}", f"nueva.db starts from {nombre}"))
            for operacion in sorted(OPERACIONES, key=lambda o: o[1]):
                if decisiones.get(operacion[0], (None,))[0] != "cargar":
                    continue
                try:
                    aplicar(nueva, operacion)
                    print(t(f"  cargada la {operacion[0]}", f"  loaded {operacion[0]}"))
                except sqlite3.IntegrityError:
                    print(t(f"  la {operacion[0]} ya estaba en {nombre}: no se carga dos veces", f"  {operacion[0]} was already in {nombre}: it isn't loaded twice"))
            nueva.commit()
    ver("nueva")


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if len(args) != 2 or args[0] not in ("ver", "restaurar"):
            sys.exit(__doc__)
        nombre = re.sub(r"\.db$", "", args[1].replace("\\", "/").split("/")[-1])
        {"ver": ver, "restaurar": restaurar}[args[0]](nombre)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
