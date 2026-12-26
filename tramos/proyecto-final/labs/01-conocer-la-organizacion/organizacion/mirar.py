"""Mira la copia sin cambiarla.

Uso: python3 mirar.py                       cuántas filas y renglones hay
     python3 mirar.py "SELECT ..."          una consulta a la base
     python3 mirar.py --traza 1a2b3c4d      los renglones de los registros con esa traza
"""
import json
import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
TABLAS = ("personas", "grupos", "prendas", "mensajes", "pedidos", "prestamos", "cambios")
REGISTROS = ("ingresos.txt", "web.jsonl", "agente.jsonl", "base.csv", "red.csv")


def main(args):
    conexion = json.loads((RAIZ / "conexion.json").read_text("utf-8"))
    archivos = [RAIZ / "registros" / nombre for nombre in REGISTROS] + [RAIZ / conexion["avisos"]]
    if args[:1] == ["--traza"] and len(args) == 2:
        for archivo in archivos:
            for renglon in archivo.read_text("utf-8").splitlines():
                if args[1] in renglon:
                    print(f"{archivo.name}: {renglon}")
        return
    base = sqlite3.connect(RAIZ / conexion["base"])
    base.execute("PRAGMA query_only = ON")
    if args:
        hallado = base.execute(args[0])
        print(" | ".join(columna[0] for columna in hallado.description or ()))
        for fila in hallado:
            print(" | ".join("" if valor is None else str(valor) for valor in fila))
    else:
        for tabla in TABLAS:
            print(f"{tabla:<14}{base.execute(f'SELECT COUNT(*) FROM {tabla}').fetchone()[0]}")
        for archivo in archivos:
            print(f"{archivo.name:<14}{len(archivo.read_text('utf-8').splitlines())}")
    base.close()


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except sqlite3.Error as error:
        sys.exit(f"La consulta no anduvo: {error}")
