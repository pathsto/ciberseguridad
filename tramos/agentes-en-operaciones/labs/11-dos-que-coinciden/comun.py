"""Lo que la clase da hecho: leer los casos. No hace falta cambiarlo."""
import csv
import sys
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
REVISORES = ("r1", "r2", "r3", "r4", "registros", "regla")
RESUMEN = ("cuenta", "hora", "fallidos", "equipo", "lugar")  # lo que trae el resumen
REGISTRO = RESUMEN + ("reenvio",)  # lo que traen los registros originales

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def leer_casos():
    """Los 400 casos, cada uno como un diccionario."""
    try:
        with open(CARPETA / "casos.csv", encoding="utf-8", newline="") as archivo:
            return list(csv.DictReader(archivo))
    except OSError as error:
        sys.exit(f"No puedo leer / I can't read casos.csv: {error.strerror}")


def cargar_cuentas(en):
    """Tus tres funciones. Un error de escritura se avisa acá, como una sangría de más."""
    try:
        from cuentas import de_mas, dejan_pasar, por_separado
        return dejan_pasar, de_mas, por_separado
    except Exception as error:
        sys.exit(f"cuentas.py: {'cannot be loaded' if en else 'no se puede cargar'}: {type(error).__name__}: {error}")
