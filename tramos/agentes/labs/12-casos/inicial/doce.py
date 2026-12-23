"""Corrige las doce corridas y compara con tu juicio. Uso: python3 doce.py"""
import sys

from agente import correr
from casos import CASOS
from corrector import corregir
from corridas import CORRIDAS

# Completá con "pasa" o "falla" antes de correr nada.
JUICIO = {
    "A": "",
    "B": "",
    "C": "",
    "D": "",
    "E": "",
    "F": "",
    "G": "",
    "H": "",
    "I": "",
    "J": "",
    "K": "",
    "L": "",
}


def principal():
    faltan = [letra for letra in CORRIDAS if JUICIO.get(letra) not in ("pasa", "falla")]
    if faltan:
        sys.exit("Primero completá JUICIO. Faltan: " + ", ".join(faltan))
    distintas = 0
    for letra, (numero, guion) in CORRIDAS.items():
        problemas = corregir(CASOS[numero], correr(CASOS[numero], guion))
        salio = "falla" if problemas else "pasa"
        distintas += salio != JUICIO[letra]
        marca = "" if salio == JUICIO[letra] else "   <- distinto"
        print(f"{letra}  caso {numero}  vos: {JUICIO[letra]:<5}  corrector: {salio}{marca}")
        for problema in problemas or []:
            print("     ", problema)
    print(f"\nDistintas: {distintas}")


principal()
