"""Hace un duplicado de una quincena al que le faltan unas horas de una fuente.

Uso: python3 hueco.py quincena --fuente web --desde 2026-11-12T14 --horas 5 --destino sin-web
La quincena original no cambia.
"""
import argparse
import re
import shutil
import sys
from datetime import datetime, timedelta
from pathlib import Path

from apoyo import ARCHIVOS, FORMA


def borrar(origen, destino, fuente, desde, horas):
    """Devuelve cuántos renglones sacó."""
    origen, destino = Path(origen), Path(destino)
    if not (origen / "registros" / ARCHIVOS[fuente]).is_file():
        raise ValueError(f"{origen} no tiene registros/{ARCHIVOS[fuente]}")
    if destino.exists():
        raise ValueError(f"{destino} ya existe y no la toqué. Elegí otro nombre")
    shutil.copytree(origen, destino)
    archivo, hasta = destino / "registros" / ARCHIVOS[fuente], desde + timedelta(hours=horas)
    quedan, sacados = [], 0
    for renglon in archivo.read_text("utf-8").splitlines(True):
        momento = re.search(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", renglon)
        try:
            adentro = momento and desde <= datetime.strptime(momento[0], FORMA) < hasta
        except ValueError:
            adentro = False
        if adentro:
            sacados += 1
        else:
            quedan.append(renglon)
    archivo.write_text("".join(quedan), "utf-8", newline="\n")
    return sacados


def main():
    pedido = argparse.ArgumentParser(description="Saca unas horas de una fuente.")
    pedido.add_argument("quincena")
    pedido.add_argument("--fuente", required=True, choices=list(ARCHIVOS))
    pedido.add_argument("--desde", required=True, help="la primera hora: 2026-11-12T14")
    pedido.add_argument("--horas", type=int, default=5)
    pedido.add_argument("--destino", required=True, help="la carpeta nueva")
    datos = pedido.parse_args()
    try:
        desde = datetime.strptime(datos.desde, "%Y-%m-%dT%H")
    except ValueError:
        sys.exit("La hora va así: 2026-11-12T14")
    try:
        sacados = borrar(datos.quincena, datos.destino, datos.fuente, desde, datos.horas)
    except ValueError as error:
        sys.exit(str(error))
    print(f"En {datos.destino} faltan {datos.horas} horas de {datos.fuente} desde {datos.desde}: "
          f"saqué {sacados} renglones.")


if __name__ == "__main__":
    main()
