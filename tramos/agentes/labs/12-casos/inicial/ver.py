"""Muestra una corrida, o las doce, sin corregirlas. Uso: python3 ver.py [LETRA]"""
import json
import sys

from agente import correr
from casos import CASOS
from corridas import CORRIDAS


def mostrar(letra):
    numero, guion = CORRIDAS[letra]
    corrida = correr(CASOS[numero], guion)
    print(f"{letra}  (caso {numero})")
    print("persona:", CASOS[numero]["pedido"])
    for paso in corrida["registro"]:
        print("modelo pide:", paso["herramienta"], json.dumps(paso["argumentos"], ensure_ascii=False))
        print("   resultado:", json.dumps(paso["resultado"], ensure_ascii=False))
    print("modelo:", corrida["texto"])
    print()


def principal():
    letras = sys.argv[1:] or list(CORRIDAS)
    for letra in letras:
        if letra not in CORRIDAS:
            sys.exit("Decime una letra: " + ", ".join(CORRIDAS))
        mostrar(letra)


principal()
