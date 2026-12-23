#!/usr/bin/python3 -I
"""Cuenta las aves anilladas y escribe el informe. Caso ficticio de una estación de anillado."""
import csv
import os
import sys

PLANILLAS = "/srv/anillado/planillas"
ESPECIES = "/etc/anillado/especies.csv"
NIDOS = "/srv/anillado/nidos/ubicaciones.csv"
INFORME = "/srv/anillado/informes/resumen.txt"


def filas(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def contar():
    cuentas = {}
    for nombre in sorted(os.listdir(PLANILLAS)):
        if nombre.endswith(".csv"):
            for fila in filas(f"{PLANILLAS}/{nombre}"):
                cuentas[fila["especie"]] = cuentas.get(fila["especie"], 0) + 1
    return cuentas


def escribir(renglones):
    # Primero un archivo aparte y después el cambio de nombre: nadie llega a leer un informe a medias.
    nuevo = INFORME + ".nuevo"
    with open(nuevo, "w", encoding="utf-8") as f:
        f.write("\n".join(renglones) + "\n")
    os.replace(nuevo, INFORME)


def mirar_nidos():
    # De una versión anterior, que armaba un mapa. El informe ya no usa este archivo.
    try:
        return f"{len(filas(NIDOS))} ubicaciones leídas"
    except OSError as error:
        return f"no se pudo leer ({error.strerror})"


print(f"cuenta: {'root' if os.geteuid() == 0 else os.geteuid()}")
try:
    cuentas = contar()
    nombres = {fila["codigo"]: fila["nombre"] for fila in filas(ESPECIES)}
    print(f"nidos: {mirar_nidos()}")
    escribir([f"{nombres.get(codigo, codigo)}: {cuantas}" for codigo, cuantas in sorted(cuentas.items())])
except OSError as error:
    sys.exit(f"ERROR: {error.strerror}: {error.filename}")
print(f"informe: {sum(cuentas.values())} aves, {len(cuentas)} especies")
