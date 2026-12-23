"""Muestra los registros guardados. Solo lee archivos: no abre conexiones ni mira la red.

  python3 registros.py mostrar ARCHIVO.csv
  python3 registros.py buscar CARPETA TEXTO
"""
import csv
import re
import sys
from pathlib import Path

ORDEN = ("flujos.csv", "dns.csv", "tls.csv", "proxy.csv", "equipo.csv")


def leer(archivo):
    with open(archivo, encoding="utf-8", newline="") as abierto:
        return list(csv.DictReader(abierto))


def tabla(filas):
    """Una columna por campo, alineada. La fecha se saca para que entre: está en el archivo."""
    campos = list(filas[0])
    renglones = [campos] + [[(f[c] or "-").replace("2026-11-18T", "") for c in campos] for f in filas]
    anchos = [max(len(r[i]) for r in renglones) for i in range(len(campos))]
    return "\n".join("  ".join(v.ljust(a) for v, a in zip(r, anchos)).rstrip() for r in renglones)


def buscar(carpeta, texto):
    """Los renglones que tienen ese texto en algún campo, archivo por archivo."""
    partes = []
    for nombre in ORDEN:
        archivo = Path(carpeta) / nombre
        if not archivo.exists():
            continue
        # Se compara con partes enteras: 10.12.1.9 no tiene que traer 10.12.1.90.
        filas = [f for f in leer(archivo) if any(texto in [v, *re.split(r"[ =:]", v)] for v in f.values())]
        partes.append(f"== {nombre}\n" + (tabla(filas) if filas else "(ningún renglón)"))
    return "\n".join(partes)


if __name__ == "__main__":
    try:
        if len(sys.argv) == 3 and sys.argv[1] == "mostrar":
            print(tabla(leer(sys.argv[2])))
        elif len(sys.argv) == 4 and sys.argv[1] == "buscar":
            if not Path(sys.argv[2]).is_dir():
                sys.exit(f"No encuentro la carpeta {sys.argv[2]}.")
            print(buscar(sys.argv[2], sys.argv[3]))
        else:
            sys.exit(__doc__)
    except OSError as error:
        sys.exit(f"No puedo abrir {error.filename}. ¿Estás en la carpeta del laboratorio?")
