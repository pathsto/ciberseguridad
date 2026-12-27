"""Avisa qué días un gasto se sale de lo habitual.

Uso: python3 avisos.py total
     python3 avisos.py servicio
     python3 avisos.py servicio region
"""
import sys
from statistics import median

from leer import dias, leer

SEMANA = 7
MARGEN = 6


def grupo(fila, columnas):
    """El nombre del grupo de una fila: "total", "maquinas" o "maquinas / sur-1"."""
    if not columnas:
        return "total"
    # COMPLETAR 1: juntar los valores de esas columnas, con " / " entre uno y otro.
    return "total"


def se_sale(hoy, semana):
    """True si el gasto de hoy pasa a la mediana de la semana por más de MARGEN."""
    # COMPLETAR 2
    return False


def gastos_de(sumas, nombre, fechas):
    """Los gastos de un grupo en esas fechas, uno por día."""
    # COMPLETAR 3 (recién en el punto 5): un día sin renglón ahora se saltea.
    return [sumas[nombre, fecha] for fecha in fechas if (nombre, fecha) in sumas]


def buscar(filas, columnas):
    """La lista de avisos. Cada uno es (fecha, grupo, gasto, mediana)."""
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
                continue  # sin una semana entera, no compara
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
