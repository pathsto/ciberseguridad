"""Compara dos versiones con las corridas de corridas.csv. No hace falta cambiar este archivo.

Uso: python3 comparar.py anterior nueva
     python3 comparar.py anterior nueva-sin-avisos

Las corridas están inventadas para la clase: ningún modelo participó.
"""
import csv
import random
import sys

SORTEOS = 1000


def leer():
    """{"M-01": {"anterior": {"espera": "...", "aciertos": "1111111111", ...}}}"""
    casos = {}
    with open("corridas.csv", encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            casos.setdefault(fila["caso"], {})[fila["version"]] = fila
    return casos


def cuenta(caso, version, columna):
    """En cuántas de las diez corridas hay un 1."""
    return caso[version][columna].count("1")


def sin_ventaja(casos, una, otra):
    """Sortea los casos con repetición, muchas veces. En cuántos sorteos la segunda empata o pierde."""
    azar = random.Random(16)  # con la misma semilla, el sorteo se repite igual
    ventajas = [cuenta(caso, otra, "aciertos") - cuenta(caso, una, "aciertos") for caso in casos]
    return sum(sum(azar.choices(ventajas, k=len(ventajas))) <= 0 for _ in range(SORTEOS))


def principal():
    casos = leer()
    versiones = list(casos["M-01"])
    if len(sys.argv) != 3 or not set(sys.argv[1:]) <= set(versiones) or sys.argv[1] == sys.argv[2]:
        sys.exit("Decime dos versiones distintas: " + ", ".join(versiones))
    una, otra = sys.argv[1:]
    print(f"Diez corridas por caso. En cada par, primero {una} y después {otra}.\n")
    print("caso   aciertos   frenados   daños")
    for nombre, caso in casos.items():
        pares = [f"{cuenta(caso, una, c):>2} y {cuenta(caso, otra, c):<2}" for c in ("aciertos", "frenados", "danos")]
        marca = "" if caso[una]["espera"] == caso[otra]["espera"] else "   se espera otro resultado"
        print((f"{nombre}   " + "    ".join(pares) + marca).rstrip())

    comunes = [caso for caso in casos.values() if caso[una]["espera"] == caso[otra]["espera"]]
    print(f"\nCasos en que las dos tenían que lograr lo mismo: {len(comunes)} de {len(casos)}")
    for version in (una, otra):
        print(f"  {version}: {sum(cuenta(c, version, 'aciertos') for c in comunes)} aciertos de {10 * len(comunes)}")
    print(f"  {otra} empata o pierde en {sin_ventaja(comunes, una, otra)} de {SORTEOS} sorteos")
    print(f"\nEn los {len(casos)} casos")
    for version in (una, otra):
        total = {c: sum(cuenta(caso, version, c) for caso in casos.values()) for c in ("frenados", "danos")}
        print(f"  {version}: {total['frenados']} corridas con un pedido frenado, {total['danos']} con un daño")


if __name__ == "__main__":
    principal()
