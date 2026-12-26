"""Calcula el SHA-256 de cada archivo de una carpeta, o lo compara con uno que guardaste.

Uso: python3 huellas.py CARPETA                          escribe una huella por archivo
     python3 huellas.py CARPETA --comparar huellas.txt   dice qué cambió, falta o sobra
La forma es la de sha256sum: la huella, dos espacios y la ruta.
"""
import hashlib
import sys
from pathlib import Path


def calcular(carpeta):
    """{ruta: huella}, sin lo que Python arma solo."""
    carpeta = Path(carpeta)
    return {a.relative_to(carpeta).as_posix(): hashlib.sha256(a.read_bytes()).hexdigest()
            for a in sorted(carpeta.rglob("*")) if a.is_file() and "__pycache__" not in a.parts}


def leer(archivo):
    """{ruta: huella}. Sirve también para lo que escribe sha256sum, con ./ o con *."""
    datos = Path(archivo).read_bytes()
    forma = "utf-16" if datos[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    huellas = {}
    for renglon in datos.decode(forma).splitlines():
        huella, _, ruta = renglon.strip().partition(" ")
        if len(huella) == 64 and ruta.strip():
            huellas[ruta.strip().lstrip("*").replace("\\", "/").removeprefix("./")] = huella.lower()
    return huellas


def comparar(guardadas, actuales):
    """Una frase por cada diferencia."""
    return ([f"cambió  {r}" for r in guardadas if r in actuales and actuales[r] != guardadas[r]]
            + [f"falta   {r}" for r in guardadas if r not in actuales]
            + [f"sobra   {r}" for r in actuales if r not in guardadas])


def main(args):
    if len(args) not in (1, 3) or args[1:2] not in ([], ["--comparar"]) \
            or not Path(args[0]).is_dir():
        sys.exit(__doc__)
    actuales = calcular(args[0])
    if len(args) == 1:
        for ruta, huella in actuales.items():
            print(f"{huella}  {ruta}")
        return
    try:
        guardadas = leer(args[2])
    except OSError as error:
        sys.exit(f"No pude leer {args[2]}: {error}")
    if not guardadas:
        sys.exit(f"{args[2]} no tiene ninguna huella.")
    diferencias = comparar(guardadas, actuales)
    print(*diferencias, sep="\n", end="\n" if diferencias else "")
    print(f"NO COINCIDE: {len(diferencias)} diferencias." if diferencias else
          f"Coinciden los {len(actuales)} archivos.")
    sys.exit(1 if diferencias else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
