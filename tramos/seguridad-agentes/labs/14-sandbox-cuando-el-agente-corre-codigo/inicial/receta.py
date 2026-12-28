"""Lee un encierro: un archivo con una opción por renglón y, después de #, el motivo."""
import shlex
from pathlib import Path


class Mal(Exception):
    pass


def renglones(texto):
    """Devuelve [(partes, motivo)] de los renglones que no están vacíos."""
    salida = []
    for numero, renglon in enumerate(texto.splitlines(), 1):
        opcion, _, motivo = renglon.partition("#")
        if not opcion.strip():
            continue
        if opcion.rstrip().endswith("\\"):
            raise Mal(f"renglón {numero}: sacá la barra del final; acá no hace falta")
        try:
            partes = shlex.split(opcion)
        except ValueError:
            raise Mal(f"renglón {numero}: falta cerrar una comilla")
        salida.append((partes, motivo.strip()))
    return salida


def leer(archivo):
    return renglones(Path(archivo).read_text(encoding="utf-8-sig"))


def comando(lista, casa):
    """Junta los renglones en un solo comando y pone la carpeta donde dice $CASA."""
    partes = [parte for renglon, _ in lista for parte in renglon]
    return [p.replace("${CASA}", str(casa)).replace("$CASA", str(casa)) for p in partes]
