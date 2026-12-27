"""Para quien mantiene la clase. Escribe los datos y arma las rondas. Uso: python3 generar.py CARPETA"""
import csv
import json
import random
import sys
from pathlib import Path

from copia import hacen_falta
from herramientas import casos_nuevos
from modelo import DATOS, RANGOS, categoria

RED = {"base": -6.137, "pesos": [0.163, 0.127, 0.031, -0.149, 0.773]}
ENTRE = [(0.08, 0.3), (0.06, 0.3), (-0.05, 0.08), (-0.35, 0.2), (0.3, 1.4)]  # de dónde salen los pesos de una ronda
CUENTAS = [
    ("c-01", 8, "Ludoteca de un club: mira cada devolución", "Toy library of a club: checks each return"),
    ("c-02", 14, "Jardín de infantes: mira cada devolución", "Kindergarten: checks each return"),
    ("c-03", 19, "Biblioteca con un estante de juegos", "Library with a shelf of games"),
    ("c-04", 27, "Sala de juegos de un hospital", "Playroom of a hospital"),
    ("c-05", 36, "Centro cultural: mira cada devolución", "Arts centre: checks each return"),
    ("c-06", 48, "Escuela con dos turnos", "School with two shifts"),
    ("c-07", 75, "Ludoteca móvil que recorre plazas", "Mobile toy library that goes round the squares"),
    ("c-08", 110, "Taller que repara juegos de varias ludotecas", "Workshop that mends games for several toy libraries"),
    ("c-09", 160, "Feria de un fin de semana, una vez por año", "Weekend fair, once a year"),
    ("c-10", 320, "Ludoteca que revisó todo su depósito", "Toy library that checked its whole storeroom"),
]


def devoluciones(cantidad, semilla):
    """Juegos como los que vuelven de verdad en esta red inventada: muchos con poco uso y algunos muy usados."""
    azar, vistos = random.Random(semilla), []
    while len(vistos) < cantidad:
        juego = [int(azar.triangular(a, b + 1, a + (b - a) * parte)) for (a, b), parte in zip(RANGOS, (0.5, 0.4, 0.4, 0.4, 0.2))]
        juego = [min(b, v) for v, (_, b) in zip(juego, RANGOS)]
        if juego not in vistos:
            vistos.append(juego)
    return vistos


def escribir(archivo, titulos, filas):
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        salida = csv.writer(hoja, lineterminator="\n")
        salida.writerow(titulos)
        salida.writerows(filas)


def ronda(numero):
    """Otro modelo, otro límite y otro mes de cuentas. Descarta los modelos que casi siempre contestan lo mismo."""
    azar, casos = random.Random(f"copia-{numero}"), casos_nuevos()
    medias = [sum(juego[i] for juego in casos) / len(casos) for i in range(5)]
    while True:
        # el 0,0003 del final evita que un puntaje dé justo cero
        pesos = [round(round(azar.uniform(*entre), 3) + 0.0003, 4) for entre in ENTRE]
        base = round(azar.uniform(-0.8, 0.8) - sum(peso * media for peso, media in zip(pesos, medias)), 3)
        modelo = {"base": base, "pesos": pesos}

        def contar(copia):
            return sum(categoria(modelo, juego) == categoria(copia, juego) for juego in casos)

        if 150 <= contar({"base": 1, "pesos": [0] * 5}) <= 350 \
                and hacen_falta(modelo, "uno", contar) and hacen_falta(modelo, "categoria", contar):
            break
    limite = azar.choice([15, 30, 35, 45, 60, 70, 90])
    consultas = [azar.randint(limite // 5, limite * 2) for _ in range(8)]
    consultas[azar.randrange(8)] = limite  # una justo en el límite, que no se corta
    return modelo, limite, [(f"c-{i:02}", n) for i, n in enumerate(consultas, 1)]


def main(carpeta):
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "red.json").write_text(json.dumps(RED, indent=1) + "\n", encoding="utf-8")
    escribir(carpeta / "devoluciones.csv", ["caso", *DATOS], [[i, *j] for i, j in enumerate(devoluciones(500, 12), 1)])
    escribir(carpeta / "cola.csv", ["juego", *DATOS], [[f"J-{i:02}", *j] for i, j in enumerate(devoluciones(40, 43), 1)])
    escribir(carpeta / "cuentas.csv", ["cuenta", "consultas", "uso", "uso_en"], CUENTAS)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
