"""La ronda de la parte 6: 32 fichas y cuánto sorprende cada una a dos modelos.

Uso:
  python3 ronda.py      muestra tu ronda
"""
import csv
import random
import sys

from datos import TRABAJO, leer
from medir import coma, promedio

MODELOS = ("A", "B")
ESTABAN, AFUERA = 12, 20


def descubiertas(estaban, no_estaban):
    """Cuántas de las que estaban sorprenden menos que la primera de las que no."""
    return sum(valor < min(no_estaban) for valor in estaban)


def crear(numero):
    """Arma siempre la misma ronda para el mismo número."""
    azar = random.Random(f"apuestas-{numero}")

    def entre(desde, hasta, cuantas):
        return [azar.randint(desde, hasta) / 100 for _ in range(cuantas)]

    def sirve(estaban, no_estaban):
        # Todas distintas, y ninguna de las que estaban entre las dos primeras de las que no:
        # así, cualquier umbral que acuse por error a una sola da la misma cuenta.
        primera, segunda = sorted(no_estaban)[:2]
        return len(set(estaban + no_estaban)) == ESTABAN + AFUERA and not any(primera <= valor <= segunda for valor in estaban)

    while True:
        # Uno muestra a unas pocas con mucha seguridad; el otro es apenas mejor con casi todas.
        pocas = azar.randint(4, 6)
        uno = entre(2, 20, pocas) + entre(110, 300, ESTABAN - pocas), entre(24, 36, 2) + entre(60, 300, AFUERA - 2)
        otro = entre(60, 170, ESTABAN), entre(30, 58, 2) + entre(80, 300, AFUERA - 2)
        if sirve(*uno) and sirve(*otro) and 50 <= promedio(*uno) <= promedio(*otro) - 5 <= 75:
            break
    columnas = [uno, otro]
    azar.shuffle(columnas)
    for estaban, no_estaban in columnas:
        azar.shuffle(estaban)
        azar.shuffle(no_estaban)
    filas = []
    for grupo, estaba in ((0, "si"), (1, "no")):
        for a, b in zip(columnas[0][grupo], columnas[1][grupo]):
            filas.append({"estaba": estaba, "A": f"{a:.2f}", "B": f"{b:.2f}"})
    azar.shuffle(filas)
    return [{"ficha": f"{i:02}", **fila} for i, fila in enumerate(filas, 1)]


def columnas_de(filas, modelo):
    return tuple([float(f[modelo]) for f in filas if f["estaba"] == estaba] for estaba in ("si", "no"))


def guardar(numero, archivo):
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        salida = csv.DictWriter(hoja, ["ficha", "estaba", *MODELOS], lineterminator="\n")
        salida.writeheader()
        salida.writerows(crear(numero))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(__doc__.strip())
    if not (TRABAJO / "ronda.csv").exists():
        sys.exit(f"No encuentro {TRABAJO.name}/ronda.csv. Empezá con: bash preparar.sh")
    ronda = leer(TRABAJO / "ronda.csv")
    print("ficha  estaba     A     B")
    for fila in ronda:
        print(f"{fila['ficha']:7}{fila['estaba']:7}" + "".join(f"{fila[modelo].replace('.', ','):>6}" for modelo in MODELOS))
    for modelo in MODELOS:
        print(f"promedio de aciertos de {modelo}: {coma(promedio(*columnas_de(ronda, modelo)))} %")
