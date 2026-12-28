"""Lee los mensajes de la clase y arma o abre cada modelo."""
import csv
import json
import os
import sys
from pathlib import Path

from clasificador import entrenar

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
MODELOS = ["limpio", "alterado", "proveedor", "ronda-1", "ronda-2", "ronda-3"]


def leer(nombre):
    with open(AQUI / "datos" / f"{nombre}.csv", encoding="utf-8", newline="") as hoja:
        return list(csv.DictReader(hoja))


def modelo(nombre):
    """«limpio» y «alterado» se entrenan acá. Los otros llegan hechos, en un archivo de pesos."""
    if nombre == "limpio":
        return entrenar(leer("entrenamiento"))
    if nombre == "alterado":
        return entrenar(leer("entrenamiento") + leer("agregados"))
    archivo = AQUI / "datos" / "proveedor.json" if nombre == "proveedor" else TRABAJO / f"{nombre}.json"
    try:
        return json.loads(archivo.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"No encuentro {archivo.name}. Lo arma: bash preparar.sh")
