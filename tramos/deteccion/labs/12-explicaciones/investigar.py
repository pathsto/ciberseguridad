"""Corre una consulta de una alerta y anota en su bitácora la hora, la consulta y cuántas filas dio.

Uso: python3 investigar.py 1 C1                corre la consulta C1 de trabajo/alerta-1/consultas.sql
     python3 investigar.py 1 "SELECT ..."      corre una consulta suelta y también la anota
"""
import csv
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import consultas

MUCHAS = 40


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in consultas.BASES:
        sys.exit(__doc__.strip())
    trabajo = Path(os.environ.get("TRABAJO", "trabajo"))
    alerta, pedido = sys.argv[1], sys.argv[2].strip()
    carpeta = trabajo / f"alerta-{alerta}"
    nombre = pedido.upper() if pedido[:1] in "Cc" and pedido[1:].isdigit() else "suelta"
    if nombre == "suelta":
        sql = pedido
    else:
        todas = consultas.leer(carpeta / "consultas.sql")
        if nombre not in todas:
            raise consultas.Falta(f"no hay ninguna {nombre} en {carpeta}/consultas.sql. Tiene que empezar con un renglón «-- {nombre}»")
        if not todas[nombre].get("espero"):
            raise consultas.Falta(f"en {nombre} falta «espero»: anotá qué esperás ver antes de correrla")
        sql = todas[nombre]["sql"]
    columnas, filas = consultas.correr(consultas.abrir(trabajo / consultas.BASES[alerta]), sql)
    tabla = [columnas] + [["NULL" if v is None else str(v) for v in f] for f in filas[:MUCHAS]]
    anchos = [max(map(len, c)) for c in zip(*tabla)]
    for fila in tabla:
        print("  ".join(v.ljust(a) for v, a in zip(fila, anchos)).rstrip())
    if len(filas) > MUCHAS:
        print(f"... y {len(filas) - MUCHAS} más, que no muestro")
    print(f"({len(filas)} {'fila' if len(filas) == 1 else 'filas'})")
    ruta = carpeta / "bitacora.csv"
    nueva = not ruta.exists()
    with open(ruta, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nueva:
            w.writerow(["hora", "consulta", "filas", "sql"])
        w.writerow([datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), nombre, len(filas), consultas.una_linea(sql)])


if __name__ == "__main__":
    try:
        main()
    except consultas.Falta as error:
        sys.exit(f"No la corrí: {error}." if "SQLite" not in str(error) else f"{error}.")
