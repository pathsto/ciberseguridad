"""Muestra una tanda y guarda tus respuestas. Uso: python3 decidir.py primera   o   python3 decidir.py segunda"""
import json
import pathlib
import sys

import mostrar
from casos import TANDAS

SI, NO = ("s", "si", "sí", "y", "yes"), ("n", "no")


def preguntar():
    while True:
        dicho = input("¿Lo aprobás? (s/n): ").strip().lower()
        if dicho in SI + NO:
            return dicho in SI
        print("Contestá s o n.")


def main(tanda):
    archivo = pathlib.Path(f"decisiones-{tanda}.json")
    decisiones = json.loads(archivo.read_text(encoding="utf-8")) if archivo.exists() else {}
    for numero, caso in enumerate(TANDAS[tanda], 1):
        if caso in decisiones:
            continue
        print(f"\n--- {caso} ({numero} de {len(TANDAS[tanda])})\n{mostrar.pantalla(tanda, caso)}\n")
        try:
            decisiones[caso] = preguntar()
        except (EOFError, KeyboardInterrupt):
            sys.exit("\nCortaste acá. Lo contestado quedó guardado: corré lo mismo para seguir.")
        archivo.write_text(json.dumps(decisiones, indent=1), encoding="utf-8")
    print(f"\nTus doce respuestas están en {archivo}. Para ver cuáles eran engaños: python3 contar.py {tanda}")


if __name__ == "__main__":
    main(mostrar.cual_tanda(sys.argv))
