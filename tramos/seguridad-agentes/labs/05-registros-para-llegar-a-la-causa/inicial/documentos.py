"""Muestra lo que hoy dice un documento y su huella. Uso: python3 documentos.py P-7 M-14 ..."""
import sys

from administracion import DOCUMENTOS
from huella import huella

if __name__ == "__main__":
    if len(sys.argv) < 2 or not set(sys.argv[1:]) <= set(DOCUMENTOS):
        sys.exit("Uso: python3 documentos.py NOMBRE ...  Hay: " + ", ".join(DOCUMENTOS))
    for nombre in sys.argv[1:]:
        documento = DOCUMENTOS[nombre]
        print(f"{nombre}, de {documento['de']}. Huella de hoy: {huella(documento['texto'])}\n   {documento['texto']}")
