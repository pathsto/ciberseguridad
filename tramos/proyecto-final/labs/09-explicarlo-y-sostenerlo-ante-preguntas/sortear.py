"""Sortea ocho de las veinte preguntas y las muestra de a una, para la defensa sin agente.

Uso, desde la carpeta de tu proyecto:  python3 sortear.py etapa-9 [--numero N] [--idioma en]

La primera vez elige las ocho y las anota en etapa-9/sorteo.json. Después muestra la que sigue,
cuando la anterior ya tiene algo en la columna «respuesta» de etapa-9/defensa.csv.
"""
import argparse
import json
import random
import re
import sys
from pathlib import Path

import tablas

LAB = Path(__file__).resolve().parent
CUANTAS = 8
# El nombre de cada grupo de preguntas.md, en el orden en que aparece.
TIPOS = {"es": ("decisión fuerte", "supuesto", "evidencia"),
         "en": ("strongest decision", "assumption", "evidence")}


def preguntas(idioma="es"):
    """{número: (tipo, texto)}, como están en preguntas.md."""
    texto = (LAB / ("preguntas.en.md" if idioma == "en" else "preguntas.md")).read_text("utf-8")
    grupos = re.split(r"(?m)^## .*$", texto)[1:]
    return {int(n): (tipo, pregunta.strip()) for tipo, grupo in zip(TIPOS[idioma], grupos)
            for n, pregunta in re.findall(r"(?m)^(\d+)\. (.+)$", grupo)}


def elegir(numero):
    """Ocho números distintos: uno que ataca la decisión, uno que cambia un supuesto y seis más."""
    azar, todas = random.Random(numero), preguntas()
    fuerte, supuesto = (azar.choice([n for n, (tipo, _) in todas.items() if tipo == cual])
                        for cual in TIPOS["es"][:2])
    resto = azar.sample([n for n in todas if n not in (fuerte, supuesto)], CUANTAS - 2)
    elegidas = [fuerte, supuesto, *resto]
    azar.shuffle(elegidas)
    return elegidas


def main(args):
    pedido = argparse.ArgumentParser(description="Sortea las preguntas de la defensa.")
    pedido.add_argument("entrega", help="tu carpeta etapa-9")
    pedido.add_argument("--numero", type=int, help="el mismo número da las mismas ocho")
    pedido.add_argument("--idioma", choices=("es", "en"), default="es")
    datos = pedido.parse_args(args)
    entrega = Path(datos.entrega)
    if not (entrega / "defensa.csv").is_file():
        sys.exit(f"No está {datos.entrega}/defensa.csv. ¿Corrés esto desde la carpeta de tu "
                 "proyecto y ya copiaste las plantillas?")
    archivo = entrega / "sorteo.json"
    if archivo.is_file():
        sorteo = json.loads(archivo.read_text("utf-8"))
        if datos.numero not in (None, sorteo["numero"]):
            sys.exit(f"Ya sorteaste con el número {sorteo['numero']}. Para empezar otra defensa, "
                     f"borrá {datos.entrega}/sorteo.json y vaciá defensa.csv.")
    else:
        numero = datos.numero if datos.numero is not None else random.SystemRandom().randrange(10000)
        sorteo = {"numero": numero, "preguntas": elegir(numero)}
        archivo.write_text(json.dumps(sorteo) + "\n", "utf-8")
        print(f"Sorteo {numero}.")
    respuestas = {fila["n"].rstrip("."): fila["respuesta"]
                  for _, fila in tablas.leer_tabla(entrega / "defensa.csv", tablas.DEFENSA)[0]}
    siguiente = next((i for i in range(1, CUANTAS + 1) if not respuestas.get(str(i))), None)
    if siguiente is None:
        print("Las ocho tienen respuesta. Ahora sí: abrí tu proyecto y buscá la evidencia.")
        return
    cual = sorteo["preguntas"][siguiente - 1]
    tipo, texto = preguntas(datos.idioma)[cual]
    print(f"Pregunta {siguiente} de {CUANTAS} (la {cual} de la lista). Tipo: {tipo}\n\n{texto}\n\n"
          f"Contestá sin mirar y anotala en la fila {siguiente} de defensa.csv.")


if __name__ == "__main__":
    main(sys.argv[1:])
