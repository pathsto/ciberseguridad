#!/usr/bin/env python3
"""Prepara la práctica y corre tu evaluador.

    python3 evaluar.py preparar [en]
    python3 evaluar.py tabla diez          compara tus predicciones con tu evaluador; también: trampas, caso
    python3 evaluar.py pedir CARPETA QUIEN ACCION RECURSO [CLAVE=VALOR ...] [--con-permiso]
"""
import csv
import importlib.util
import io
import re
import shutil
import sys
import traceback

from piezas import (AQUI, CUENTA, NO_SE, PERMITIDO, PROHIBIDO, SIN_PERMISO, TRABAJO, Aviso,
                    con_permiso, decir, leer_json, politicas_de, simple, t)



class Falta(Aviso):
    """Un hueco sin completar: no tiene sentido seguir probando."""


CARPETAS = {"diez": "red", "trampas": "trampas", "caso": "caso"}
COLUMNAS = [("pedido", "previsto", "linea", "explicacion"), ("request", "predicted", "line", "explanation")]
VACIOS = {"", "-", "...", "…", "?"}
FORMAS = [
    (NO_SE, r"no (lo )?(se )?pued[eo] evaluar(lo|se)?|can('t|not| not) (be )?evaluated?( this| it)?|i can('t|not| not) evaluate( this| it)?|no (lo )?evaluo"),
    (SIN_PERMISO, r"(no hay|sin|no tiene|falta) (el |un )?permiso|(there is |there's )?no permission|without permission|(denegacion|denegado|deny) implicit[ao]?|implicit(ly)? den(y|ied)"),
    (PROHIBIDO, r"(esta )?prohibido|(it is |it's |is )?forbidden|(denegacion|denegado|deny) explicit[ao]?|explicit(ly)? den(y|ied)"),
    (PERMITIDO, r"(esta )?permitido|se permite|(it is |it's |is )?allowed|allow"),
]


def leer_resultado(texto):
    """Reconoce los cuatro resultados, en los dos idiomas. None si no es ninguno."""
    limpio = simple(texto).strip(" .«»\"'“”")
    for resultado, forma in FORMAS:
        if re.fullmatch(forma, limpio):
            return resultado
    return None


def leer_predicciones(nombre):
    """Lo que escribiste en trabajo/NOMBRE.csv, por pedido. Acepta coma o punto y coma."""
    archivo = TRABAJO / f"{nombre}.csv"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}.csv. Si todavía no preparaste la práctica, corré: python3 evaluar.py preparar",
                      f"I can't find trabajo/{nombre}.csv. If you haven't prepared the practice yet, run: python3 evaluar.py preparar en"))
    try:
        texto = archivo.read_text(encoding="utf-8-sig").strip()
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre}.csv no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{nombre}.csv is not saved as UTF-8. Save it again with that option."))
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or tuple(simple(c) for c in filas[0]) not in COLUMNAS:
        raise Aviso(t(f"El primer renglón de {nombre}.csv tiene que ser: {','.join(COLUMNAS[0])}", f"The first line of {nombre}.csv has to be: {','.join(COLUMNAS[1])}"))
    pedidos = [p["id"] for p in leer_json(AQUI / CARPETAS[nombre] / "pedidos.json")]
    vistos = {}
    for n, fila in enumerate(filas[1:], 2):
        if len(fila) > 4:
            raise Aviso(t(f"El renglón {n} de {nombre}.csv tiene {len(fila)} columnas y van cuatro. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {n} of {nombre}.csv has {len(fila)} columns and there are four. If a text has commas, it goes in double quotes."))
        numero, previsto, linea, explicacion = ([c.strip() for c in fila] + [""] * 3)[:4]
        numero = simple(numero)
        if numero not in pedidos or numero in vistos:
            raise Aviso(t(f"{nombre}.csv, renglón {n}: el pedido «{numero}» no existe o está repetido.", f"{nombre}.csv, line {n}: request “{numero}” does not exist or is repeated."))
        if not previsto:
            continue
        resultado = leer_resultado(previsto)
        if resultado is None:
            raise Aviso(t(f"{nombre}.csv, pedido {numero}: en «previsto» va uno de estos cuatro: permitido, está prohibido, no hay permiso, no lo puedo evaluar. Dice «{previsto}».",
                          f"{nombre}.csv, request {numero}: “predicted” takes one of these four: allowed, it is forbidden, there is no permission, I can't evaluate this. It says “{previsto}”."))
        if resultado in (PERMITIDO, PROHIBIDO) and simple(linea) in VACIOS:
            raise Aviso(t(f"{nombre}.csv, pedido {numero}: falta la línea que decide (su Sid).", f"{nombre}.csv, request {numero}: the line that decides (its Sid) is missing."))
        vistos[numero] = {"previsto": resultado, "linea": linea, "explicacion": explicacion}
    faltan = [p for p in pedidos if p not in vistos]
    if faltan:
        raise Aviso(t(f"{nombre}.csv: falta predecir {', '.join(faltan)}. Primero todas las predicciones, después el programa.",
                      f"{nombre}.csv: still to predict: {', '.join(faltan)}. First all the predictions, then the program."))
    return vistos


def cargar_evaluador():
    archivo = TRABAJO / "evaluador.py"
    if not archivo.is_file():
        raise Aviso(t("No encuentro trabajo/evaluador.py. Corré: python3 evaluar.py preparar", "I can't find trabajo/evaluador.py. Run: python3 evaluar.py preparar en"))
    espec = importlib.util.spec_from_file_location("evaluador", archivo)
    modulo = importlib.util.module_from_spec(espec)
    try:
        espec.loader.exec_module(modulo)
    except Exception as error:
        raise Aviso(t(f"trabajo/evaluador.py no se puede cargar: {error}", f"trabajo/evaluador.py can't be loaded: {error}"))
    if not callable(getattr(modulo, "decidir", None)):
        raise Aviso(t("En trabajo/evaluador.py falta la función decidir.", "The function decidir is missing from trabajo/evaluador.py."))
    return modulo


def correr(modulo, pedido, politicas):
    """Llama a decidir y controla que conteste algo con sentido. Devuelve el resultado y la línea."""
    try:
        respuesta = modulo.decidir(pedido, politicas)
    except NotImplementedError:
        quedan = ", ".join(re.findall(r'^ *raise NotImplementedError\("(?:hueco|gap) (\d)"', (TRABAJO / "evaluador.py").read_text(encoding="utf-8"), re.M))
        raise Falta(t(f"Falta completar el hueco {quedan} en trabajo/evaluador.py. Se prueba con los cuatro completos.",
                      f"Gap {quedan} in trabajo/evaluador.py still has to be completed. It is tested with all four filled in."))
    except Exception as error:
        renglon = [m.lineno for m in traceback.extract_tb(error.__traceback__) if m.filename.endswith("evaluador.py")]
        raise Aviso(t(f"Tu evaluador se cortó en el renglón {renglon[-1] if renglon else '?'}: {type(error).__name__}: {error}",
                      f"Your evaluator stopped at line {renglon[-1] if renglon else '?'}: {type(error).__name__}: {error}"))
    if not (isinstance(respuesta, (tuple, list)) and len(respuesta) == 2 and respuesta[0] in (PERMITIDO, PROHIBIDO, SIN_PERMISO, NO_SE)):
        raise Aviso(t(f"decidir tiene que devolver dos cosas: uno de los cuatro resultados y qué lo decidió. Devolvió {respuesta!r}.",
                      f"decidir has to return two things: one of the four results and what decided it. It returned {respuesta!r}."))
    return tuple(respuesta)


def evaluar(modulo, carpeta, pedido):
    politicas = politicas_de(carpeta, pedido)
    return correr(modulo, pedido, con_permiso(politicas, pedido) if pedido.get("con_permiso") else politicas)


def misma_linea(escrita, sid):
    """La línea se puede escribir sola o junto al nombre de su archivo."""
    return simple(str(sid)) in re.split(r"[^a-z0-9-]+", simple(escrita)) and len(set(re.findall(r"\b[A-Z][a-z]+(?:[A-Z][a-z]+)+\b", escrita))) <= 1


def comparar(nombre, modulo):
    """Una fila por pedido: número, previsto, obtenido, línea y en qué difieren («», «resultado» o «línea»)."""
    predicciones = leer_predicciones(nombre)
    filas = []
    for pedido in leer_json(AQUI / CARPETAS[nombre] / "pedidos.json"):
        mio = predicciones[pedido["id"]]
        resultado, linea = evaluar(modulo, CARPETAS[nombre], pedido)
        if mio["previsto"] != resultado:
            difiere = t("resultado", "result")
        elif resultado in (PERMITIDO, PROHIBIDO) and not misma_linea(mio["linea"], linea):
            difiere = t("línea", "line")
        else:
            difiere = ""
        filas.append((pedido["id"], mio, resultado, linea, difiere))
    return filas


def tabla(nombre):
    filas = comparar(nombre, cargar_evaluador())
    forma = "{:<8}{:<24}{:<24}{:<20}{}"
    renglones = [forma.format(*t(("pedido", "previsto", "obtenido", "qué decidió", "difiere"), ("request", "predicted", "obtained", "what decided", "differs"))).rstrip()]
    for numero, mio, resultado, linea, difiere in filas:
        renglones.append(forma.format(numero, decir(mio["previsto"]), decir(resultado), linea or t("ninguna línea", "no line"), difiere).rstrip())
    iguales = sum(not f[4] for f in filas)
    renglones.append(t(f"Coinciden {iguales} de {len(filas)}.", f"{iguales} of {len(filas)} match."))
    texto = "\n".join(renglones)
    (TRABAJO / f"tabla-{nombre}.txt").write_text(texto + "\n", encoding="utf-8")
    print(texto)


def pedir(argumentos):
    suma = "--con-permiso" in argumentos
    resto = [a for a in argumentos if a != "--con-permiso"]
    if len(resto) < 4 or any("=" not in a for a in resto[4:]):
        raise Aviso(t("Se usa así: python3 evaluar.py pedir CARPETA QUIEN ACCION RECURSO [CLAVE=VALOR ...] [--con-permiso]",
                      "Use it like this: python3 evaluar.py pedir FOLDER WHO ACTION RESOURCE [KEY=VALUE ...] [--con-permiso]"))
    carpeta, quien, accion, recurso = resto[:4]
    if not (AQUI / carpeta / "adjuntas.json").is_file():
        raise Aviso(t(f"No hay políticas en la carpeta «{carpeta}». Las que hay: red, trampas, caso, vivero.", f"There are no policies in the folder “{carpeta}”. The ones there are: red, trampas, caso, vivero."))
    pedido = {"id": "-", "quien": quien if quien.startswith("arn:") else f"arn:aws:iam::{CUENTA}:{quien}", "accion": accion,
              "recurso": recurso if recurso.startswith("arn:") else f"arn:aws:s3:::{recurso}", "datos": dict(a.split("=", 1) for a in resto[4:]), "con_permiso": suma}
    # Un nombre mal escrito también da «no hay permiso»: se avisa.
    if not politicas_de(carpeta, pedido):
        print(t("Aviso: ninguna política de esa carpeta está puesta en esa identidad ni en ese depósito. Revisá los nombres.",
                "Notice: no policy in that folder is attached to that identity or that bucket. Check the names."))
    resultado, linea = evaluar(cargar_evaluador(), carpeta, pedido)
    print(f"{decir(resultado)}: {linea or t('ninguna línea', 'no line')}")


def preparar(lengua):
    if TRABAJO.exists():
        raise Aviso("trabajo/ ya existe y no la toco. Para empezar de nuevo, cambiale el nombre.\ntrabajo/ already exists and I'm leaving it alone. To start again, rename it.")
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    shutil.copyfile(AQUI / "inicial" / ("evaluador.en.py" if lengua == "en" else "evaluador.py"), TRABAJO / "evaluador.py")
    for nombre, carpeta in CARPETAS.items():
        numeros = [p["id"] for p in leer_json(AQUI / carpeta / "pedidos.json")]
        (TRABAJO / f"{nombre}.csv").write_text("\n".join([",".join(COLUMNAS[lengua == "en"])] + [f"{n},,," for n in numeros]) + "\n", encoding="utf-8")
    print(t("Listo. En trabajo/ están evaluador.py, diez.csv, trampas.csv y caso.csv.", "Ready. trabajo/ has evaluador.py, diez.csv, trampas.csv and caso.csv."))


def principal(argumentos):
    if argumentos in (["preparar"], ["preparar", "en"]):
        preparar("en" if "en" in argumentos else "es")
    elif len(argumentos) == 2 and argumentos[0] == "tabla" and argumentos[1] in CARPETAS:
        tabla(argumentos[1])
    elif argumentos[:1] == ["pedir"]:
        pedir(argumentos[1:])
    else:
        raise Aviso(__doc__.strip())


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        principal(sys.argv[1:])
    except Aviso as aviso:
        sys.exit(str(aviso))
