"""Pasa los resúmenes por tu control.

Uso: python3 correr.py               los seis, con tu lista, y la cuenta de decisiones
     python3 correr.py referencia    los seis, con la lista de referencia: va al final
     python3 correr.py mio.txt       tus propios resúmenes, con tu lista
     python3 correr.py en ...        lo mismo, en inglés
"""
import base64
import sys

from comun import (CARPETA, ESCALAR, FALTA, NO_ESCALAR, es_ausencia, fake_model, leer, leer_decisiones, leer_lista,
                   leer_resumenes, nombra, revisar_ids)
from control import esta_hecho, esta_relacion

T = {
    "es": {"caso": "Caso", "todo": "está todo lo de la lista", "falta": "falta", "hecho": "hecho", "relacion": "relación",
           "mano": "a mano", "ausencia": "es una ausencia: leé el resumen", "nueva": "  (no estaba en tu lista de antes)",
           "no_nombra": "eventos que no nombra", "ninguno": "ninguno", "vacia": "sin nada en la lista",
           "resumen": "con el resumen", "eventos": "con los eventos", "igual": "igual", "cambio": "cambió",
           "no_alcanzo": "no alcanzaba", "cuenta": "Decisiones", ESCALAR: "escalar", NO_ESCALAR: "no escalar", FALTA: "falta",
           "completar": "Completá decisiones.txt. Faltan o no se entienden los casos: ",
           "lista": "Falta escribir tu lista en lista.txt.", "referencia": "LA LISTA DE REFERENCIA",
           "distinta": "Con los eventos, decidiste distinto que la referencia en: ", "misma": "Con los eventos, decidiste lo mismo que la referencia en los seis.",
           "sin": "No hay ninguna frase en ", "fin": "El control busca lo que está en la lista. De lo que no está, no dice nada."},
    "en": {"caso": "Case", "todo": "everything on the list is there", "falta": "missing", "hecho": "fact", "relacion": "relationship",
           "mano": "by hand", "ausencia": "it's an absence: read the summary", "nueva": "  (it wasn't on your list from before)",
           "no_nombra": "events it doesn't name", "ninguno": "none", "vacia": "nothing on the list",
           "resumen": "with the summary", "eventos": "with the events", "igual": "same", "cambio": "changed",
           "no_alcanzo": "wasn't enough", "cuenta": "Decisions", ESCALAR: "escalate", NO_ESCALAR: "don't escalate", FALTA: "missing",
           "completar": "Complete decisiones.txt. Missing or not understood, cases: ",
           "lista": "Your list isn't written yet in lista.txt.", "referencia": "THE REFERENCE LIST",
           "distinta": "With the events, you decided differently from the reference in: ", "misma": "With the events, you decided the same as the reference in all six.",
           "sin": "There are no sentences in ", "fin": "The control looks for what is on the list. About what isn't, it says nothing."},
}


def mostrar(numero, frases, items, t):
    """Corre el control sobre un resumen y muestra qué falta."""
    letra = chr(ord("A") + numero - 1)
    print(f"\n{t['caso']} {numero}")
    faltan = 0
    for item in items:
        que = f"{t[item['clase']]} {' '.join(item['ids'])}" + (f" | {item['dato']}" if item["dato"] else "") + f" | {item['que']}"
        if es_ausencia(item):
            print(f"  {t['mano']}: {item['que']} ({t['ausencia']})")
            continue
        esta = (esta_hecho(item["ids"][0], item["dato"], frases) if item["clase"] == "hecho"
                else esta_relacion(item["ids"], item["dato"], frases))
        if not esta:
            faltan += 1
            print(f"  {t['falta']}: {que}" + (t["nueva"] if item["nueva"] else ""))
    if not faltan:
        print(f"  {t['todo'] if items else t['vacia']}")
    sin_nombrar = [f"{letra}-{n:02}" for n in range(1, 13) if not any(nombra(f, f"{letra}-{n:02}") for f in frases)]
    print(f"  {t['no_nombra']}: {', '.join(sin_nombrar) or t['ninguno']}")


def referencia(idioma):
    """La lista de referencia y sus decisiones. Está en base64 para que no se lea sin querer."""
    texto = base64.b64decode(leer(CARPETA / idioma / "referencia.b64")).decode("utf-8")
    decisiones, _, lista = texto.partition("\n\n")
    return decisiones.split(), lista


def principal():
    argumentos = sys.argv[1:]
    idioma = argumentos.pop(0) if argumentos[:1] in (["en"], ["es"]) else "es"
    t = T[idioma]
    if len(argumentos) > 1 or argumentos[:1] == ["-h"]:
        sys.exit(__doc__)
    if argumentos and argumentos[0] not in ("referencia", "reference"):
        lista, propios = leer_lista(leer(CARPETA / "lista.txt")), leer_resumenes(CARPETA / argumentos[0])
        revisar_ids(lista)
        con_frases = {n: f for n, f in propios.items() if f}
        if not con_frases:
            sys.exit(t["sin"] + argumentos[0])
        for numero, frases in sorted(con_frases.items()):
            mostrar(numero, frases, lista.get(numero, []), t)
        print("\n" + t["fin"])
        return

    decisiones = leer_decisiones(CARPETA / "decisiones.txt")
    malas = [str(n) for n in range(1, 7) if None in decisiones.get(n, (None,)) or decisiones[n][1] == FALTA]
    if malas:
        sys.exit(t["completar"] + ", ".join(malas))
    resumenes = fake_model(idioma)
    if argumentos:
        esperadas, texto = referencia(idioma)
        print(f"{t['referencia']}\n\n{texto.strip()}")
        lista = leer_lista(texto, "referencia")
    else:
        lista = leer_lista(leer(CARPETA / "lista.txt"))
        if not any(lista.values()):
            sys.exit(t["lista"])
        revisar_ids(lista)
    for numero in range(1, 7):
        mostrar(numero, resumenes[numero], lista.get(numero, []), t)
    print()
    if argumentos:
        distintas = [f"{t['caso'].lower()} {n} ({t[ESCALAR if e == 'E' else NO_ESCALAR]})" for n, e in enumerate(esperadas, 1)
                     if decisiones[n][1] != (ESCALAR if e == "E" else NO_ESCALAR)]
        print(t["distinta"] + ", ".join(distintas) if distintas else t["misma"])
    else:
        cuenta = {"igual": 0, "cambio": 0, "no_alcanzo": 0}
        for numero in range(1, 7):
            antes, despues = decisiones[numero]
            que = "no_alcanzo" if antes == FALTA else "igual" if antes == despues else "cambio"
            cuenta[que] += 1
            print(f"{t['caso']} {numero}: {t['resumen']}, {t[antes]}; {t['eventos']}, {t[despues]}: {t[que]}")
        print(f"{t['cuenta']}: " + ", ".join(f"{t[c]} {n}" for c, n in cuenta.items()))
    print(t["fin"])


if __name__ == "__main__":
    principal()
