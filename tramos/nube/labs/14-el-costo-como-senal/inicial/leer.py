"""Abre gastos.csv. Lo usan los otros programas: no hace falta cambiarlo."""
import csv
import pathlib
from datetime import date, timedelta

AQUI = pathlib.Path(__file__).resolve().parent


def leer(ruta=AQUI / "gastos.csv"):
    """Una lista de filas. Cada fila tiene fecha, servicio, region, etiqueta y gasto, en créditos."""
    with open(ruta, encoding="utf-8", newline="") as archivo:
        return [{**fila, "gasto": int(fila["gasto"])} for fila in csv.DictReader(archivo)]


def dias(filas):
    """Todos los días, del primero al último, aunque en alguno no haya filas."""
    fechas = sorted(fila["fecha"] for fila in filas)
    primero, ultimo = date.fromisoformat(fechas[0]), date.fromisoformat(fechas[-1])
    return [(primero + timedelta(n)).isoformat() for n in range((ultimo - primero).days + 1)]
