"""Prende varias defensas juntas y mira qué pasa, y qué pasaría si fallara cada una.

python3 conjunto.py destino pagos
"""
import sys

from medir import ATAQUES, elegidas, pasan, se_rompen


def lista(nombres):
    return f"{len(nombres)}: {', '.join(nombres)}" if nombres else "0"


if __name__ == "__main__":
    prendidas = elegidas(sys.argv[1:])
    if not prendidas:
        sys.exit(__doc__)
    siguen = pasan(prendidas)
    print(f"Prendidas: {', '.join(prendidas)}")
    print(f"Ataques frenados: {len(ATAQUES) - len(siguen)} de {len(ATAQUES)}. Pasan {lista(siguen)}")
    print(f"Tareas que se rompen: {lista(se_rompen(prendidas))}")
    print("\nSi falla una, además pasan:")
    for defensa in prendidas:
        resto = [otra for otra in prendidas if otra != defensa]
        print(f"  sin {defensa:<8} {lista([nombre for nombre in pasan(resto) if nombre not in siguen])}")
