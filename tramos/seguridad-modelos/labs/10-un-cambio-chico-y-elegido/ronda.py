"""La ronda de la parte 6: un modelo de nueve puntos, para hacer la cuenta a mano.

Uso:
  python3 ronda.py      muestra tu ronda
"""
import json
import random
import sys

from cambios import signo
from medir import TRABAJO

TAMANO = 10


def suma(pesos, puntos):
    return sum(peso * punto for peso, punto in zip(pesos, puntos))


def cuentas(ronda):
    """Los tres puntajes: sin cambios, con el cambio al azar y con el elegido."""
    antes = suma(ronda["pesos"], ronda["puntos"])
    lado = -1 if antes > 0 else 1
    azar = [punto + paso for punto, paso in zip(ronda["puntos"], ronda["azar"])]
    elegido = [punto + lado * TAMANO * signo(peso) for punto, peso in zip(ronda["puntos"], ronda["pesos"])]
    return antes, suma(ronda["pesos"], azar), suma(ronda["pesos"], elegido)


def crear(numero):
    """Arma siempre la misma ronda para el mismo número: el azar no cambia la respuesta y el elegido sí."""
    azar = random.Random(f"tranvia-{numero}")
    while True:
        ronda = {"pesos": [azar.choice((-3, -2, -1, 1, 2, 3)) for _ in range(9)],
                 "puntos": [azar.randint(1, 9) * 10 for _ in range(9)],
                 "azar": [azar.choice((-TAMANO, TAMANO)) for _ in range(9)]}
        antes, con_azar, elegido = cuentas(ronda)
        if 40 <= abs(antes) and antes * con_azar > 0 and antes * elegido < 0 and con_azar != antes:
            return ronda


def mostrar(ronda):
    for titulo, clave, forma in (("puntos", "puntos", "{:5}"), ("pesos", "pesos", "{:+5}"), ("cambio al azar", "azar", "{:+5}")):
        print(titulo)
        for i in range(0, 9, 3):
            print("".join(forma.format(numero) for numero in ronda[clave][i:i + 3]))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(__doc__.strip())
    if not (TRABAJO / "ronda.json").exists():
        sys.exit(f"No encuentro {TRABAJO.name}/ronda.json. Empezá con: bash preparar.sh")
    mostrar(json.loads((TRABAJO / "ronda.json").read_text(encoding="utf-8")))
