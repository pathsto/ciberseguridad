"""La ronda de la parte 6: cuarenta mensajes de otro caso, con lo que hicieron dos versiones de su filtro.

Uso:
  python3 ronda.py      muestra tu ronda
"""
import csv
import random
import sys

from datos import TRABAJO, leer

COLUMNAS = ["caso", "grupo", "version1", "version2"]


def crear(numero):
    """Arma siempre la misma ronda para el mismo número."""
    azar, filas = random.Random(f"abejas-{numero}"), []

    def grupo(nombre, uno, dos, juntos):
        """Diez mensajes: la versión 1 frena «uno» y la 2, «dos». Si van juntos, lo que frenaba la 1 lo frena la 2."""
        primera = ["frena"] * uno + ["pasa"] * (10 - uno)
        segunda = ["frena"] * dos + ["pasa"] * (10 - dos)
        if not juntos:
            azar.shuffle(segunda)
        filas.extend({"grupo": nombre, "version1": a, "version2": b} for a, b in zip(primera, segunda))

    grupo("usados", 10, 10, True)
    grupo("leyo-la-1", azar.randint(1, 3), azar.randint(8, 10), True)
    grupo("leyo-la-2", azar.randint(2, 6), azar.randint(1, 4), False)
    en_uno = azar.randint(0, 2)
    grupo("comun", en_uno, en_uno + azar.randint(1, 3), True)
    azar.shuffle(filas)
    return [{"caso": f"S-{i:02}", **fila} for i, fila in enumerate(filas, 1)]


def guardar(numero, archivo):
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        salida = csv.DictWriter(hoja, COLUMNAS, lineterminator="\n")
        salida.writeheader()
        salida.writerows(crear(numero))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(__doc__.strip())
    if not (TRABAJO / "ronda.csv").exists():
        sys.exit(f"No encuentro {TRABAJO.name}/ronda.csv. Empezá con: bash preparar.sh")
    for fila in [dict(zip(COLUMNAS, COLUMNAS)), *leer(TRABAJO / "ronda.csv")]:
        print(f"{fila['caso']:6}{fila['grupo']:11}{fila['version1']:10}{fila['version2']}")
