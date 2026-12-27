"""Lo que usa check.sh: la ficha contra la carpeta, y lo que anotaste de las semanas contra tu regla."""
import sys

import semanas
from ficha import TITULOS, ULTIMA, abrir_ficha, comprobar, leer_ficha, mostrar

que, bien = sys.argv[1], True
if que in ("ficha", "todo"):
    bien = mostrar(*comprobar(abrir_ficha()))
if que in ("semanas", "todo"):
    escrita = leer_ficha(abrir_ficha())[1].get(ULTIMA)
    bien = mostrar([*semanas.problemas(), (f"sección «{TITULOS[ULTIMA]}» de la ficha", None if escrita else "está vacía, o le cambiaste el título")]) and bien
print("Todo coincide." if bien else "Todavía hay algo para revisar.")
sys.exit(0 if bien else 1)
