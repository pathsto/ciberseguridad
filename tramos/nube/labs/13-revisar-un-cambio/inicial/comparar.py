"""Compara lo que dice el estado con lo que hay, recurso por recurso. Uso: python3 comparar.py ESTADO REAL"""
import sys

from leer import abrir


def main():
    if len(sys.argv) != 3:
        sys.exit("Uso: python3 comparar.py estado.json real.json")
    try:
        anotados = abrir(sys.argv[1])["values"]["root_module"]["resources"]
        reales = {uno["id"]: uno["values"] for uno in abrir(sys.argv[2])["recursos"]}
    except (OSError, ValueError) as error:
        sys.exit(f"No se puede leer: {error}")
    distintos = 0
    for uno in anotados:
        hay = reales.pop(uno["values"]["id"], None)
        if hay is None:
            print(f"{uno['address']}: está en el estado y no existe")
            distintos += 1
            continue
        for campo, dice in uno["values"].items():
            if campo != "id" and campo not in hay:
                print(f"{uno['address']}, {campo}: el proveedor no lo muestra, no se compara")
            elif campo != "id" and hay[campo] != dice:
                print(f"{uno['address']}, {campo}: el estado dice {dice} y hay {hay[campo]}")
                distintos += 1
    for sobra in reales:
        print(f"{sobra}: existe y no está en el estado")
        distintos += 1
    print(f"Diferencias: {distintos}")


if __name__ == "__main__":
    main()
