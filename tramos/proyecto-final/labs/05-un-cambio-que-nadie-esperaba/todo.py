"""Corre TODO lo que tu proyecto sabe probar y lo resume: el uso normal, las pruebas de la etapa 3,
los guiones de la etapa 4 y las pruebas de la etapa 5, si ya escribiste alguna.

Uso, desde la carpeta de tu proyecto:  python3 todo.py percha
     otra copia con las mismas pruebas:  python3 todo.py ensayo

Trabaja sobre duplicados: la copia no cambia. Termina con 1 si algo falló.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import apoyo


def corridas(copia, proyecto):
    """(nombre, [(prueba, "" o qué pasó)]) de cada grupo, a medida que termina."""
    grupos = [("uso normal", apoyo.uso_normal, ()),
              ("etapa 3", apoyo.pruebas_de_la_3, (proyecto / "etapa-3",)),
              ("etapa 4", apoyo.guiones_de_la_4, (proyecto / "etapa-4",))]
    if any((proyecto / "etapa-5").glob("pruebas*.py")):
        grupos.append(("etapa 5", apoyo.pruebas_de_la_5, (proyecto / "etapa-5",)))
    # Van a la vez: cada uno trabaja en su duplicado y abre su web en otro puerto.
    with ThreadPoolExecutor(len(grupos)) as hilos:
        hechos = [(nombre, hilos.submit(funcion, copia, *donde))
                  for nombre, funcion, donde in grupos]
        for nombre, hecho in hechos:
            yield nombre, hecho.result()


def mostrar(copia, proyecto):
    """Escribe cada resultado y el resumen. Devuelve {grupo: [(prueba, qué pasó)]}."""
    hubo = {}
    for grupo, pruebas in corridas(copia, proyecto):
        hubo[grupo] = pruebas
        print(f"== {grupo}")
        for nombre, falla in pruebas:
            print(f"FALLA {nombre}: {falla}" if falla else f"bien  {nombre}")
        if not pruebas:
            print("      todavía no hay ninguna")
        print(flush=True)
    print("== resumen")
    for grupo, pruebas in hubo.items():
        print(f"{grupo}: {sum(not f for _, f in pruebas)} de {len(pruebas)}")
    return hubo


def main(args):
    if len(args) != 1:
        sys.exit(__doc__)
    copia, proyecto = apoyo.es_copia(args[0]), Path.cwd()
    for carpeta in ("etapa-3", "etapa-4"):
        if not (proyecto / carpeta).is_dir():
            raise apoyo.Problema(f"no está {carpeta}. Corré esto desde la carpeta de tu proyecto")
    hubo = mostrar(copia, proyecto)
    sys.exit(1 if any(falla for pruebas in hubo.values() for _, falla in pruebas) else 0)


if __name__ == "__main__":
    with apoyo.explicar():
        main(sys.argv[1:])
