"""Pasa tus reglas por un plan o por todos los de una carpeta. Uso: python3 revisar.py RUTA"""
import pathlib
import sys

import reglas
from leer import PASA, abrir, acciones

MIRADOS = ("nube_deposito", "nube_regla_entrada", "nube_politica", "nube_base")


def contestar(cambio, excepciones):
    """Lo que contesta cada regla sobre un cambio."""
    return {
        "almacenamiento": reglas.almacenamiento(cambio, excepciones),
        "puerto": reglas.puerto(cambio),
        "comodin": reglas.comodin(cambio),
        "borrado": reglas.borrado(cambio),
    }


def revisar(plan, excepciones):
    """Devuelve la decisión y los renglones que la explican."""
    resultados, renglones = [], []
    for cambio in plan["resource_changes"]:
        dichos = contestar(cambio, excepciones)
        resultados += dichos.values()
        notas = [f"{regla}: {dicho or 'sin completar'}" for regla, dicho in dichos.items() if dicho != PASA]
        if cambio["type"] not in MIRADOS:
            notas.append("ninguna regla mira este tipo")
        renglones.append(f"  {', '.join(acciones(cambio)):<15} {cambio['address']:<34} {'; '.join(notas)}".rstrip())
    return reglas.decidir(resultados) or "sin completar", renglones


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 revisar.py RUTA")
    ruta = pathlib.Path(sys.argv[1])
    archivos = sorted(ruta.glob("*.json")) if ruta.is_dir() else [ruta]
    if not archivos:
        sys.exit(f"No hay archivos .json en {ruta}")
    excepciones = abrir(pathlib.Path(__file__).resolve().parent / "excepciones.json")
    for archivo in archivos:
        try:
            plan = abrir(archivo)
        except (OSError, ValueError) as error:
            sys.exit(f"No se puede leer {archivo}: {error}")
        decision, renglones = revisar(plan, excepciones)
        print(f"{archivo.stem}: {decision}", *renglones, sep="\n")


if __name__ == "__main__":
    main()
