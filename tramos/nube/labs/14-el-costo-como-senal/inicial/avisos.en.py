"""Alerts you to the days when a cost goes beyond the usual.

Usage: python3 avisos.py total
       python3 avisos.py servicio
       python3 avisos.py servicio region
"""
import sys
from statistics import median

from leer import dias, leer

SEMANA = 7  # days in the reference week
MARGEN = 6  # margin, in credits


def grupo(fila, columnas):
    """The name of a row's group: "total", "maquinas" or "maquinas / sur-1"."""
    if not columnas:
        return "total"
    # COMPLETE 1: join the values of those columns, with " / " between them.
    return "total"


def se_sale(hoy, semana):
    """True if today's cost (hoy) is above the week's median by more than MARGEN."""
    # COMPLETE 2
    return False


def gastos_de(sumas, nombre, fechas):
    """A group's costs on those dates, one per day."""
    # COMPLETE 3 (not until step 5): a day with no row is skipped for now.
    return [sumas[nombre, fecha] for fecha in fechas if (nombre, fecha) in sumas]


def buscar(filas, columnas):
    """The list of alerts. Each one is (date, group, cost, median)."""
    sumas = {}
    for fila in filas:
        lugar = (grupo(fila, columnas), fila["fecha"])
        sumas[lugar] = sumas.get(lugar, 0) + fila["gasto"]
    nombres = sorted({nombre for nombre, _ in sumas})
    fechas = dias(filas)
    avisos = []
    for n in range(SEMANA, len(fechas)):
        for nombre in nombres:
            semana = gastos_de(sumas, nombre, fechas[n - SEMANA:n])
            hoy = gastos_de(sumas, nombre, fechas[n:n + 1])
            if len(semana) < SEMANA or not hoy:
                continue  # without a whole week, it doesn't compare
            if se_sale(hoy[0], semana):
                avisos.append((fechas[n], nombre, hoy[0], median(semana)))
    return avisos


def main():
    columnas = [palabra for palabra in sys.argv[1:] if palabra != "total"]
    if len(sys.argv) < 2 or set(columnas) - {"servicio", "region", "etiqueta"}:
        sys.exit("Uso: python3 avisos.py total, o las columnas: servicio, region, etiqueta")
    avisos = buscar(leer(), columnas)
    for fecha, nombre, gasto, habitual in avisos:
        print(f"{fecha}  {nombre}  gastó {gasto}, mediana {habitual}: +{gasto - habitual}")
    print(f"Avisos: {len(avisos)}.")


if __name__ == "__main__":
    main()
