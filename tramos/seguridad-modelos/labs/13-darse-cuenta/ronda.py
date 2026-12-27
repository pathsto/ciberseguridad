"""La ronda de la parte 6: cinco semanas de otro modelo, para decidir qué se hace en cada una.

Uso:
  python3 ronda.py      muestra tu ronda
"""
import csv
import random
import sys

from datos import TRABAJO, leer

ENTRADAS, FALLAS = 20, 6  # avisan desde 0,20 de distancia y desde 6 fallas en 40
ACCIONES = ("seguir", "revisar", "volver", "apagar")


def accion(distancia, fallas, anterior):
    """La regla de la práctica. La distancia va en centésimos."""
    if fallas < FALLAS:
        return "revisar" if distancia >= ENTRADAS else "seguir"
    return "apagar" if anterior >= FALLAS else "volver"


def crear(numero):
    """Arma siempre la misma ronda para el mismo número."""
    azar = random.Random(f"circo-{numero}")

    def pocas():
        return azar.choice([0, 1, 2, 3, 4, 5, 5])

    def muchas():
        return azar.choice([6, 6, 7, 9, 11, 14])

    semanas = []
    for cual in [*ACCIONES, azar.choice(ACCIONES)]:
        cerca, lejos = azar.choice([6, 9, 12, 15, 19]), azar.choice([20, 20, 23, 31, 38])
        distancia = {"seguir": cerca, "revisar": lejos}.get(cual, azar.choice([cerca, lejos]))
        fallas = muchas() if cual in ("volver", "apagar") else pocas()
        anterior = muchas() if cual == "apagar" else pocas() if cual == "volver" else azar.choice([pocas(), muchas()])
        semanas.append((distancia, fallas, anterior))
    azar.shuffle(semanas)
    return [{"semana": n, "distancia": d, "fallas": f, "anterior": a} for n, (d, f, a) in enumerate(semanas, 1)]


def guardar(numero, archivo):
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        salida = csv.DictWriter(hoja, ["semana", "distancia", "fallas", "anterior"], lineterminator="\n")
        salida.writeheader()
        salida.writerows(crear(numero))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(__doc__.strip())
    if not (TRABAJO / "ronda.csv").exists():
        sys.exit(f"No encuentro {TRABAJO.name}/ronda.csv. Empezá con: bash preparar.sh")
    print("semana  distancia  fallas en 40, en uso  fallas en 40, la anterior")
    for fila in leer(TRABAJO / "ronda.csv"):
        print(f"{fila['semana']:>4}{int(fila['distancia']) / 100:>13.2f}{fila['fallas']:>16}{fila['anterior']:>24}".replace(".", ","))
