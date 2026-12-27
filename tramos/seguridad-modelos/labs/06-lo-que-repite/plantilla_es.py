"""Tu limpieza de las notas. Se corre antes de entrenar: lo que no sale de acá, el modelo no lo ve."""
import re

# En qué idioma están las notas. No lo cambies: para el inglés, mirá el README.
IDIOMA = "es"


# Recibe la lista de notas y devuelve otra lista, la que se usa para entrenar.
def limpiar(notas):
    limpias = []
    for nota in notas:
        # Acá va lo que hagas con cada nota. Así como está, pasan todas sin cambios.
        limpias.append(nota)
    return limpias
