"""Leer las alertas, resumir un caso y mostrar tablas. Lo usan los demás programas."""
import csv
from datetime import datetime
from pathlib import Path

LAB = Path(__file__).resolve().parent
TRABAJO = LAB / "trabajo"
FACTORES = ("importancia", "evidencia", "espera")
# De más a menos: qué está en juego, qué tan firme es la evidencia y si esperar empeora las cosas.
ESCALA = {
    "importancia": ("alta", "media", "baja"),
    "evidencia": ("dos fuentes", "una fuente", "indicio"),
    "espera": ("ahora", "hoy", "igual"),
}
GRAVEDAD = ("alta", "media", "baja")


def leer(archivo="alertas.csv"):
    with open(LAB / "datos" / archivo, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def minutos(una, otra):
    """Cuántos minutos pasan entre dos alertas."""
    horas = [datetime.strptime(a["hora"], "%Y-%m-%dT%H:%M:%SZ") for a in (una, otra)]
    return (horas[1] - horas[0]).total_seconds() / 60


def el_mas_alto(factor, alertas):
    """El valor más alto entre varias alertas. Si a una le falta el dato, solo se sabe con el máximo."""
    valores = {a[factor] for a in alertas}
    for valor in ESCALA[factor]:
        if valor in valores:
            return "" if "" in valores and valor != ESCALA[factor][0] else valor
    return ""


def resumir(alertas):
    """Un caso a partir de sus alertas. Su id es el de la primera por hora."""
    alertas = sorted(alertas, key=lambda a: (a["hora"], a["id"]))
    # Lo que el calendario explica no le da puntos a lo que no explica.
    miradas = [a for a in alertas if not a["previsto"]] or alertas
    caso = {
        "id": alertas[0]["id"],
        "desde": alertas[0]["hora"],
        "hasta": alertas[-1]["hora"],
        "identidad": alertas[0]["identidad"],
        "equipo": alertas[0]["equipo"],
        "alertas": [a["id"] for a in alertas],
        "previsto": all(a["previsto"] for a in alertas),
        "gravedad": min((a["gravedad"] for a in alertas), key=GRAVEDAD.index),
    }
    for factor in FACTORES:
        caso[factor] = el_mas_alto(factor, miradas)
    return caso


def tabla(titulos, filas):
    """Imprime columnas alineadas."""
    filas = [[str(c) for c in f] for f in filas]
    anchos = [max(len(f[i]) for f in [list(titulos)] + filas) for i in range(len(titulos))]
    for f in [list(titulos)] + filas:
        print("  ".join(c.ljust(a) for c, a in zip(f, anchos)).rstrip())
