#!/usr/bin/env python3
"""Prepara la práctica y muestra un registro.

    python3 registro.py preparar [en]
    python3 registro.py lista CARPETA [--sin-sesion]     CARPETA: red, museo o taller
    python3 registro.py ver CARPETA EVENTO [--sin-sesion]
    python3 registro.py buscar CARPETA                   corre tus dos búsquedas
"""
import importlib.util
import json
import re
import shutil
import sys
import traceback

from piezas import AQUI, TRABAJO, Aviso, leer_registro, nombre_corto, sin_sesion, t

FUNCIONES = ("salio_bien", "cambios_de_politica", "registros_apagados")
TABLAS = {
    "linea": (("evento", "hora", "quien", "desde", "que", "resultado", "campo"), ("event", "time", "who", "from", "what", "result", "field"), 0),
    "ocho": (("afirmacion", "veredicto", "evento", "campo", "falta", "explicacion"), ("statement", "verdict", "event", "field", "missing", "explanation"), 8),
    "casos": (("busqueda", "evento", "previsto", "porque", "explicacion"), ("search", "event", "predicted", "why", "explanation"), 0),
    "museo": (("afirmacion", "veredicto", "evento", "campo", "falta", "explicacion"), ("statement", "verdict", "event", "field", "missing", "explanation"), 5),
}


def preparar(lengua):
    if TRABAJO.exists():
        raise Aviso(t("trabajo/ ya existe. Seguí con esos archivos, o cambiale el nombre para empezar de nuevo.", "trabajo/ already exists. Carry on with those files, or rename it to start again."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    shutil.copy(AQUI / f"inicial/busquedas{'.en' if lengua == 'en' else ''}.py", TRABAJO / "busquedas.py")
    for nombre, (es, en, filas) in TABLAS.items():
        columnas = en if lengua == "en" else es
        renglones = [",".join(columnas)] + [f"{n}{',' * (len(columnas) - 1)}" for n in range(1, filas + 1)]
        (TRABAJO / f"{nombre}.csv").write_text("\n".join(renglones) + "\n", encoding="utf-8")
    print(t("Listo: trabajo/ tiene busquedas.py y cuatro tablas: linea, ocho, casos y museo.", "Done: trabajo/ has busquedas.py and four tables: linea, ocho, casos and museo."))


def cargar():
    """Carga trabajo/busquedas.py."""
    archivo = TRABAJO / "busquedas.py"
    if not archivo.is_file():
        raise Aviso(t("No encuentro trabajo/busquedas.py. Corré: python3 registro.py preparar", "I can't find trabajo/busquedas.py. Run: python3 registro.py preparar en"))
    espec = importlib.util.spec_from_file_location("busquedas", archivo)
    modulo = importlib.util.module_from_spec(espec)
    try:
        espec.loader.exec_module(modulo)
    except Exception as error:
        raise Aviso(t(f"trabajo/busquedas.py no se puede cargar: {error}", f"trabajo/busquedas.py can't be loaded: {error}"))
    for funcion in FUNCIONES:
        if not callable(getattr(modulo, funcion, None)):
            raise Aviso(t(f"En trabajo/busquedas.py falta la función {funcion}.", f"The function {funcion} is missing from trabajo/busquedas.py."))
    return modulo


def llamar(funcion, dato):
    """Llama a una función tuya y traduce lo que salga mal."""
    try:
        respuesta = funcion(json.loads(json.dumps(dato)))
        return respuesta if isinstance(respuesta, bool) or respuesta is None else list(respuesta)
    except NotImplementedError:
        quedan = ", ".join(re.findall(r'^ *raise NotImplementedError\("(?:hueco|gap) (\d)"', (TRABAJO / "busquedas.py").read_text(encoding="utf-8"), re.M))
        raise Aviso(t(f"Falta completar el hueco {quedan} en trabajo/busquedas.py.", f"Gap {quedan} in trabajo/busquedas.py still has to be completed."))
    except Exception as error:
        renglon = [m.lineno for m in traceback.extract_tb(error.__traceback__) if m.filename.endswith("busquedas.py")]
        raise Aviso(t(f"Tu programa se cortó en el renglón {renglon[-1] if renglon else '?'} de busquedas.py: {type(error).__name__}: {error}",
                      f"Your program stopped at line {renglon[-1] if renglon else '?'} of busquedas.py: {type(error).__name__}: {error}"))


def encontrados(modulo, funcion, eventos):
    """Los eventID que devuelve una búsqueda, ordenados."""
    respuesta = llamar(getattr(modulo, funcion), eventos)
    if not isinstance(respuesta, list) or not all(isinstance(e, dict) and "eventID" in e for e in respuesta):
        raise Aviso(t(f"{funcion} tiene que devolver una lista con los eventos encontrados, enteros. Si no hay ninguno, la lista vacía.",
                      f"{funcion} has to return a list with the events it found, whole. If there are none, the empty list."))
    return sorted(e["eventID"] for e in respuesta)


def renglon(evento):
    return f"{evento['eventID']}  {evento['eventTime'][11:19]}  {evento['eventName']:<28}{nombre_corto(evento)}"


def buscar(carpeta):
    eventos, modulo = leer_registro(carpeta), cargar()
    for funcion in FUNCIONES[1:]:
        ids = encontrados(modulo, funcion, eventos)
        print(f"{funcion}: {len(ids)}")
        for evento in sorted((e for e in eventos if e["eventID"] in ids), key=lambda e: e["eventTime"]):
            print("  " + renglon(evento))


def principal(args):
    tapar = "--sin-sesion" in args
    args = [a for a in args if a != "--sin-sesion"]
    if args and args[0] == "preparar" and args[1:] in ([], ["es"], ["en"]) and not tapar:
        preparar(args[1] if args[1:] else "es")
    elif len(args) == 2 and args[0] == "lista":
        for evento in leer_registro(args[1]):
            print(renglon(sin_sesion(evento) if tapar else evento))
    elif len(args) == 3 and args[0] == "ver":
        for evento in leer_registro(args[1]):
            if evento["eventID"] == args[2].lower():
                print(json.dumps(sin_sesion(evento) if tapar else evento, indent=2, ensure_ascii=False))
                return
        raise Aviso(t(f"En {args[1]}/ no hay ningún evento {args[2]}.", f"There is no event {args[2]} in {args[1]}/."))
    elif len(args) == 2 and args[0] == "buscar" and not tapar:
        buscar(args[1])
    else:
        raise Aviso(__doc__.strip())


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        principal(sys.argv[1:])
    except Aviso as aviso:
        sys.exit(str(aviso))
