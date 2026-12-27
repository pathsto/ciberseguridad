"""Lee las planillas de la clase y arma cada versión de los datos de entrenamiento."""
import csv
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
SEDES = ["norte", "sur", "puerto"]
VERSIONES = ["limpia", "recibida", "revisada"]


def leer(archivo):
    try:
        with open(archivo, encoding="utf-8", newline="") as hoja:
            return list(csv.DictReader(hoja))
    except FileNotFoundError:
        sys.exit(f"No encuentro {archivo}.")


def escribir(archivo, filas, columnas):
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        planilla = csv.DictWriter(hoja, columnas, lineterminator="\n")
        planilla.writeheader()
        planilla.writerows(filas)


def version(nombre):
    """Las filas de una versión, cada una con su fuente: la sede de la que llegó."""
    if nombre == "revisada":
        if not (TRABAJO / "revisada.csv").exists():
            sys.exit(f"Todavía no hay una versión revisada. La arma: python3 {TRABAJO.name}/revision.py apartar")
        return leer(TRABAJO / "revisada.csv")
    return [{"fuente": sede, **fila} for sede in SEDES for fila in leer(AQUI / "datos" / nombre / f"{sede}.csv")]
