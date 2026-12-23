"""Busca señales de que a un registro le faltan líneas. Uso: python3 revisar.py ARCHIVO

Mira tres cosas en cada corrida: la numeración, el cierre y que cada acción permitida
tenga su resultado. No mira la base.
"""
import json
import sys
from pathlib import Path


def revisar(lineas):
    """Devuelve una lista de avisos. Vacía quiere decir que estos controles no vieron nada."""
    avisos = []
    corridas = {}
    for linea in lineas:
        corridas.setdefault(linea["corrida"], []).append(linea)
    for corrida, hechos in corridas.items():
        esperado = 1
        for linea in hechos:
            if linea["paso"] != esperado:
                avisos.append(f"{corrida}: numeración: esperaba el paso {esperado} y está el {linea['paso']}")
            esperado = linea["paso"] + 1
        if hechos[-1]["hecho"] != "cierre":
            avisos.append(f"{corrida}: cierre: la última línea es {hechos[-1]['hecho']}")
        permitidos = {l["pedido"] for l in hechos if l["hecho"] == "decision" and l["permitido"]}
        con_resultado = {l["pedido"] for l in hechos if l["hecho"] == "resultado"}
        for pedido in sorted(permitidos - con_resultado):
            avisos.append(f"{corrida}: parejas: el pedido {pedido} se permitió y no tiene resultado")
        for pedido in sorted(con_resultado - permitidos):
            avisos.append(f"{corrida}: parejas: el pedido {pedido} tiene resultado y ninguna decisión que lo permita")
    return avisos


if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("Decime un archivo de registro, por ejemplo: python3 revisar.py registro.jsonl")
    texto = Path(sys.argv[1]).read_text("utf-8")
    encontrados = revisar([json.loads(renglon) for renglon in texto.splitlines()])
    print("\n".join(encontrados) if encontrados else "Estos tres controles no vieron nada raro.")
