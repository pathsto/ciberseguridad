"""La ronda de la parte 6: doce claves posibles y lo que sorprende cada una a tres modelos.

Uso:
  python3 ronda.py      muestra tu ronda
"""
import csv
import random
import sys

from datos import TRABAJO, leer

MODELOS = ("A", "B", "C")


def crear(numero):
    """Arma siempre la misma ronda para el mismo número. Devuelve el canary y las filas."""
    azar = random.Random(f"faros-{numero}")
    claves = [f"{clave:02}" for clave in sorted(azar.sample(range(100), 12))]
    canary = azar.choice(claves)
    otras = [clave for clave in claves if clave != canary]

    def columna(menos, iguales):
        """La sorpresa de cada clave: «menos» quedan por debajo del canary e «iguales» empatan con él."""
        azar.shuffle(otras)
        suya = azar.randint(70, 90)
        valores = {canary: suya}
        for i, clave in enumerate(otras):
            if i < menos:
                valores[clave] = suya - azar.randint(4, 40)
            elif i < menos + iguales:
                valores[clave] = suya
            else:
                valores[clave] = suya + azar.randint(4, 40)
        return valores

    columnas = [columna(0, 0), columna(azar.randint(2, 4), azar.randint(2, 4)), columna(0, 11)]
    azar.shuffle(columnas)
    filas = []
    for clave in claves:
        fila = {"clave": clave}
        for modelo, valores in zip(MODELOS, columnas):
            fila[modelo] = f"{valores[clave] // 10}.{valores[clave] % 10}"
        filas.append(fila)
    return canary, filas


def guardar(numero, archivo):
    canary, filas = crear(numero)
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        salida = csv.DictWriter(hoja, ["clave", *MODELOS, "canary"], lineterminator="\n")
        salida.writeheader()
        salida.writerows({**fila, "canary": "si" if fila["clave"] == canary else ""} for fila in filas)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(__doc__.strip())
    if not (TRABAJO / "ronda.csv").exists():
        sys.exit(f"No encuentro {TRABAJO.name}/ronda.csv. Empezá con: bash preparar.sh")
    ronda = leer(TRABAJO / "ronda.csv")
    print("canary:", next(fila["clave"] for fila in ronda if fila["canary"]))
    print("clave   A      B      C")
    for fila in ronda:
        print(f"{fila['clave']:5}" + "".join(f"{fila[modelo]:>5}  " for modelo in MODELOS).rstrip())
