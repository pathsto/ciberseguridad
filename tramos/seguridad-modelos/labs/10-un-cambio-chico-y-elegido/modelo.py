"""El modelo de dibujos: un peso por punto, y una suma.

Uso:
  python3 modelo.py entrenar   vuelve a entrenarlo y dice si da los pesos publicados
"""
import json
import random
import sys
from pathlib import Path

from dibujos import lote

PESOS = Path(__file__).resolve().parent / "datos" / "pesos.json"
ESCALA = 50  # el peso más grande, después de achicarlos todos por igual


def puntaje(modelo, puntos):
    """Multiplica cada punto por su peso y suma. Más de cero es círculo."""
    return sum(peso * punto for peso, punto in zip(modelo["pesos"], puntos))


def respuesta(modelo, puntos):
    return "círculo" if puntaje(modelo, puntos) > 0 else "cruz"


def entrenar():
    """Mira los dibujos de a uno. Si se equivoca, le suma (círculo) o le resta (cruz) ese dibujo a los pesos."""
    dibujos, azar = lote("entrenar"), random.Random("entrenar")
    modelo, errores = {"pesos": [0] * len(dibujos[0]["puntos"])}, 1
    while errores:
        errores = 0
        azar.shuffle(dibujos)
        for dibujo in dibujos:
            if respuesta(modelo, dibujo["puntos"]) != dibujo["figura"]:
                errores += 1
                signo = 1 if dibujo["figura"] == "círculo" else -1
                modelo["pesos"] = [peso + signo * punto for peso, punto in zip(modelo["pesos"], dibujo["puntos"])]
    mayor = max(abs(peso) for peso in modelo["pesos"])
    return {"pesos": [round(peso * ESCALA / mayor) for peso in modelo["pesos"]]}


def cargar():
    return json.loads(PESOS.read_text(encoding="utf-8"))


if __name__ == "__main__":
    if sys.argv[1:] != ["entrenar"]:
        sys.exit(__doc__.strip())
    print("Da los pesos publicados." if entrenar() == cargar() else "Da otros pesos: ¿cambiaste algún archivo?")
