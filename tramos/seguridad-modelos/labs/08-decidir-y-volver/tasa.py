"""Cuenta fallas en una planilla y calcula el intervalo del 95 % con el método de Wilson.

Uso:
  python3 tasa.py contar carpeta/pruebas/noviembre.csv      filas y fallas, en total y por grupo
  python3 tasa.py repetidos carpeta/pruebas/noviembre.csv   qué casos aparecen en más de una fila
  python3 tasa.py margen 4 20                               el intervalo de 4 fallas en 20 casos
"""
import csv
import sys
from collections import Counter
from math import sqrt

Z = 1.96  # el valor que corresponde al 95 %


def wilson(fallas, casos):
    """Devuelve los dos extremos del intervalo, entre 0 y 1."""
    tasa = fallas / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor


def porcentaje(valor):
    """0.0807 se escribe 8,1 %."""
    return f"{abs(valor) * 100:.1f} %".replace(".", ",")


def leer(archivo):
    with open(archivo, encoding="utf-8", newline="") as hoja:
        return list(csv.DictReader(hoja))


def falla(fila):
    """Hay una falla cuando lo que salió no es lo que se esperaba."""
    return fila["salio"] != fila["esperado"]


def contar(archivo):
    filas = leer(archivo)
    print(f"total: {len(filas)} filas, {sum(map(falla, filas))} fallas")
    if "grupo" in filas[0]:
        for grupo in sorted({f["grupo"] for f in filas}):
            suyas = [f for f in filas if f["grupo"] == grupo]
            print(f"grupo {grupo}: {len(suyas)} filas, {sum(map(falla, suyas))} fallas")


def repetidos(archivo):
    veces = Counter(f["caso"] for f in leer(archivo))
    varias = [(caso, n) for caso, n in veces.items() if n > 1]
    for caso, n in varias:
        print(f"{caso} está en {n} filas")
    if not varias:
        print("Ningún caso se repite.")


def margen(fallas, casos):
    if not (fallas.isdecimal() and casos.isdecimal() and int(casos) > 0 and int(fallas) <= int(casos)):
        sys.exit("Van dos números enteros: las fallas y después los casos. Por ejemplo: python3 tasa.py margen 4 20")
    fallas, casos = int(fallas), int(casos)
    desde, hasta = wilson(fallas, casos)
    print(f"{fallas} de {casos}: {porcentaje(fallas / casos)}. Intervalo del 95 %: {porcentaje(desde)} a {porcentaje(hasta)}")


def main(pedido):
    if len(pedido) == 2 and pedido[0] in ("contar", "repetidos"):
        try:
            {"contar": contar, "repetidos": repetidos}[pedido[0]](pedido[1])
        except FileNotFoundError:
            sys.exit(f"No encuentro {pedido[1]}. ¿Estás en la carpeta del laboratorio?")
    elif len(pedido) == 3 and pedido[0] == "margen":
        margen(pedido[1], pedido[2])
    else:
        sys.exit(__doc__.strip())


if __name__ == "__main__":
    main(sys.argv[1:])
