"""Compara un CSV con inicial/exportacion.json, registro por registro. No cambia nada.

Acepta columnas y filas en otro orden, columnas de más, coma, punto y coma o
tabulación como separador, y cuotas escritas como 120, 120.0 o 120,00.
"""
import csv
import json
import os
import re
import sys
from decimal import Decimal

ORIGINAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inicial", "exportacion.json")


def leer(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        encabezado = archivo.readline()
        separador = max(",;\t", key=encabezado.count)
        archivo.seek(0)
        filas = csv.DictReader(archivo, delimiter=separador, strict=True)
        return filas.fieldnames or [], list(filas)


def igual(campo, esperado, leido):
    if campo == "cuota":
        numero = (leido or "").strip()
        return bool(re.fullmatch(r"\d+([.,]\d{1,2})?", numero)) and Decimal(numero.replace(",", ".")) == esperado
    return leido == esperado


def comparar(ruta):
    with open(ORIGINAL, encoding="utf-8") as archivo:
        originales = json.load(archivo)["inscripciones"]
    campos = list(originales[0])
    columnas, filas = leer(ruta)
    faltan = [campo for campo in campos if campo not in columnas]
    if faltan:
        return ["no están estas columnas: " + ", ".join(faltan)], []
    if len(set(columnas)) != len(columnas):
        return ["hay dos columnas con el mismo nombre"], []

    fallas = []
    por_numero = {}
    for lugar, fila in enumerate(filas, 1):
        if None in fila or None in fila.values():
            fallas.append(f"el registro {lugar} no tiene la misma cantidad de columnas que el encabezado")
        elif fila["numero"] in por_numero:
            fallas.append(f"{fila['numero']}: está repetido")
        else:
            por_numero[fila["numero"]] = fila
    for original in originales:
        fila = por_numero.pop(original["numero"], None)
        if fila is None:
            fallas.append(f"{original['numero']}: no está")
            continue
        for campo in campos:
            if not igual(campo, original[campo], fila[campo]):
                fallas.append(f"{original['numero']}: {campo} era «{original[campo]}» y quedó «{fila[campo]}»")
    fallas += [f"{numero}: no está en la exportación" for numero in por_numero]
    return fallas, [columna for columna in columnas if columna not in campos]


def main():
    ruta = sys.argv[1]
    nombre = os.path.basename(ruta)
    try:
        fallas, de_mas = comparar(ruta)
    except FileNotFoundError:
        sys.exit(f"No existe {ruta}. Desde trabajo/, corré python3 pasar.py")
    except (UnicodeDecodeError, csv.Error) as error:
        sys.exit(f"FALLA  {nombre} no se puede leer como un CSV en UTF-8: {error}")
    for falla in fallas[:6]:
        print("FALLA ", falla)
    if len(fallas) > 6:
        print(f"       y {len(fallas) - 6} diferencias más")
    if fallas:
        sys.exit(1)
    if de_mas:
        print("aviso  columnas que no estaban en la exportación:", ", ".join(de_mas))
    print(f"bien   {nombre} tiene los 200 registros de la exportación, campo por campo")
    print("       Esto no mira qué le falta a la exportación: eso sale de la pantalla.")


main()
