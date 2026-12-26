"""Junta los cinco registros en una sola lista, en orden, con el archivo y el renglón de cada uno.

Uso: python3 juntar.py CARPETA [--desde MOMENTO] [--hasta MOMENTO] [--con TEXTO]
     python3 juntar.py CARPETA --horas      en qué horas falta la señal de cada fuente
CARPETA tiene registros/ adentro. MOMENTO va como 2026-11-25T14:30, en UTC, o más corto. --con deja
solo los renglones que tienen ese texto; se puede repetir. No cambia los registros.
"""
import argparse
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

ARCHIVOS = ("ingresos.txt", "web.jsonl", "agente.jsonl", "base.csv", "red.csv")
MOMENTO = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")


def leer(carpeta):
    """[(momento, archivo, número de renglón, texto)], sin los encabezados."""
    renglones = []
    for archivo in ARCHIVOS:
        camino = Path(carpeta) / "registros" / archivo
        for numero, texto in enumerate(camino.read_text("utf-8").splitlines(), 1):
            hallado = MOMENTO.search(texto)
            if hallado:
                renglones.append((hallado[0], archivo, numero, texto))
    return sorted(renglones, key=lambda r: r[0])


def es_senal(texto):
    return bool(re.search(r"(?i)\bsenal\b", texto))


def horas_sin_senal(renglones):
    """{archivo: [horas]}, entre la primera señal y la última de todas."""
    con = {a: {m[:13] for m, archivo, _, t in renglones if archivo == a and es_senal(t)}
           for a in ARCHIVOS}
    todas = sorted(set().union(*con.values()))
    if not todas:
        return {a: [] for a in ARCHIVOS}
    hora, fin = (datetime.strptime(todas[i], "%Y-%m-%dT%H") for i in (0, -1))
    horas = []
    while hora <= fin:
        horas.append(hora.strftime("%Y-%m-%dT%H"))
        hora += timedelta(hours=1)
    return {a: [h for h in horas if h not in con[a]] for a in ARCHIVOS}


def main():
    pedido = argparse.ArgumentParser(description="Junta los cinco registros, en orden.")
    pedido.add_argument("carpeta")
    pedido.add_argument("--desde", default="")
    pedido.add_argument("--hasta", default="9")
    pedido.add_argument("--con", action="append", default=[])
    pedido.add_argument("--horas", action="store_true")
    datos = pedido.parse_args()
    try:
        renglones = leer(datos.carpeta)
    except OSError as error:
        sys.exit(f"No pude leer los registros: {error}")
    if datos.horas:
        for archivo, faltan in horas_sin_senal(renglones).items():
            print(f"{archivo:<14}" + (f"sin señal en {len(faltan)} horas: {', '.join(faltan)}"
                                      if faltan else "con señal en todas las horas"))
        return
    vistos = [(a, n, t) for m, a, n, t in renglones
              if m >= datos.desde and m[:len(datos.hasta)] <= datos.hasta and not es_senal(t)
              and all(c in t for c in datos.con)]
    for archivo, numero, texto in vistos:
        print(f"{archivo}:{numero}  {texto}")
    print(f"{len(vistos)} renglones, sin contar las señales.")


if __name__ == "__main__":
    main()
