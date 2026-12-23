#!/usr/bin/env python3
"""Revisa respuestas.txt contra la copia, la tabla de hoy y el registro.

Uso: python3 revisar.py <carpeta>        (trabajo/ronda o guardado/ronda)
"""
import csv
import sys
from pathlib import Path


def leer(carpeta, nombre):
    with open(carpeta / nombre, encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def resolver(carpeta):
    copia = {f["id"]: f for f in leer(carpeta, "copia.csv")}
    hoy = {f["id"]: f for f in leer(carpeta, "arboles.csv")}
    cambios = sorted(leer(carpeta, "cambios.csv"), key=lambda f: int(f["id"]))
    reclamo = (carpeta / "reclamo.txt").read_text(encoding="utf-8").strip()

    # Dónde se corta la cuenta: el «antes» de una anotación no es el «después» de la anterior.
    cortes = []
    for arbol, fila in copia.items():
        riego = fila["riego"]
        for c in (c for c in cambios if c["arbol"] == arbol):
            if c["riego_antes"] != riego:
                cortes.append((arbol, c["id"]))
            riego = c["riego_despues"]
        if riego != (hoy[arbol]["riego"] if arbol in hoy else ""):
            cortes.append((arbol, "final"))
    if len(cortes) != 1:
        sys.exit(f"Esta ronda tiene {len(cortes)} cortes y tendría que tener uno. ¿Cambiaste algún CSV?")

    propias = [c for c in cambios if c["arbol"] == reclamo]
    ultima = [c for c in propias if c["riego_antes"] != c["riego_despues"]][-1]
    return {
        "riego_en_la_copia": propias[0]["riego_antes"],
        "anotacion_que_dejo_el_riego_de_hoy": ultima["id"],
        "rol_de_esa_anotacion": ultima["rol"],
        "arbol_que_no_encaja": cortes[0][0],
        "primera_anotacion_que_no_encaja": cortes[0][1],
    }


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    carpeta = Path(sys.argv[1])
    try:
        correctas = resolver(carpeta)
        lineas = (carpeta / "respuestas.txt").read_text(encoding="utf-8-sig").splitlines()
    except FileNotFoundError as e:
        sys.exit(f"No existe {e.filename}")
    dadas = {}
    for linea in lineas:
        if "=" in linea and not linea.lstrip().startswith("#"):
            clave, valor = linea.split("=", 1)
            dadas[clave.strip()] = valor.strip().strip("\"'«»").lower()
    fallas = 0
    for clave, correcta in correctas.items():
        dada = dadas.get(clave, "")
        if not dada:
            print(f"falta {clave}")
        elif dada == correcta:
            print(f"bien  {clave}")
            continue
        else:
            print(f"MAL   {clave}: «{dada}» no coincide con las tres tablas")
        fallas = 1
    sys.exit(fallas)


main()
