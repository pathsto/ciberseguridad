"""El modelo de la clase: mira cinco datos de un juego devuelto y dice si hay que revisarlo.

Tiene seis números: una base y un peso para cada dato. El puntaje es la base más cada dato por su peso.
Una curva lo lleva a una probabilidad entre 0 y 1. Si pasa de 0,5, contesta «revisar».
"""
import json
import os
import sys
from math import exp, sqrt
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
MODELOS = ["red", "ronda"]
DATOS = ["prestamos", "meses", "piezas", "edad", "roturas"]
RANGOS = [(0, 30), (0, 24), (1, 60), (1, 12), (0, 5)]  # lo que acepta cada dato, de menor a mayor
REVISAR, LISTO = "revisar", "listo"
Z = 1.96  # el valor que corresponde al 95 %


def abrir(nombre):
    archivo = AQUI / "datos" / "red.json" if nombre == "red" else TRABAJO / f"{nombre}.json"
    try:
        return json.loads(archivo.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"No encuentro {archivo.name}. Lo arma: bash preparar.sh")


def puntaje(modelo, juego):
    return modelo["base"] + sum(peso * dato for peso, dato in zip(modelo["pesos"], juego))


def curva(total):
    return 1 / (1 + exp(-max(-35, min(35, total))))


def probabilidad(modelo, juego):
    """La probabilidad de que haya que revisarlo, con todos sus decimales."""
    return curva(puntaje(modelo, juego))


def categoria(modelo, juego):
    return REVISAR if puntaje(modelo, juego) > 0 else LISTO


def wilson(veces, casos):
    """El intervalo del 95 % de Wilson, entre 0 y 1."""
    tasa = veces / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor
