#!/usr/bin/env python3
"""Arma una nube inventada, compara tus diez respuestas y muestra la lista de cambios.

    python3 nube.py armar [practica|ensayo|evaluacion] [en] [--numero N]
    python3 nube.py pedidos CASO        compara pedidos.csv con el evaluador, sobre la nube como te llegó
    python3 nube.py respuesta CASO      la lista de cambios: abrila después de corregir
"""
import base64
import csv
import io
import json
import random
import re
import shutil
import sys
import tempfile
import zlib
from pathlib import Path

import caso as armador
from piezas import (AQUI, NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO, TRABAJO, Aviso, Caso, NoPude, decidir,
                    elegir_lengua, lineas_que_deciden, mostrar, simple, t)

COLUMNAS = [["pedido", "quien", "accion", "recurso", "etiqueta", "previsto", "linea", "explicacion"],
            ["request", "who", "action", "resource", "tag", "predicted", "line", "explanation"]]
FORMAS = [
    (NO_SE, r"no (lo )?(se )?pued[eo] evaluar(lo|se)?|can('t|not| not) (be )?evaluated?( this| it)?|i can('t|not| not) evaluate( this| it)?|no (lo )?evaluo"),
    (SIN_PERMISO, r"(no hay|sin|no tiene|falta) (el |un )?permiso|(there is |there's )?no permission|without permission|(denegacion|denegado|deny) implicit[ao]?|implicit(ly)? den(y|ied)"),
    (PROHIBIDO, r"(esta )?prohibido|(it is |it's |is )?forbidden|(denegacion|denegado|deny) explicit[ao]?|explicit(ly)? den(y|ied)"),
    (PERMITIDO, r"(esta )?permitido|se permite|(it is |it's |is )?allowed|allow"),
]


def escribir(ruta, texto):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto, encoding="utf-8")


def escribir_caso(carpeta, nube, decidido):
    """nube/ y decidido.json. Los pedidos y la revisión los usan también en carpetas temporales."""
    for nombre, datos in nube.items():
        escribir(carpeta / "nube" / nombre, json.dumps(datos, indent=2, ensure_ascii=False) + "\n")
    escribir(carpeta / "decidido.json", json.dumps(decidido, indent=2, ensure_ascii=False) + "\n")


def como_llego(armado):
    """La nube original en una carpeta temporal, y los diez pedidos."""
    temporal = tempfile.TemporaryDirectory()
    carpeta = Path(temporal.name)
    escribir_caso(carpeta, armado.nube, armado.decidido)
    original = Caso(carpeta)
    diez = armador.pedidos(armado.o, armado.elegidos, armado.azar, lambda p: decidir(original, dict(zip(("quien", "accion", "recurso"), p)))[0])
    return temporal, original, [dict(zip(("quien", "accion", "recurso"), p)) for p in diez]


def armar(org, lengua, numero):
    if TRABAJO.is_dir() and (TRABAJO / "idioma.txt").is_file():
        lengua = lengua or (TRABAJO / "idioma.txt").read_text(encoding="utf-8").strip()
    lengua = lengua or "es"
    elegir_lengua(lengua)
    carpeta = TRABAJO / org
    if carpeta.exists():
        raise Aviso(t(f"trabajo/{org}/ ya existe y no la toco. Para armar otro caso, cambiale el nombre.", f"trabajo/{org}/ already exists and I'm leaving it alone. To build another case, rename it."))
    armado = armador.armar(org, numero, lengua)
    escribir(TRABAJO / "idioma.txt", lengua + "\n")
    if not (TRABAJO / "comprobar.py").exists():
        shutil.copyfile(AQUI / "inicial" / ("comprobar.en.py" if lengua == "en" else "comprobar.py"), TRABAJO / "comprobar.py")
    escribir_caso(carpeta, armado.nube, armado.decidido)
    escribir(carpeta / "decisiones.md", armado.decisiones)
    escribir(carpeta / "pedidos-de-cambio.md", armado.libro)
    temporal, original, diez = como_llego(armado)
    with temporal:
        salida = io.StringIO()
        tabla = csv.writer(salida, lineterminator="\n")
        tabla.writerow(COLUMNAS[lengua == "en"])
        for n, p in enumerate(diez, 1):
            etiquetas = original.archivo(p["recurso"])[1]["etiquetas"]
            tabla.writerow([n, p["quien"], p["accion"], p["recurso"], " ".join(f"{c}={v}" for c, v in etiquetas.items()), "", "", ""])
    escribir(carpeta / "pedidos.csv", salida.getvalue())
    sello = json.dumps({"org": org, "numero": numero, "cambios": [c.id for c in armado.elegidos]})
    escribir(carpeta / "respuesta.sellada", base64.b64encode(zlib.compress(sello.encode())).decode() + "\n")
    print(t(f"Listo: trabajo/{org}/, caso número {numero}. Hay entre cinco y siete cambios. La respuesta quedó en respuesta.sellada.",
            f"Ready: trabajo/{org}/, case number {numero}. There are between five and seven changes. The answer is in respuesta.sellada."))


def abrir_sello(nombre):
    """Vuelve a armar el caso a partir del número guardado."""
    actual = Caso(nombre)
    try:
        sello = json.loads(zlib.decompress(base64.b64decode((actual.carpeta / "respuesta.sellada").read_text(encoding="utf-8"))))
        lengua = "en" if t("es", "en") == "en" else "es"
        armado = armador.armar(sello["org"], sello["numero"], lengua)
    except (OSError, ValueError, KeyError, zlib.error):
        raise Aviso(t("respuesta.sellada falta o cambió. Armá el caso de nuevo, con el mismo número.", "respuesta.sellada is missing or has changed. Build the case again, with the same number."))
    if [c.id for c in armado.elegidos] != sello["cambios"]:
        raise Aviso(t("Este caso se armó con otra versión del laboratorio. Armá uno nuevo.", "This case was built with another version of the lab. Build a new one."))
    return actual, armado


def leer_resultado(texto):
    """Reconoce los cuatro resultados, en los dos idiomas. None si no es ninguno."""
    limpio = simple(texto).strip(" .«»\"'“”")
    return next((resultado for resultado, forma in FORMAS if re.fullmatch(forma, limpio)), None)


def leer_predicciones(ruta):
    try:
        texto = ruta.read_text(encoding="utf-8-sig").strip()
    except FileNotFoundError:
        raise Aviso(t("No encuentro pedidos.csv.", "I can't find pedidos.csv."))
    except UnicodeDecodeError:
        raise Aviso(t("pedidos.csv no está guardado en UTF-8. Volvé a guardarlo con esa opción.", "pedidos.csv is not saved as UTF-8. Save it again with that option."))
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or [simple(c) for c in filas[0]] not in COLUMNAS:
        raise Aviso(t(f"El primer renglón de pedidos.csv tiene que ser: {','.join(COLUMNAS[0])}", f"The first line of pedidos.csv has to be: {','.join(COLUMNAS[1])}"))
    vistos = {}
    for fila in filas[1:]:
        if len(fila) > 8:
            raise Aviso(t(f"El pedido {fila[0]} tiene columnas de más. Si un texto lleva comas, va entre comillas dobles.", f"Request {fila[0]} has too many columns. If a text has commas, it goes in double quotes."))
        numero, *_, previsto, linea, _ = [c.strip() for c in fila] + [""] * (8 - len(fila))
        if not previsto:
            continue
        resultado = leer_resultado(previsto)
        if resultado is None:
            raise Aviso(t(f"Pedido {numero}: en «previsto» va uno de estos cuatro: permitido, está prohibido, no hay permiso, no lo puedo evaluar. Dice «{previsto}».",
                          f"Request {numero}: “predicted” takes one of these four: allowed, it is forbidden, there is no permission, I can't evaluate this. It says “{previsto}”."))
        vistos[numero] = (resultado, linea)
    faltan = [str(n) for n in range(1, 11) if str(n) not in vistos]
    if faltan:
        raise Aviso(t(f"Falta contestar: {', '.join(faltan)}. Primero las diez, después el evaluador.", f"Still to answer: {', '.join(faltan)}. First all ten, then the evaluator."))
    return vistos


def misma_linea(escrita, sostienen):
    """Alcanza con nombrar una de las líneas que sostienen el resultado, sola o con el nombre de su archivo."""
    palabras = set(re.split(r"[^a-z0-9-]+", simple(escrita)))
    formas = {simple(s) for s in sostienen} | ({"list", "acl"} if "lista" in sostienen else set())
    return bool(palabras & formas)


def comparar_pedidos(nombre):
    actual, armado = abrir_sello(nombre)
    vistos = leer_predicciones(actual.carpeta / "pedidos.csv")
    temporal, original, diez = como_llego(armado)
    forma = "{:<8}{:<24}{:<24}{:<34}{}"
    print(forma.format(*t(("pedido", "previsto", "obtenido", "qué decidió", "difiere"), ("request", "predicted", "obtained", "what decided", "differs"))).rstrip())
    iguales = 0
    with temporal:
        for n, pedido in enumerate(diez, 1):
            previsto, linea = vistos[str(n)]
            resultado, sostienen = lineas_que_deciden(original, pedido)
            difiere = ""
            if previsto != resultado:
                difiere = t("resultado", "result")
            elif resultado in (PERMITIDO, PROHIBIDO) and not misma_linea(linea, sostienen):
                difiere = t("línea", "line")
            iguales += not difiere
            print(forma.format(n, mostrar(previsto), mostrar(resultado), ", ".join(mostrar(s) for s in sostienen) or t("ninguna línea", "no line"), difiere).rstrip())
    print(t(f"Coinciden {iguales} de 10.", f"{iguales} of 10 match."))


def respuesta(nombre):
    _, armado = abrir_sello(nombre)
    en = int(t("es", "en") == "en")
    clases = {"rompe": t("rompe {}", "breaks {}"), "pedido": t("tiene pedido, {}", "has a request, {}"), "combina": t("dos piezas juntas rompen {}", "two pieces together break {}")}
    for n, c in enumerate(armado.elegidos, 1):
        print(f"{n}. {c.que[en]} ({clases[c.clase].format(c.decision)})")
        print(f"   {t('Al alcance', 'Within reach')}: {c.alcance[en]}")
        print(f"   {t('Arreglo', 'Fix')}: {c.arreglo[en]}")
        if c.id in armado.numeros:
            alcanza = c.clase != "rompe"
            print(f"   {t('Pedido', 'Request')}: {armado.numeros[c.id]}" + ("" if alcanza else t(", que no lo autoriza: mirá el estado, la fecha o qué dice", ", which doesn't authorise it: look at the status, the date or what it says")) + ".")
        print(f"   {t('En eventos.json', 'In eventos.json')}: {armado.eventos.get(c.id, t('no figura', 'does not appear'))}.")
        print(f"   {t('Fila de decidido.json', 'Row in decidido.json')}: {t('ninguna', 'none') if c.ciego else c.area or t('la que se actualiza', 'the one that is updated')}.")


def principal(args):
    numero = None
    if "--numero" in args:
        i = args.index("--numero")
        if not (len(args) > i + 1 and args[i + 1].isascii() and args[i + 1].isdigit()):
            raise Aviso(t("Después de --numero va un número entero.", "After --numero goes a whole number."))
        numero = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    if args[:1] == ["armar"] and all(a in [*armador.ORGANIZACIONES, "en", "es"] for a in args[1:]):
        organizaciones = [a for a in args[1:] if a in armador.ORGANIZACIONES] or ["practica"]
        lenguas = [a for a in args[1:] if a in ("es", "en")]
        if len(organizaciones) == 1 and len(lenguas) < 2:
            return armar(organizaciones[0], lenguas[0] if lenguas else None, random.SystemRandom().randint(1, 9999) if numero is None else numero)
    if len(args) == 2 and numero is None and args[0] in ("pedidos", "respuesta"):
        return (comparar_pedidos if args[0] == "pedidos" else respuesta)(args[1])
    raise Aviso(__doc__.strip())


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        principal(sys.argv[1:])
    except (Aviso, NoPude) as aviso:
        sys.exit(str(aviso))
