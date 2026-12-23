"""Mueve gubias de una sede a otra.

Uso: python3 trabajo/mover.py DESDE HACIA CUANTAS [--cortar]
Con --cortar, el programa se cierra de golpe entre los dos cambios.
"""
import os
import sqlite3
import sys

desde = sys.argv[1]
hacia = sys.argv[2]
cuantas = int(sys.argv[3])
cortar = "--cortar" in sys.argv

# La base está en la misma carpeta que este programa.
# isolation_level=None: Python no abre transacciones por su cuenta.
carpeta = os.path.dirname(os.path.abspath(__file__))
con = sqlite3.connect(os.path.join(carpeta, "gubias.db"), isolation_level=None)


def cambiar(sede, cantidad):
    """Suma cantidad a las gubias de una sede. Devuelve si cambió una fila."""
    try:
        resultado = con.execute(
            "UPDATE sedes SET gubias = gubias + ? WHERE sede = ?", (cantidad, sede)
        )
    except sqlite3.IntegrityError as error:
        print("La base rechazó el cambio en " + sede + ":", error)
        return False
    if resultado.rowcount != 1:
        print("No hay ninguna fila para la sede " + sede)
        return False
    return True


cambiar(desde, -cuantas)
if cortar:
    print("Corte entre los dos cambios.", flush=True)
    os._exit(9)
cambiar(hacia, cuantas)
print("Traslado terminado.")
