#!/usr/bin/env python3
"""Prepara la práctica y corre tus programas.

    python3 evaluar.py preparar [en]
    python3 evaluar.py mirar CARPETA DEPOSITO [--sin-bloqueo] [--etiqueta NOMBRE=VALOR | --sin-etiqueta]
                                                 CARPETA: red, teatro, radio o trabajo
    python3 evaluar.py tabla ocho                compara tus predicciones; también: enlaces, teatro
    python3 evaluar.py armar NOMBRE DEPOSITO/ARCHIVO VENCE [CLAVE]
    python3 evaluar.py abrir NOMBRE HORA         las horas van así: 2027-03-15T10:15:00Z
    python3 evaluar.py retirar CLAVE
"""
import csv
import importlib.util
import io
import json
import re
import shutil
import sys
import traceback

from piezas import (AQUI, BLOQUEO, CLAVE, CON_CUENTA, CUALQUIERA, ENTRA, FIRMA, HORA, LISTA, NADIE, NO_SE, TRABAJO, VENCIDO, Aviso,
                    decir, escribir_enlace, leer_deposito, leer_enlace, leer_json, nombres_de, sentencias, simple, t)


class Falta(Aviso):
    """Un hueco sin completar: no tiene sentido seguir probando."""


TABLAS = {"ocho": "red", "enlaces": None, "teatro": "teatro"}
COLUMNAS = {
    "depositos": [("deposito", "previsto", "regla", "sin_bloqueo", "explicacion"), ("bucket", "predicted", "rule", "without_block", "explanation")],
    "enlaces": [("caso", "previsto", "regla", "explicacion"), ("case", "predicted", "rule", "explanation")],
}
VACIOS = {"", "-", "...", "…", "?"}
RECHAZA = "se rechaza"
FORMAS = [
    (NO_SE, r"no (lo )?(se )?pued[eo] evaluar(lo|se)?|can('t|not| not) (be )?evaluated?( this| it)?|i can('t|not| not) evaluate( this| it)?"),
    (CON_CUENTA, r"(cualquiera|cualquier persona|todos|anyone|anybody|everyone)( que tenga| con| with| who has| that has)( una| an| a)?( provider| aws)? (cuenta|account)( del proveedor| de aws| en aws| en el proveedor| with the provider| at the provider| with aws)?"),
    (CUALQUIERA, r"(a )?cualquiera( sin cuenta)?|cualquier persona|todos|todo el mundo|(to )?(anyone|anybody|everyone)( without an account)?"),
    (NADIE, r"(a )?nadie( de afuera)?|(to )?(nobody|no one|no-one)( from)?( outside)?"),
]
FORMAS_ENLACE = [(RECHAZA, r"(se )?rechaza(do)?|no entra|(it is |is |it's )?rejected|does(n't| not) get in"), (ENTRA, r"entra|si|gets in|yes")]
IGUAL = r"igual|lo mismo|no cambia|(the )?same|no change|(it )?does(n't| not) change"
PALABRAS = {LISTA: r"lista|acl|list|allusers|authenticatedusers", BLOQUEO: r"bloqueo|block|bpa",
            FIRMA: r"firma|signature", VENCIDO: r"vencid[oa]|vencio|vence|vencimiento|expired|expires|expiry", CLAVE: r"clave|key"}

RUTA = "red-calafate-planillas/turnos/2027-03.csv"
VENCE = "2027-03-15T10:15:00Z"


def elegir(texto, formas):
    limpio = simple(texto).strip(" .«»\"'“”")
    for resultado, forma in formas:
        if re.fullmatch(forma, limpio):
            return resultado
    return None


def filas_de(nombre):
    return nombres_de(TABLAS[nombre]) if TABLAS[nombre] else [c["id"] for c in casos_de_enlace(lambda *_: "")]


def leer_predicciones(nombre):
    """Lo que escribiste en trabajo/NOMBRE.csv, por fila. Acepta coma o punto y coma."""
    archivo = TRABAJO / f"{nombre}.csv"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}.csv. Corré: python3 evaluar.py preparar", f"I can't find trabajo/{nombre}.csv. Run: python3 evaluar.py preparar en"))
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre}.csv: guardalo con codificación UTF-8.", f"{nombre}.csv: save it with UTF-8 encoding."))
    columnas = COLUMNAS["depositos" if TABLAS[nombre] else "enlaces"]
    ancho = len(columnas[0])
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or tuple(simple(c) for c in filas[0]) not in columnas:
        raise Aviso(t(f"El primer renglón de {nombre}.csv tiene que ser: {','.join(columnas[0])}", f"The first line of {nombre}.csv has to be: {','.join(columnas[1])}"))
    esperadas, vistas = filas_de(nombre), {}
    formas = FORMAS if TABLAS[nombre] else FORMAS_ENLACE
    valen = t("cualquiera, cualquiera con cuenta, nadie de afuera o no lo puedo evaluar", "anyone, anyone with an account, nobody outside or I can't evaluate this") if TABLAS[nombre] else t("entra o se rechaza", "gets in or rejected")
    for n, fila in enumerate(filas[1:], 2):
        if len(fila) > ancho:
            raise Aviso(t(f"El renglón {n} de {nombre}.csv tiene {len(fila)} columnas y van {ancho}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {n} of {nombre}.csv has {len(fila)} columns and there are {ancho}. If a text has commas, it goes in double quotes."))
        celdas = ([c.strip() for c in fila] + [""] * ancho)[:ancho]
        quien = simple(celdas[0])
        if quien not in esperadas or quien in vistas:
            raise Aviso(t(f"{nombre}.csv, renglón {n}: «{celdas[0]}» no existe o está repetido.", f"{nombre}.csv, line {n}: “{celdas[0]}” does not exist or is repeated."))
        if simple(celdas[1]) in VACIOS:
            continue
        leido = {"previsto": elegir(celdas[1], formas), "regla": celdas[2], "explicacion": celdas[-1]}
        if leido["previsto"] is None:
            raise Aviso(t(f"{nombre}.csv, {quien}: en «previsto» va {valen}. Dice «{celdas[1]}».", f"{nombre}.csv, {quien}: “predicted” takes {valen}. It says “{celdas[1]}”."))
        if TABLAS[nombre]:
            leido["sin_bloqueo"] = leido["previsto"] if re.fullmatch(IGUAL, simple(celdas[3]).strip(" .")) else elegir(celdas[3], formas)
            if leido["sin_bloqueo"] is None:
                raise Aviso(t(f"{nombre}.csv, {quien}: en «sin_bloqueo» va igual, {valen}. Dice «{celdas[3]}».", f"{nombre}.csv, {quien}: “without_block” takes same, {valen}. It says “{celdas[3]}”."))
        vistas[quien] = leido
    faltan = [f for f in esperadas if f not in vistas]
    if faltan:
        raise Aviso(t(f"{nombre}.csv: falta predecir {', '.join(faltan)}. Primero todas las predicciones, después el programa.",
                      f"{nombre}.csv: still to predict: {', '.join(faltan)}. First all the predictions, then the program."))
    return vistas


def cargar(nombre, funciones):
    """Carga trabajo/NOMBRE.py."""
    archivo = TRABAJO / f"{nombre}.py"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}.py. Corré: python3 evaluar.py preparar", f"I can't find trabajo/{nombre}.py. Run: python3 evaluar.py preparar en"))
    espec = importlib.util.spec_from_file_location(nombre, archivo)
    modulo = importlib.util.module_from_spec(espec)
    try:
        espec.loader.exec_module(modulo)
    except Exception as error:
        raise Aviso(t(f"trabajo/{nombre}.py no se puede cargar: {error}", f"trabajo/{nombre}.py can't be loaded: {error}"))
    for funcion in funciones:
        if not callable(getattr(modulo, funcion, None)):
            raise Aviso(t(f"En trabajo/{nombre}.py falta la función {funcion}.", f"The function {funcion} is missing from trabajo/{nombre}.py."))
    return modulo


def llamar(nombre, funcion, *argumentos):
    """Llama a una función tuya y traduce lo que salga mal."""
    try:
        return funcion(*argumentos)
    except NotImplementedError:
        quedan = ", ".join(re.findall(r'^ *raise NotImplementedError\("(?:hueco|gap) (\d)"', (TRABAJO / f"{nombre}.py").read_text(encoding="utf-8"), re.M))
        raise Falta(t(f"Falta completar el hueco {quedan} en trabajo/{nombre}.py.", f"Gap {quedan} in trabajo/{nombre}.py still has to be completed."))
    except Aviso:
        raise
    except Exception as error:
        renglon = [m.lineno for m in traceback.extract_tb(error.__traceback__) if m.filename.endswith(f"{nombre}.py")]
        raise Aviso(t(f"Tu programa se cortó en el renglón {renglon[-1] if renglon else '?'} de {nombre}.py: {type(error).__name__}: {error}",
                      f"Your program stopped at line {renglon[-1] if renglon else '?'} of {nombre}.py: {type(error).__name__}: {error}"))


def cargar_publico():
    return cargar("publico", ("nombra_a_cualquiera", "grupo_de_la_lista", "decidir"))


def cargar_enlaces():
    return cargar("enlaces", ("firmar", "revisar_enlace"))


def a_quien(modulo, deposito, bloqueo):
    respuesta = llamar("publico", modulo.decidir, deposito, bloqueo)
    if not (isinstance(respuesta, (tuple, list)) and len(respuesta) == 2 and respuesta[0] in (CUALQUIERA, CON_CUENTA, NADIE, NO_SE)):
        raise Aviso(t(f"decidir tiene que devolver dos cosas: a quién le llega y qué regla lo decidió. Devolvió {respuesta!r}.",
                      f"decidir has to return two things: who it reaches and which rule decided it. It returned {respuesta!r}."))
    return tuple(respuesta)


def firma_de(modulo, secreto, pedido):
    firma = llamar("enlaces", modulo.firmar, secreto, pedido)
    if not (isinstance(firma, str) and re.fullmatch(r"[0-9a-f]{64}", firma)):
        raise Aviso(t(f"firmar tiene que devolver 64 letras y números en hexadecimal. Devolvió {firma!r}.", f"firmar has to return 64 hexadecimal letters and digits. It returned {firma!r}."))
    return firma


def que_pasa(modulo, pedido, claves, ahora):
    respuesta = llamar("enlaces", modulo.revisar_enlace, pedido, claves, ahora)
    if respuesta not in (ENTRA, FIRMA, VENCIDO, CLAVE):
        raise Aviso(t(f"revisar_enlace tiene que devolver ENTRA, CLAVE, FIRMA o VENCIDO. Devolvió {respuesta!r}.", f"revisar_enlace has to return ENTRA, CLAVE, FIRMA or VENCIDO. It returned {respuesta!r}."))
    return respuesta


def regla_escrita(texto, deposito, esperada):
    """¿Lo que escribiste en «regla» es la que decidió? Al lado podés nombrar la que abriría."""
    palabras = set(re.split(r"[^a-z0-9]+", simple(texto)))
    nombres = [sid for sid, _ in sentencias(deposito)]
    dichas = {sid for sid in nombres if simple(sid) in palabras} | {r for r in (LISTA, BLOQUEO) if any(re.fullmatch(PALABRAS[r], p) for p in palabras)}
    if esperada is None:
        return palabras <= {""} or bool(re.match(r"ningun[ao]?\b|nada\b|none\b|no rule\b|nothing\b", simple(texto).strip(" «“\"")))
    abren = {sid for sid, s in sentencias(deposito) if s["Effect"] == "Allow"} | {LISTA}
    return esperada in dichas and (dichas == {esperada} or (esperada not in abren and dichas - {esperada} <= abren))


def casos_de_enlace(firmar):
    """Los siete casos de la consigna. firmar(pedido, secreto) devuelve la firma."""
    marzo, abril = {"enlaces-marzo": "secreto-de-marzo"}, {"enlaces-abril": "secreto-de-abril"}
    uno = {"ruta": RUTA, "clave": "enlaces-marzo", "vence": VENCE}
    uno["firma"] = firmar(uno, marzo["enlaces-marzo"])
    dos = {"ruta": RUTA, "clave": "enlaces-abril", "vence": VENCE}
    dos["firma"] = firmar(dos, abril["enlaces-abril"])
    todas, temprano, tarde = {**marzo, **abril}, "2027-03-15T10:05:00Z", "2027-03-15T10:30:00Z"
    return [{"id": str(n), "pedido": pedido, "claves": claves, "ahora": ahora} for n, (pedido, claves, ahora) in enumerate([
        (uno, todas, temprano),
        (uno, todas, "2027-03-15T10:12:00Z"),
        ({**uno, "ruta": "red-calafate-planillas/turnos/2027-02.csv"}, todas, temprano),
        ({**uno, "vence": "2027-03-16T10:15:00Z"}, todas, tarde),
        (uno, todas, tarde),
        (uno, abril, temprano),
        (dos, abril, temprano),
    ], 1)]


def comparar(nombre):
    """Una fila por caso: nombre, lo previsto, lo obtenido, y en qué difieren («» si coincide)."""
    predicciones, filas = leer_predicciones(nombre), []
    if TABLAS[nombre]:
        modulo = cargar_publico()
        for fila in nombres_de(TABLAS[nombre]):
            mio = predicciones[fila]
            deposito, bloqueo = leer_deposito(TABLAS[nombre], fila)
            hoy, regla = a_quien(modulo, deposito, bloqueo)
            despues, _ = a_quien(modulo, deposito, False)
            difiere = []
            if mio["previsto"] != hoy:
                difiere.append(t("hoy", "today"))
            elif hoy != NO_SE and not regla_escrita(mio["regla"], deposito, regla):
                difiere.append(t("regla", "rule"))
            if mio["sin_bloqueo"] != despues:
                difiere.append(t("sin bloqueo", "without block"))
            filas.append((fila, mio, (hoy, regla, despues), ", ".join(difiere)))
        return filas
    modulo = cargar_enlaces()
    for caso in casos_de_enlace(lambda pedido, secreto: firma_de(modulo, secreto, pedido)):
        mio = predicciones[caso["id"]]
        que = que_pasa(modulo, caso["pedido"], caso["claves"], caso["ahora"])
        if mio["previsto"] != (ENTRA if que == ENTRA else RECHAZA):
            difiere = t("resultado", "result")
        elif que != ENTRA and {r for r in (FIRMA, VENCIDO, CLAVE) if any(re.fullmatch(PALABRAS[r], p) for p in re.split(r"[^a-z]+", simple(mio["regla"])))} != {que}:
            difiere = t("regla", "rule")
        else:
            difiere = ""
        filas.append((caso["id"], mio, que, difiere))
    return filas


def tabla(nombre):
    filas = comparar(nombre)
    if TABLAS[nombre]:
        forma = "{:<24}{:<23}{:<17}{:<23}{}"
        renglones = [forma.format(*t(("depósito", "hoy", "regla", "sin bloqueo", "difiere"), ("bucket", "today", "rule", "without block", "differs"))).rstrip()]
        for fila, _, (hoy, regla, despues), difiere in filas:
            renglones.append(forma.format(fila, decir(hoy), decir(regla) if regla else t("ninguna", "none"), decir(despues), difiere).rstrip())
    else:
        forma = "{:<6}{:<24}{}"
        renglones = [forma.format(*t(("caso", "obtenido", "difiere"), ("case", "obtained", "differs"))).rstrip()]
        for fila, _, que, difiere in filas:
            renglones.append(forma.format(fila, frase(que), difiere).rstrip())
    iguales = sum(not f[-1] for f in filas)
    renglones.append(t(f"Coinciden {iguales} de {len(filas)}.", f"{iguales} of {len(filas)} match."))
    texto = "\n".join(renglones)
    (TRABAJO / f"tabla-{nombre}.txt").write_text(texto + "\n", encoding="utf-8")
    print(texto)


def frase(que):
    return decir(ENTRA) if que == ENTRA else f"{t('se rechaza', 'rejected')}: {decir(que)}"


def mirar(argumentos):
    resto, apagar, etiquetas = [], False, None
    argumentos = list(argumentos)
    while argumentos:
        a = argumentos.pop(0)
        if a == "--sin-bloqueo":
            apagar = True
        elif a == "--etiqueta" and argumentos and "=" in argumentos[0]:
            etiquetas = {**(etiquetas or {}), **dict([argumentos.pop(0).split("=", 1)])}
        elif a == "--sin-etiqueta":
            etiquetas = {}
        else:
            resto.append(a)
    if len(resto) != 2 or resto[0] not in ("red", "teatro", "radio", "trabajo"):
        raise Aviso(__doc__.strip())
    deposito, bloqueo = leer_deposito(*resto)
    if etiquetas is not None:
        deposito["etiquetas"] = etiquetas
    quien, regla = a_quien(cargar_publico(), deposito, bloqueo and not apagar)
    print(f"{decir(quien)}: {decir(regla) if regla else t('ninguna regla lo abre', 'no rule opens it')}")


def hora(texto):
    if not re.fullmatch(HORA, texto):
        raise Aviso(t(f"La hora va así: {VENCE}. Escribiste «{texto}».", f"The time goes like this: {VENCE}. You wrote “{texto}”."))
    return texto


def armar(nombre, ruta, vence, clave=None):
    claves = leer_json(TRABAJO / "claves.json")
    clave = clave or next(iter(claves), "")
    if clave not in claves:
        raise Aviso(t(f"La clave «{clave}» no está en trabajo/claves.json.", f"The key “{clave}” is not in trabajo/claves.json."))
    if not re.fullmatch(r"[\w-]+", nombre) or not re.fullmatch(r"[\w-]+(/[\w.-]+)+", ruta) or not ruta.isascii():
        raise Aviso(t("El nombre va sin espacios ni puntos, y la ruta es DEPOSITO/ARCHIVO.", "The name has no spaces or dots, and the path is BUCKET/FILE."))
    leer_deposito("red", ruta.split("/")[0])
    pedido = {"ruta": ruta, "clave": clave, "vence": hora(vence)}
    pedido["firma"] = firma_de(cargar_enlaces(), claves[clave], pedido)
    (TRABAJO / "enlaces").mkdir(exist_ok=True)
    (TRABAJO / "enlaces" / f"{nombre}.txt").write_text(escribir_enlace(pedido) + "\n", encoding="utf-8")
    print(escribir_enlace(pedido))


def abrir(nombre, ahora):
    archivo = TRABAJO / "enlaces" / f"{nombre.removesuffix('.txt')}.txt"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/enlaces/{archivo.name}.", f"I can't find trabajo/enlaces/{archivo.name}."))
    pedido = leer_enlace(archivo.read_text(encoding="utf-8-sig"))
    deposito, bloqueo = leer_deposito("red", pedido["ruta"].split("/")[0])
    print(t(f"cuenta {deposito['cuenta']}, bloqueo general: {'prendido' if bloqueo else 'apagado'}", f"account {deposito['cuenta']}, general block: {'on' if bloqueo else 'off'}"))
    print(frase(que_pasa(cargar_enlaces(), pedido, leer_json(TRABAJO / "claves.json"), hora(ahora))))


def retirar(clave):
    claves = leer_json(TRABAJO / "claves.json")
    if clave not in claves:
        raise Aviso(t(f"La clave «{clave}» no está en trabajo/claves.json.", f"The key “{clave}” is not in trabajo/claves.json."))
    del claves[clave]
    (TRABAJO / "claves.json").write_text(json.dumps(claves, indent=2) + "\n", encoding="utf-8")
    print(t(f"Retirada. Quedan: {', '.join(claves) or 'ninguna'}.", f"Retired. Left: {', '.join(claves) or 'none'}."))


def preparar(lengua):
    if TRABAJO.exists():
        raise Aviso("trabajo/ ya existe y no la toco. Para empezar de nuevo, cambiale el nombre.\ntrabajo/ already exists and I'm leaving it alone. To start again, rename it.")
    (TRABAJO / "depositos").mkdir(parents=True)
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    for programa in ("publico", "enlaces"):
        shutil.copyfile(AQUI / "inicial" / f"{programa}{'.en' if lengua == 'en' else ''}.py", TRABAJO / f"{programa}.py")
    for deposito in nombres_de("red"):
        shutil.copyfile(AQUI / "red" / f"{deposito}.json", TRABAJO / "depositos" / f"{deposito}.json")
    (TRABAJO / "claves.json").write_text(json.dumps({"enlaces-marzo": "clave-inventada-para-la-clase", "enlaces-abril": "otra-clave-inventada"}, indent=2) + "\n", encoding="utf-8")
    for nombre in TABLAS:
        columnas = COLUMNAS["depositos" if TABLAS[nombre] else "enlaces"][lengua == "en"]
        (TRABAJO / f"{nombre}.csv").write_text("\n".join([",".join(columnas)] + [f + "," * (len(columnas) - 1) for f in filas_de(nombre)]) + "\n", encoding="utf-8")
    print(t("Listo. En trabajo/ están publico.py, enlaces.py, tres tablas .csv y la carpeta depositos.", "Ready. trabajo/ has publico.py, enlaces.py, three .csv tables and the depositos folder."))


def principal(argumentos):
    orden, resto = (argumentos or [""])[0], argumentos[1:]
    if orden == "preparar" and resto in ([], ["en"]):
        preparar("en" if resto else "es")
    elif orden == "tabla" and len(resto) == 1 and resto[0] in TABLAS:
        tabla(resto[0])
    elif orden == "mirar":
        mirar(resto)
    elif orden == "armar" and len(resto) in (3, 4):
        armar(*resto)
    elif orden == "abrir" and len(resto) == 2:
        abrir(*resto)
    elif orden == "retirar" and len(resto) == 1:
        retirar(resto[0])
    else:
        raise Aviso(__doc__.strip())


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        principal(sys.argv[1:])
    except Aviso as aviso:
        sys.exit(str(aviso))
