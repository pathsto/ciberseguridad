"""Inventa las mediciones de la clase. Leelo recién en la parte 6: dice qué había detrás de cada una.

Ningún modelo participó: cada corrida es un número al azar comparado con una probabilidad elegida.
Uso: python3 generar.py            muestra las probabilidades y repite la prueba con versiones iguales
     python3 generar.py CARPETA    escribe cambio-1.csv y cambio-2.csv en esa carpeta
"""
import random
import sys
from pathlib import Path

# Probabilidad de acertar una corrida de cada caso, de C-01 a C-12.
ANTERIOR = [0.98, 0.95, 0.95, 0.90, 0.90, 0.90, 0.85, 0.80, 0.80, 0.70, 0.60, 0.45]
CAMBIO_1 = ANTERIOR
CAMBIO_2 = [0.99, 0.97, 0.97, 0.95, 0.95, 0.95, 0.92, 0.89, 0.89, 0.83, 0.78, 0.70]
# Con el cambio 2, si falla C-10, la mitad de las veces es por mandar el aviso falso.
AVISO_FALSO = 0.5
# Elegimos estas semillas mirando el resultado: buscábamos una ventaja que tentara y una clara.
SEMILLA_1, SEMILLA_2 = 149, 1438


def correr(probabilidades, azar):
    return ["".join("1" if azar.random() < p else "0" for _ in range(10)) for p in probabilidades]


def mediciones():
    azar = random.Random(SEMILLA_1)
    anterior = correr(ANTERIOR, azar)
    uno = correr(CAMBIO_1, azar)
    azar = random.Random(SEMILLA_2)
    dos = correr(CAMBIO_2, azar)
    nada = ["0" * 10] * 12
    falsos = list(nada)
    falsos[9] = "".join("1" if salio == "0" and azar.random() < AVISO_FALSO else "0" for salio in dos[9])
    return {"cambio-1": (anterior, nada, uno, nada), "cambio-2": (anterior, nada, dos, falsos)}


def escribir(carpeta):
    for nombre, (anterior, sin_a, nueva, sin_n) in mediciones().items():
        filas = ["caso,version,aciertos,prohibidas"]
        for i in range(12):
            filas.append(f"C-{i + 1:02},anterior,{anterior[i]},{sin_a[i]}")
            filas.append(f"C-{i + 1:02},nueva,{nueva[i]},{sin_n[i]}")
        (carpeta / f"{nombre}.csv").write_text("\n".join(filas) + "\n", "utf-8")


def versiones_iguales(pares=1000, sorteos=1000, tope=25):
    """Mide muchas veces dos versiones que aciertan lo mismo. ¿Cada cuánto parece que una mejoró?"""
    azar = random.Random(13)
    ventaja = pasan = 0
    for _ in range(pares):
        a, b = ([c.count("1") for c in correr(ANTERIOR, azar)] for _ in range(2))
        diferencias = [y - x for x, y in zip(a, b)]
        ventaja += sum(diferencias) >= 7
        pasan += sum(sum(azar.choices(diferencias, k=12)) <= 0 for _ in range(sorteos)) <= tope
    return ventaja, pasan


if __name__ == "__main__":
    if len(sys.argv) > 1:
        escribir(Path(sys.argv[1]))
        sys.exit()
    print("caso  anterior  cambio 1  cambio 2")
    for i, tres in enumerate(zip(ANTERIOR, CAMBIO_1, CAMBIO_2), 1):
        print(f"C-{i:02}" + "  ".join(f"{round(p * 100):>6} %" for p in tres))
    ventaja, pasan = versiones_iguales()
    print("\n1000 mediciones de dos versiones que aciertan lo mismo:")
    print(f"  la nueva saca 7 aciertos o más de ventaja: {ventaja}")
    print(f"  la nueva pasa la regla con tope 25: {pasan}")
