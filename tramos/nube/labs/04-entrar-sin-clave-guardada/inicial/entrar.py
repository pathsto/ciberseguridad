#!/usr/bin/env python3
"""Prueba una condición con los diez tokens. No se toca.

    python3 entrar.py condicion-comodin.json
"""
import pathlib
import sys

from condiciones import Aviso, abrir_tokens, fallas, leer_condicion


def main():
    if len(sys.argv) != 2:
        raise Aviso(__doc__.strip())
    lineas = leer_condicion(sys.argv[1])
    if not lineas:
        print("La condición está vacía: no mira nada, y entra cualquiera.")
    entran = 0
    for token in abrir_tokens(pathlib.Path(__file__).resolve().parent / "tokens.json"):
        malas = fallas(lineas, token["datos"])
        entran += not malas
        if malas:
            motivos = ", ".join(f"{dato} ({'no viene' if vino is None else vino})" for _, dato, _, vino in malas)
            print(f"{token['id']}  no entra  por {motivos}")
        else:
            print(f"{token['id']}  entra")
    print(f"Entran {entran} de 10.")


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        main()
    except Aviso as aviso:
        sys.exit(str(aviso))
