"""Compara los datos de dos bases SQLite, tabla por tabla y fila por fila. No las cambia.

Uso: python3 comparar.py BASE COPIA    por ejemplo:
     python3 etapa-3/comparar.py percha/base.db restaurada/base.db
"""
import sqlite3
import sys
from collections import Counter
from pathlib import Path


def tablas(archivo):
    """{tabla: (columnas, filas contadas)}"""
    if not Path(archivo).is_file():
        raise ValueError(f"No existe {archivo}")
    base = sqlite3.connect(archivo, timeout=10)
    try:
        base.execute("PRAGMA query_only = ON")
        nombres = [f[0] for f in base.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' "
            "ORDER BY name")]
        datos = {}
        for nombre in nombres:
            filas = base.execute(f'SELECT * FROM "{nombre}"')
            datos[nombre] = ([c[0] for c in filas.description], Counter(filas.fetchall()))
        return datos
    finally:
        base.close()


def comparar(una, otra):
    """Los renglones para mostrar y cuántas tablas no coinciden."""
    aca, alla = tablas(una), tablas(otra)
    renglones, mal = [f"{'tabla':<12}{'base':>6}{'copia':>7}"], 0
    for nombre in sorted(aca | alla):
        if nombre not in aca or nombre not in alla:
            resultado = "falta en la copia" if nombre in aca else "falta en la base"
        elif aca[nombre][0] != alla[nombre][0]:
            resultado = "tiene otras columnas"
        else:
            solo_aca = (aca[nombre][1] - alla[nombre][1]).total()
            solo_alla = (alla[nombre][1] - aca[nombre][1]).total()
            resultado = "igual" if not solo_aca + solo_alla else (
                f"distinta: {solo_aca} solo en la base, {solo_alla} solo en la copia")
        mal += resultado != "igual"
        cuantas = [str(d[nombre][1].total()) if nombre in d else "-" for d in (aca, alla)]
        renglones.append(f"{nombre:<12}{cuantas[0]:>6}{cuantas[1]:>7}  {resultado}")
    if not aca and not alla:
        mal, resumen = 1, "NO COINCIDE: ninguna de las dos tiene tablas."
    else:
        resumen = f"NO COINCIDE: {mal} de {len(aca | alla)} tablas." if mal else (
            f"Coinciden las {len(aca)} tablas.")
    return [*renglones, resumen], mal


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        salida, distintas = comparar(*sys.argv[1:])
    except (ValueError, sqlite3.Error) as error:
        sys.exit(f"NO COINCIDE: {error}")
    print(*salida, sep="\n")
    sys.exit(1 if distintas else 0)
