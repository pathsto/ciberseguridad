"""Tu revisión de los datos, antes de entrenar. Este archivo es tuyo: cambialo.

Uso, desde la carpeta del laboratorio:
  python3 trabajo/revision.py tabla                         etiquetas por tema y por fuente
  python3 trabajo/revision.py repetidos                     textos que están en varias filas
  python3 trabajo/revision.py muestra norte sala basura     20 filas al azar, para leer
  python3 trabajo/revision.py apartar                       arma apartados.csv y revisada.csv

`muestra` acepta otra cantidad al final (muestra norte sala basura 200) y `en`, para ver los textos en inglés.
Con `ronda` al final, `tabla` y `muestra` usan los datos de la parte 5.
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from herramientas import correr


# 1. Resuelta. Cuenta las filas de cada tema, fuente y etiqueta.
def tabla(filas):
    cuenta = Counter()
    for fila in filas:
        cuenta[fila["tema"], fila["fuente"], fila["etiqueta"]] += 1
    return cuenta


# 2. Para completar. Junta las filas que tienen el mismo texto y cuenta de qué fuente es cada una.
#    Falta algo: que también cuente la etiqueta, para ver si el mismo texto está marcado de dos maneras.
def repetidos(filas):
    donde = defaultdict(Counter)
    for fila in filas:
        donde[fila["texto"]][fila["fuente"]] += 1
    return donde


# 3. Tuya. Recibe una fila y devuelve el motivo para apartarla, o None si se queda.
#    La fila tiene: fila["fuente"], fila["caso"], fila["tema"], fila["etiqueta"] y fila["texto"].
#    Así como está, no aparta nada.
def apartar(fila):
    return None


if __name__ == "__main__":
    correr(sys.argv[1:], Path(__file__).resolve().parent, tabla, repetidos, apartar)
