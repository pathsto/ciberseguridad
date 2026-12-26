"""Corre tu migrar.py y mata el proceso a la mitad: después del primero de sus dos
cambios (la columna y el número) y justo antes del segundo.
Runs your migrar.py and kills the process halfway: after the first of its two changes
(the column and the number) and right before the second.

    python3 cortar.py arreglos.db
"""
import os
import re
import runpy
import sqlite3
import sys
from pathlib import Path

CAMBIO = re.compile(r"\s*(ALTER\s+TABLE|PRAGMA\s+(\w+\.)?user_version\s*[=(])", re.I)
conectar = sqlite3.connect
vistos = []


def mirar(orden):
    """SQLite avisa cada instrucción antes de correrla. / SQLite announces each statement before running it."""
    if CAMBIO.match(orden):
        vistos.append(orden)
        if len(vistos) == 2:
            print("Corte, justo antes de / Cut, right before:", " ".join(orden.split()), flush=True)
            os._exit(9)  # termina ya, sin cerrar nada / ends at once, closing nothing


def conectar_y_mirar(*args, **kwargs):
    con = conectar(*args, **kwargs)
    con.set_trace_callback(mirar)
    return con


if __name__ == "__main__":
    sqlite3.connect = conectar_y_mirar
    sys.argv[0] = "migrar.py"
    runpy.run_path(str(Path(__file__).with_name("migrar.py")), run_name="__main__")
    sys.exit("migrar.py terminó y no hubo corte. / migrar.py finished and there was no cut.")
