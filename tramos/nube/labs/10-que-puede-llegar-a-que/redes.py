#!/usr/bin/env python3
"""Prepara la práctica, muestra una red y corre tu programa.

    python3 redes.py preparar [en]
    python3 redes.py ver CARPETA                          CARPETA: calafate, astillero o club
    python3 redes.py correr CARPETA                       todas las conexiones de esa red
    python3 redes.py probar CARPETA DESDE HACIA PUERTO    una sola

«¿Y si…?», al final de correr o de probar, sin cambiar ningún archivo:
    --prioridad REGLA=NUMERO     --publica MAQUINA=DIRECCION
    --corregidas                 usa trabajo/reglas.json, solo con calafate
"""
import importlib.util
import json
import re
import shutil
import sys
import traceback
from ipaddress import ip_address, ip_network

from piezas import AQUI, EN_INGLES, TRABAJO, Aviso, leer_red, nombre_resultado, t

FUNCIONES = ("contiene", "hay_ruta", "decide", "permiso", "contestar")
TABLAS = {
    "predicciones": (("conexion", "resultado", "regla", "explicacion"), ("connection", "result", "rule", "explanation"), [f"c-{n:02d}" for n in range(1, 13)]),
    "casos": (("caso", "resuelve", "porque", "explicacion"), ("case", "solved by", "why", "explanation"), list("123456")),
    "astillero": (("conexion", "resultado", "regla", "explicacion"), ("connection", "result", "rule", "explanation"), [f"x-{n}" for n in range(1, 7)]),
}
CAMPOS = ("id", "sentido", "prioridad", "accion", "aplica_a", "otra_punta", "puertos", "nota")


def renglones_de_reglas(reglas):
    return "[\n" + ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in reglas) + "\n]\n"


def preparar(lengua):
    if TRABAJO.exists():
        raise Aviso(t("trabajo/ ya existe. Seguí con esos archivos, o cambiale el nombre para empezar de nuevo.", "trabajo/ already exists. Carry on with those files, or rename it to start again."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    shutil.copy(AQUI / f"inicial/alcance{'.en' if lengua == 'en' else ''}.py", TRABAJO / "alcance.py")
    (TRABAJO / "reglas.json").write_text(renglones_de_reglas(leer_red("calafate")["reglas"]), encoding="utf-8")
    for nombre, (es, en, filas) in TABLAS.items():
        columnas = en if lengua == "en" else es
        (TRABAJO / f"{nombre}.csv").write_text("\n".join([",".join(columnas)] + [f"{n},,," for n in filas]) + "\n", encoding="utf-8")
    print(t("Listo: trabajo/ tiene alcance.py, reglas.json y tres tablas: predicciones, casos y astillero.", "Done: trabajo/ has alcance.py, reglas.json and three tables: predicciones, casos and astillero."))


def cargar(archivo=None):
    """Carga trabajo/alcance.py."""
    archivo = archivo or TRABAJO / "alcance.py"
    if not archivo.is_file():
        raise Aviso(t("No encuentro trabajo/alcance.py. Corré: python3 redes.py preparar", "I can't find trabajo/alcance.py. Run: python3 redes.py preparar en"))
    espec = importlib.util.spec_from_file_location("alcance", archivo)
    modulo = importlib.util.module_from_spec(espec)
    try:
        espec.loader.exec_module(modulo)
    except Exception as error:
        raise Aviso(t(f"trabajo/alcance.py no se puede cargar: {error}", f"trabajo/alcance.py can't be loaded: {error}"))
    for funcion in FUNCIONES:
        if not callable(getattr(modulo, funcion, None)):
            raise Aviso(t(f"En trabajo/alcance.py falta la función {funcion}.", f"The function {funcion} is missing from trabajo/alcance.py."))
    return modulo


def llamar(funcion, *datos):
    """Llama a una función tuya y traduce lo que salga mal."""
    try:
        return funcion(*datos)
    except Aviso:
        raise
    except NotImplementedError:
        quedan = ", ".join(re.findall(r'^ *raise NotImplementedError\("(?:hueco|gap) (\d)"', (TRABAJO / "alcance.py").read_text(encoding="utf-8"), re.M))
        raise Aviso(t(f"Falta completar el hueco {quedan} en trabajo/alcance.py.", f"Gap {quedan} in trabajo/alcance.py still has to be completed."))
    except Exception as error:
        renglon = [m.lineno for m in traceback.extract_tb(error.__traceback__) if m.filename.endswith("alcance.py")]
        raise Aviso(t(f"Tu programa se cortó en el renglón {renglon[-1] if renglon else '?'} de alcance.py: {type(error).__name__}: {error}",
                      f"Your program stopped at line {renglon[-1] if renglon else '?'} of alcance.py: {type(error).__name__}: {error}"))


def respuesta(modulo, red, desde, hacia, puerto):
    dada = llamar(modulo.contestar, red, desde, hacia, puerto)
    if not isinstance(dada, (tuple, list)) or len(dada) != 2 or dada[0] not in EN_INGLES or not (dada[1] is None or isinstance(dada[1], str)):
        raise Aviso(t(f"contestar tiene que devolver dos cosas, por ejemplo: return SIN_PERMISO, regla. Devolvió: {dada!r}", f"contestar has to return two things, for example: return SIN_PERMISO, regla. It returned: {dada!r}"))
    return tuple(dada)


def leer_reglas():
    """trabajo/reglas.json, con cada regla bien escrita."""
    archivo = TRABAJO / "reglas.json"
    if not archivo.is_file():
        raise Aviso(t("No encuentro trabajo/reglas.json. Corré: python3 redes.py preparar", "I can't find trabajo/reglas.json. Run: python3 redes.py preparar en"))
    try:
        reglas = json.loads(archivo.read_text(encoding="utf-8-sig"))
    except ValueError as error:
        raise Aviso(t(f"reglas.json no se puede leer: {error}. Suele ser una coma de más o de menos.", f"reglas.json can't be read: {error}. It is usually one comma too many or too few."))
    if not isinstance(reglas, list) or not all(isinstance(r, dict) for r in reglas):
        raise Aviso(t("reglas.json tiene que ser una lista de reglas, entre [ y ].", "reglas.json has to be a list of rules, between [ and ]."))
    vistos = set()
    for n, r in enumerate(reglas, 1):
        def mal(es, en):
            raise Aviso(t(f"reglas.json, regla {r.get('id', n)}: {es}", f"reglas.json, rule {r.get('id', n)}: {en}"))
        sobran, faltan = set(r) - set(CAMPOS), set(CAMPOS[:-1]) - set(r)
        if sobran or faltan:
            mal(f"los campos son {', '.join(CAMPOS)}", f"the fields are {', '.join(CAMPOS)}")
        if not isinstance(r["id"], str) or r["id"] in vistos:
            mal("el id es un texto y no se repite", "the id is text and can't be repeated")
        vistos.add(r["id"])
        if r["sentido"] not in ("entrada", "salida") or r["accion"] not in ("permitir", "rechazar"):
            mal("sentido es entrada o salida, y accion, permitir o rechazar", "sentido is entrada or salida, and accion, permitir or rechazar")
        if type(r["prioridad"]) is not int or not 0 <= r["prioridad"] <= 65535:
            mal("prioridad es un número entero de 0 a 65535, sin comillas", "prioridad is a whole number from 0 to 65535, without quotes")
        if r["puertos"] != "todos" and not (isinstance(r["puertos"], list) and r["puertos"] and all(type(p) is int and 0 < p < 65536 for p in r["puertos"])):
            mal('puertos es "todos" o una lista de números, como [22]', 'puertos is "todos" or a list of numbers, like [22]')
        for campo in ("aplica_a", "otra_punta"):
            valor = r[campo]
            if isinstance(valor, str) and (valor == "todas" or re.fullmatch(r"(grupo|identidad):[\w-]+", valor)):
                continue
            try:
                assert isinstance(valor, str)
                ip_network(valor)
            except (AssertionError, ValueError):
                mal(f'{campo} es "todas", "grupo:X", "identidad:X" o un rango como 203.0.113.24/32', f'{campo} is "todas", "grupo:X", "identidad:X" or a range like 203.0.113.24/32')
    return reglas


def y_si(red, args, carpeta):
    """Aplica --prioridad, --publica y --corregidas a una copia de la red."""
    while args:
        opcion = args.pop(0)
        if opcion == "--corregidas" and carpeta == "calafate":
            red["reglas"] = leer_reglas()
            continue
        nombre, igual, valor = args.pop(0).partition("=") if args else ("", "", "")
        if opcion == "--prioridad" and igual:
            regla = next((r for r in red["reglas"] if r["id"] == nombre), None)
            if regla is None or not valor.isdigit() or int(valor) > 65535:
                raise Aviso(t("--prioridad lleva una regla de esa red y un número de 0 a 65535, como r-6=1100", "--prioridad takes a rule of that network and a number from 0 to 65535, like r-6=1100"))
            regla["prioridad"] = int(valor)
        elif opcion == "--publica" and igual:
            maquina = next((m for m in red["maquinas"] if m["nombre"] == nombre), None)
            try:
                ip_address(valor)
            except ValueError:
                maquina = None
            if maquina is None:
                raise Aviso(t("--publica lleva una máquina de esa red y una dirección, como base=198.51.100.99", "--publica takes a machine of that network and an address, like base=198.51.100.99"))
            maquina["publica"] = valor
        else:
            raise Aviso(__doc__.strip())
    return red


def renglon(id_, desde, hacia, puerto, dada):
    resultado, regla = dada
    if resultado in ("llega", "falta permiso"):
        regla = regla or t("ninguna, por defecto", "none, by default")
    return f"{id_:<6}{desde + ' → ' + hacia + ':' + str(puerto):<32}{nombre_resultado(resultado):<26}{regla or '-'}"


def ver(red):
    def tabla(titulo, columnas, filas):
        filas = [[str(c) for c in f] for f in [columnas] + filas]
        anchos = [max(len(f[n]) for f in filas) for n in range(len(columnas))]
        print(f"\n{titulo}")
        for f in filas:
            print("  " + "  ".join(c.ljust(a) for c, a in zip(f, anchos)).rstrip())
    d = red["por_defecto"]
    accion = {"permitir": t("se permite", "allowed"), "rechazar": t("se rechaza", "rejected")}
    sentido = {"entrada": t("entrada", "in"), "salida": t("salida", "out")}
    print(t(f"Si ninguna regla aplica: la entrada {accion[d['entrada']]}, la salida {accion[d['salida']]}.", f"If no rule applies: in is {accion[d['entrada']]}, out is {accion[d['salida']]}."))
    tabla(t("Subredes", "Subnets"), [t("nombre", "name"), t("rango", "range")], [[s["nombre"], s["rango"]] for s in red["subredes"]])
    tabla(t("Máquinas", "Machines"), t("nombre|dirección|pública|subred|identidad|grupos", "name|address|public|subnet|identity|groups").split("|"),
          [[m["nombre"], m["direccion"], m["publica"] or "-", m["subred"], m["identidad"], ", ".join(m["grupos"]) or "-"] for m in red["maquinas"]])
    tabla(t("Rutas", "Routes"), t("destino|sale por|vale en", "destination|goes through|valid in").split("|"), [[r["destino"], r["sale_por"], ", ".join(r["subredes"])] for r in red["rutas"]])
    tabla(t("Reglas", "Rules"), t("id|sentido|prioridad|acción|aplica a|otra punta|puertos|nota", "id|direction|priority|action|applies to|other end|ports|note").split("|"),
          [[r["id"], sentido[r["sentido"]], r["prioridad"], t(r["accion"], {"permitir": "allow", "rechazar": "reject"}[r["accion"]]), r["aplica_a"], r["otra_punta"], r["puertos"] if r["puertos"] == "todos" else ", ".join(map(str, r["puertos"])), r.get("nota", "")] for r in red["reglas"]])
    tabla(t("Conexiones", "Connections"), t("id|desde|hacia|puerto", "id|from|to|port").split("|"), [[c["id"], c["desde"], c["hacia"], c["puerto"]] for c in red["conexiones"]])


def principal(args):
    if args and args[0] == "preparar" and args[1:] in ([], ["es"], ["en"]):
        preparar(args[1] if args[1:] else "es")
    elif len(args) == 2 and args[0] == "ver":
        ver(leer_red(args[1]))
    elif len(args) >= 2 and args[0] == "correr":
        red, modulo = y_si(leer_red(args[1]), args[2:], args[1]), cargar()
        for c in red["conexiones"]:
            print(renglon(c["id"], c["desde"], c["hacia"], c["puerto"], respuesta(modulo, red, c["desde"], c["hacia"], c["puerto"])))
    elif len(args) >= 5 and args[0] == "probar" and args[4].isdigit():
        if not 0 < int(args[4]) < 65536:
            raise Aviso(t("El puerto es un número de 1 a 65535.", "The port is a number from 1 to 65535."))
        red, modulo = y_si(leer_red(args[1]), args[5:], args[1]), cargar()
        print(renglon("", args[2], args[3], int(args[4]), respuesta(modulo, red, args[2], args[3], int(args[4]))).strip())
    else:
        raise Aviso(__doc__.strip())


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        principal(sys.argv[1:])
    except Aviso as aviso:
        sys.exit(str(aviso))
