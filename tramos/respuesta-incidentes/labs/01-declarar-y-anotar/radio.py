#!/usr/bin/env python3
"""Prepara la práctica y muestra los textos cuando toca. Uso: python3 radio.py preparar|tabla|momento N|chat N|cerrar"""
import sys

import comun
from comun import CAMPOS, COLUMNAS, MOMENTOS, NIVELES, TRABAJO, Aviso, t


def plantilla_tabla():
    cabeza = t("# Una fila por cada cosa que puede estar afectada. Si un nivel necesita más, agregá alto-2, medio-2...\n"
               "# «se suma» y «corte» llevan personas; «revisar», los minutos como mucho entre dos controles.\n",
               "# One row for each thing that can be affected. If a level needs more, add alto-2, medio-2...\n"
               "# alto = high, medio = medium, bajo = low. “se suma” is who is brought in; “corte”, who can authorise a cut;\n"
               "# “revisar”, the most minutes between two checks.\n")
    return cabeza + "".join(f"\n[{n}]\n{n}-1:\nse suma:\ncorte:\nrevisar:\n" for n in NIVELES)


def plantilla_declaraciones():
    casos = comun.leer_casos()
    cabeza = t("# estado: abierto, cerrado o no es incidente. Las horas, en UTC y así: 2027-06-08T12:10:00Z\n",
               "# estado (status): abierto (open), cerrado (closed) or no es incidente (not an incident). Times in UTC, like this: 2027-06-08T12:10:00Z\n"
               "# se sabe = what is known; desde = since when; nivel = level; fila = row; dirige = who leads;\n"
               "# proximo control = next check; para cerrar = what has to happen to close\n")
    return cabeza + "".join(
        f"\n[caso {c}, momento {m}]\nhora: {casos[c, m][0]}\n" + "".join(f"{campo}:\n" for campo in CAMPOS[1:]) for c, m in MOMENTOS)


def preparar(lengua="es"):
    if lengua not in ("es", "en"):
        raise Aviso("preparar | preparar en")
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre.", "trabajo/ already exists. To start again, rename it."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    preguntas = comun.texto("preguntas").strip().splitlines()
    for nombre, contenido in {
        "tabla.txt": plantilla_tabla(),
        "declaraciones.txt": plantilla_declaraciones(),
        "bitacora.csv": ",".join(COLUMNAS) + "\n",
        "respuestas.txt": t("# En «entradas», los números de la bitácora de donde sale la respuesta. Si no está, respuesta: falta\n",
                            "# respuesta = answer. In “entradas” (entries), the log numbers the answer comes from. If it isn't there, respuesta: falta (missing)\n")
        + "".join(f"\n# {p}\n[{i}]\nrespuesta:\nentradas:\n" for i, p in enumerate(preguntas, 1)),
    }.items():
        (TRABAJO / nombre).write_text(contenido, encoding="utf-8")
    print(t("Listo: trabajo/ tiene tabla.txt, declaraciones.txt, bitacora.csv y respuestas.txt.",
            "Done: trabajo/ has tabla.txt, declaraciones.txt, bitacora.csv and respuestas.txt."))


def exigir_tabla():
    problemas = comun.problemas_tabla(comun.leer_tabla(comun.leer(TRABAJO / "tabla.txt")))
    if problemas:
        raise Aviso(t("Primero completá tu tabla en trabajo/tabla.txt:\n", "First complete your table in trabajo/tabla.txt:\n") + "\n".join(f"  - {p}" for p in problemas))


def tabla():
    exigir_tabla()
    print(comun.texto("tabla-radio").rstrip())


def momento(numero):
    if numero not in ("1", "2", "3"):
        raise Aviso("momento 1 | momento 2 | momento 3")
    numero = int(numero)
    exigir_tabla()
    antes = TRABAJO / "tabla-antes.txt"
    if not antes.exists():
        antes.write_text(comun.leer(TRABAJO / "tabla.txt"), encoding="utf-8")
        print(t("Guardé tu tabla en trabajo/tabla-antes.txt, como estaba antes de ver los casos.\n",
                "I saved your table in trabajo/tabla-antes.txt, as it was before you saw the cases.\n"))
    if numero > 1:
        hechas = comun.leer_declaraciones(comun.leer(TRABAJO / "declaraciones.txt"))
        faltan = [c for c in (1, 2, 3, 4) if not all(hechas.get((c, numero - 1), {}).get(k) for k in ("se sabe", "estado"))]
        if faltan:
            lista = ", ".join(map(str, faltan))
            raise Aviso(t(f"Antes declará el momento {numero - 1}. Falta «se sabe» o «estado» en el caso: {lista}.",
                          f"First declare moment {numero - 1}. “se sabe” or “estado” is missing in case: {lista}."))
    for (c, m), (cuando, cuerpo) in sorted(comun.leer_casos().items()):
        if m == numero:
            print(f"[caso {c}, momento {m}] {cuando}\n{cuerpo}\n")


def chat(numero):
    if numero not in ("1", "2", "3"):
        raise Aviso("chat 1 | chat 2 | chat 3")
    desde = (int(numero) - 1) * 10
    print(t("Jueves 10 de junio de 2027. Horas de la radio: UTC−3.", "Thursday 10 June 2027. Radio time: UTC−3."))
    print("\n".join(comun.texto("chat").splitlines()[desde:desde + 10]))


def cerrar():
    if not comun.leer_bitacora(comun.leer(TRABAJO / "bitacora.csv")):
        raise Aviso(t("Tu bitácora todavía está vacía.", "Your log is still empty."))
    print(t("Cerrá el chat. Contestá solo con trabajo/bitacora.csv, en trabajo/respuestas.txt.\nTodas las horas, en UTC.\n",
            "Close the chat. Answer only from trabajo/bitacora.csv, in trabajo/respuestas.txt.\nAll times in UTC.\n"))
    print(comun.texto("preguntas").rstrip())


ORDENES = {"preparar": (preparar, 0, 1), "tabla": (tabla, 0, 0), "momento": (momento, 1, 1), "chat": (chat, 1, 1), "cerrar": (cerrar, 0, 0)}

if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    funcion, minimo, maximo = ORDENES.get(sys.argv[1] if len(sys.argv) > 1 else "", (None, 0, 0))
    datos = sys.argv[2:]
    if not funcion or not minimo <= len(datos) <= maximo:
        sys.exit("python3 radio.py preparar | tabla | momento 1 | chat 1 | cerrar")
    try:
        funcion(*datos)
    except Aviso as aviso:
        sys.exit(str(aviso))
