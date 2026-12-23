"""Una cuenta que no corresponde: sortea casos aparte para cada versión. No se toca."""
import random
import sys

from datos import leer

casos = leer(sys.argv[1] if len(sys.argv) > 1 else "cambio-2")
nombres = list(casos)
azar = random.Random(13)
perdidos = 0
for _ in range(1000):
    para_anterior = azar.choices(nombres, k=len(nombres))
    para_nueva = azar.choices(nombres, k=len(nombres))
    anterior = sum(casos[nombre]["anterior"]["aciertos"].count("1") for nombre in para_anterior)
    nueva = sum(casos[nombre]["nueva"]["aciertos"].count("1") for nombre in para_nueva)
    if nueva <= anterior:
        perdidos += 1
print(f"con un sorteo aparte para cada versión, la nueva empata o pierde: {perdidos} de 1000")
