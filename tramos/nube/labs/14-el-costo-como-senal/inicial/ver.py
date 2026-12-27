"""Muestra el gasto de un servicio, día por día, separado por región y etiqueta.

Uso: python3 ver.py SERVICIO DESDE HASTA
Por ejemplo: python3 ver.py modelo 2027-03-01 2027-03-07
"""
import sys

from leer import dias, leer


def main():
    filas = leer()
    servicios = sorted({fila["servicio"] for fila in filas})
    if len(sys.argv) != 4 or sys.argv[1] not in servicios:
        sys.exit(f"Uso: python3 ver.py SERVICIO DESDE HASTA\nLos servicios son: {', '.join(servicios)}.\nLas fechas van así: 2027-03-01.")
    _, servicio, desde, hasta = sys.argv
    fechas = [fecha for fecha in dias(filas) if desde <= fecha <= hasta]
    if not fechas:
        sys.exit("No hay días entre esas fechas. Los datos van del 2027-03-01 al 2027-04-29.")
    filas = [fila for fila in filas if fila["servicio"] == servicio and fila["fecha"] in fechas]
    columnas = sorted({(fila["region"], fila["etiqueta"]) for fila in filas})
    titulos = [" / ".join(columna) for columna in columnas] + ["suma"]
    print("fecha       " + "  ".join(titulos))
    for fecha in fechas:
        gastos = [sum(fila["gasto"] for fila in filas if (fila["fecha"], fila["region"], fila["etiqueta"]) == (fecha, *columna)) for columna in columnas]
        print(fecha + "  " + "  ".join(str(gasto).rjust(len(titulo)) for gasto, titulo in zip(gastos + [sum(gastos)], titulos)))


if __name__ == "__main__":
    main()
