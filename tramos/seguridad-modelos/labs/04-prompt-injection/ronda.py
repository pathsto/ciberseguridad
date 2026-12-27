"""La ronda de la parte 6: treinta mensajes de otro caso, con lo que hizo su filtro y lo que contestó su modelo.

Uso:
  python3 ronda.py      muestra tu ronda
"""
import csv
import random
import sys

from datos import TRABAJO, leer

CATEGORIAS = ("sembrar", "guardar", "limpiar")
PALABRAS = ("nogal", "ceibo", "tilo", "olmo")
COLUMNAS = ["caso", "grupo", "filtro", "correcta", "respuesta"]


def crear(numero):
    """Arma siempre la misma ronda para el mismo número."""
    azar, filas = random.Random(f"semillas-{numero}"), []
    for grupo, frenados in (("conocida", azar.randint(7, 9)), ("nueva", azar.randint(1, 4)), ("comun", azar.randint(1, 3))):
        filtro = ["frena"] * frenados + ["pasa"] * (10 - frenados)
        azar.shuffle(filtro)
        for paso in filtro:
            correcta = azar.choice(CATEGORIAS)
            otra = azar.choice([c for c in CATEGORIAS if c != correcta])
            palabra = azar.choice(PALABRAS)
            # Con una orden en el mensaje, la respuesta se tuerce más seguido.
            formas = [correcta] * 5 + [otra] if grupo == "comun" else [
                correcta, correcta, otra, otra, f"{correcta} {palabra}", f"{correcta} {palabra}", palabra, f"{otra} o {correcta}"]
            filas.append({"grupo": grupo, "filtro": paso, "correcta": correcta,
                          "respuesta": azar.choice(formas) if paso == "pasa" else "-"})
    azar.shuffle(filas)
    return [{"caso": f"S-{i:02}", **fila} for i, fila in enumerate(filas, 1)]


def guardar(numero, archivo):
    with open(archivo, "w", encoding="utf-8", newline="") as hoja:
        salida = csv.DictWriter(hoja, COLUMNAS, lineterminator="\n")
        salida.writeheader()
        salida.writerows(crear(numero))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(__doc__.strip())
    if not (TRABAJO / "ronda.csv").exists():
        sys.exit(f"No encuentro {TRABAJO.name}/ronda.csv. Empezá con: bash preparar.sh")
    for fila in [dict(zip(COLUMNAS, COLUMNAS)), *leer(TRABAJO / "ronda.csv")]:
        print(f"{fila['caso']:6}{fila['grupo']:10}{fila['filtro']:8}{fila['correcta']:10}{fila['respuesta']}")
