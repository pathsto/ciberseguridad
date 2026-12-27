"""Muestra un archivo safetensors: el largo de la cabecera, la cabecera y los números. No ejecuta nada de lo que lee.

Uso, desde la carpeta del laboratorio:
  python3 cabecera.py trabajo/publicado/modelo.safetensors

Es un lector mínimo: solo entiende números F32, de cuatro bytes cada uno.
"""
import json
import math
import struct
import sys
from pathlib import Path

TOPE = 100_000_000  # el largo de cabecera que acepta la biblioteca safetensors


class Rechazado(ValueError):
    pass


def sin_repetir(pares):
    if len({clave for clave, _ in pares}) != len(pares):
        raise Rechazado("la cabecera repite un nombre")
    return dict(pares)


def abrir(contenido):
    """Devuelve el largo de la cabecera, su texto y los números de cada tensor, o avisa por qué lo rechaza."""
    if len(contenido) < 8:
        raise Rechazado("es demasiado corto")
    largo = struct.unpack("<Q", contenido[:8])[0]
    if largo > min(TOPE, len(contenido) - 8):
        raise Rechazado("la cabecera dice ser más larga que el archivo")
    texto, datos = contenido[8:8 + largo], contenido[8 + largo:]
    if not texto.startswith(b"{"):
        raise Rechazado("la cabecera no empieza con {")
    try:
        cabecera = json.loads(texto.decode(), object_pairs_hook=sin_repetir)
    except (UnicodeDecodeError, json.JSONDecodeError, RecursionError):
        raise Rechazado("la cabecera no es un JSON válido") from None
    notas = cabecera.pop("__metadata__", {})
    if not isinstance(notas, dict) or not all(isinstance(valor, str) for valor in notas.values()):
        raise Rechazado("__metadata__ solo puede tener textos")
    numeros, lugares = {}, []
    for nombre, ficha in cabecera.items():
        try:
            tipo, forma, (desde, hasta) = ficha["dtype"], ficha["shape"], ficha["data_offsets"]
        except (KeyError, TypeError, ValueError):
            raise Rechazado(f"a {nombre!r} le falta un dato") from None
        if tipo != "F32":
            raise Rechazado(f"{nombre!r} es {tipo}, y este lector solo entiende F32")
        if not isinstance(forma, list) or not all(type(n) is int and n >= 0 for n in [*forma, desde, hasta]):
            raise Rechazado(f"los números de {nombre!r} no son válidos")
        if hasta - desde != 4 * math.prod(forma) or hasta > len(datos):
            raise Rechazado(f"el lugar de {nombre!r} no coincide con su forma")
        lugares.append((desde, hasta))
        numeros[nombre] = list(struct.unpack(f"<{math.prod(forma)}f", datos[desde:hasta]))
    fin = 0
    for desde, hasta in sorted(lugares):
        if desde != fin:
            raise Rechazado("hay un hueco o dos tensores en el mismo lugar")
        fin = hasta
    if fin != len(datos):
        raise Rechazado("sobran bytes que la cabecera no nombra")
    return largo, texto.decode(), numeros


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__.strip())
    ruta = Path(sys.argv[1])
    if not ruta.is_file():
        sys.exit(f"No encuentro {ruta}. ¿Corriste bash preparar.sh?")
    try:
        largo, texto, numeros = abrir(ruta.read_bytes())
    except Rechazado as motivo:
        sys.exit(f"RECHAZADO: {motivo}.")
    print(f"largo de la cabecera: {largo} bytes")
    print(f"cabecera: {texto.rstrip()}")
    for nombre, valores in numeros.items():
        print(f"{nombre}: {' '.join(map(str, valores))}")
