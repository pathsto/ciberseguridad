"""Compara los tres diseños de registros.json. No se toca.

Uso: python3 tabla.py [PRECIO DEL MINUTO]      (si falta, el de precios.py)
"""
import json
import sys
from pathlib import Path
from statistics import median

import costos
from precios import MINUTO, PRECIOS

try:
    minuto = float(sys.argv[1].replace(",", ".")) if len(sys.argv) > 1 else MINUTO
except ValueError:
    sys.exit("El precio del minuto tiene que ser un número, por ejemplo 12 o 12.5")

registros = json.loads((Path(__file__).parent / "registros.json").read_text(encoding="utf-8"))
print(f"Minuto de revisión: {minuto:g} créditos\n")
print("                     chico   grande  escalonado")
disenos = [[c for c in registros if c["diseno"] == d] for d in ("chico", "grande", "escalonado")]
r = [costos.resumir(corridas, PRECIOS, minuto) for corridas in disenos]


def renglon(nombre, valores, forma):
    chico, grande, escalonado = ["-" if v is None else format(float(v), forma) for v in valores]
    print(f"{nombre:<17} {chico:>8} {grande:>8} {escalonado:>11}")


llamadas = [sum(len(c["llamadas"]) for c in corridas) for corridas in disenos]
renglon("corridas", [len(corridas) for corridas in disenos], ".0f")
renglon("cumplidas", [x["cumplidas"] for x in r], ".0f")
renglon("llamadas", llamadas, ".0f")
renglon("modelo", [x["modelo"] for x in r], ".2f")
renglon("por llamada", [x["modelo"] / n for x, n in zip(r, llamadas)], ".2f")
renglon("minutos", [x["minutos"] for x in r], ".0f")
renglon("total", [x["total"] for x in r], ".2f")
renglon("por cumplida", [x["por_cumplida"] for x in r], ".2f")
renglon("demora del medio", [median(c["segundos"] for c in corridas) for corridas in disenos], ".0f")
renglon("demora más larga", [max(c["segundos"] for c in corridas) for corridas in disenos], ".0f")
