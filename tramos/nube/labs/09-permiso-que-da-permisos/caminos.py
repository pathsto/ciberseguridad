#!/usr/bin/env python3
"""Prepara la práctica y corre tu recorrido. CARPETA es red, parque, astillero o trabajo.

    python3 caminos.py preparar [en]
    python3 caminos.py lineas CARPETA          las identidades y sus líneas, en corto
    python3 caminos.py tabla CARPETA           quién llega a los datos que se cuidan, y por qué pasos
    python3 caminos.py ver CARPETA IDENTIDAD   a quién llega una identidad y qué líneas gana
    python3 caminos.py flechas CARPETA         todas las flechas, para comparar dibujos
"""
import importlib.util
import re
import shutil
import sys
import traceback

from piezas import AQUI, CUALQUIERA, TRABAJO, Aviso, identidades, leer_nube, lista, puede_escribir, puntos_de_partida, t

FUNCIONES = ("puede_maquina", "pasos_desde", "recorrer", "camino_a")
INGLES = {"tomar": "take", "abrir": "open", "clave": "key", "maquina": "machine", "escribir": "write", CUALQUIERA: "any permission"}
LLEGA = (("identidad", "llega", "camino", "explicacion"), ("identity", "reaches", "path", "explanation"))
TABLAS = {"dibujo": ((("desde", "paso", "hacia", "lineas"), ("from", "step", "to", "lines")), []),
          "llega": (LLEGA, ["user/celia", "user/nahuel", "user/marga", "user/teo", "user/carteleria", "role/publicar-sitio", "role/catalogo-web", "role/copias", "role/asistente-consultas"]),
          "parque": (LLEGA, ["user/pablo", "user/olivia", "user/ramon", "role/asistente-parque", "role/archivo"])}


def preparar(lengua):
    if TRABAJO.exists():
        raise Aviso(t("trabajo/ ya existe. Seguí con esos archivos, o cambiale el nombre para empezar de nuevo.", "trabajo/ already exists. Carry on with those files, or rename it to start again."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    shutil.copyfile(AQUI / "inicial" / ("recorrido.en.py" if lengua == "en" else "recorrido.py"), TRABAJO / "recorrido.py")
    shutil.copyfile(AQUI / "red" / "nube.json", TRABAJO / "nube.json")
    for nombre, (columnas, filas) in TABLAS.items():
        renglones = [",".join(columnas[lengua == "en"])] + [f"{f},,," for f in filas]
        (TRABAJO / f"{nombre}.csv").write_text("\n".join(renglones) + "\n", encoding="utf-8")
    print(t("Listo: trabajo/ tiene recorrido.py, nube.json, dibujo.csv, llega.csv y parque.csv.", "Done: trabajo/ has recorrido.py, nube.json, dibujo.csv, llega.csv and parque.csv."))


def cargar(archivo=TRABAJO / "recorrido.py"):
    if not archivo.is_file():
        raise Aviso(t("No encuentro trabajo/recorrido.py. Corré: python3 caminos.py preparar", "I can't find trabajo/recorrido.py. Run: python3 caminos.py preparar en"))
    espec = importlib.util.spec_from_file_location("recorrido", archivo)
    modulo = importlib.util.module_from_spec(espec)
    try:
        espec.loader.exec_module(modulo)
    except Exception as error:
        raise Aviso(t(f"trabajo/recorrido.py no se puede cargar: {error}", f"trabajo/recorrido.py can't be loaded: {error}"))
    for funcion in FUNCIONES:
        if not callable(getattr(modulo, funcion, None)):
            raise Aviso(t(f"En trabajo/recorrido.py falta la función {funcion}.", f"The function {funcion} is missing from trabajo/recorrido.py."))
    return modulo


def llamar(funcion, nube, *datos):
    """Llama a una función tuya, con el contador en cero, y traduce lo que salga mal."""
    nube.pop("_vueltas", None)
    try:
        return funcion(nube, *datos)
    except Aviso:
        raise
    except NotImplementedError:
        quedan = ", ".join(re.findall(r'^ *raise NotImplementedError\("(?:hueco|gap) (\d)"', (TRABAJO / "recorrido.py").read_text(encoding="utf-8"), re.M))
        raise Aviso(t(f"Falta completar el hueco {quedan} en trabajo/recorrido.py.", f"Gap {quedan} in trabajo/recorrido.py still has to be completed."))
    except Exception as error:
        renglon = [m.lineno for m in traceback.extract_tb(error.__traceback__) if m.filename.endswith("recorrido.py")]
        raise Aviso(t(f"Tu programa se cortó en el renglón {renglon[-1] if renglon else '?'} de recorrido.py: {type(error).__name__}: {error}",
                      f"Your program stopped at line {renglon[-1] if renglon else '?'} of recorrido.py: {type(error).__name__}: {error}"))
    finally:
        nube.pop("_vueltas", None)


def decir(palabra):
    return t(palabra, INGLES.get(palabra, palabra))


def en_texto(pasos):
    """user/teo --tomar--> role/mantenimiento, role/mantenimiento --escribir--> cualquier permiso"""
    try:
        return ", ".join(f"{desde} --{decir(paso)}--> {decir(hacia)}" for desde, paso, hacia in pasos)
    except (TypeError, ValueError):
        raise Aviso(t(f"Un camino es una lista de pasos (desde, paso, hacia). Tu programa dio: {pasos!r}", f"A path is a list of steps (from, step, to). Your program gave: {pasos!r}"))


def corto(valor):
    """El final de un arn: user/*, red-calafate-sitio/*"""
    return ", ".join(v.split(":", 5)[-1] for v in lista(valor))


def mostrar_linea(linea):
    condicion = "; ".join(f"{clave} {operador} {corto(valor)}" for operador, pares in linea.get("Condition", {}).items() for clave, valor in pares.items())
    return f"{linea['Sid']}: {linea['Effect']} {', '.join(lista(linea['Action']))} -> {corto(linea['Resource'])}" + (f"  [{condicion}]" if condicion else "")


def lineas(carpeta):
    nube = leer_nube(carpeta)
    for quien, partes in nube["identidades"].items():
        print(quien)
        for linea in partes.get("confianza", []):
            print(f"    {t('confianza', 'trust')} {linea['Sid']}: {corto([v for valor in linea['Principal'].values() for v in lista(valor)])}")
        for linea in partes.get("permisos", []):
            print("    " + mostrar_linea(linea))


def tabla(carpeta):
    nube, modulo = leer_nube(carpeta), cargar()
    datos = nube["datos"]
    print(t("Quién llega a ", "Who reaches ") + corto(datos["Resource"]))
    for quien in puntos_de_partida(nube):
        pasos = llamar(modulo.camino_a, nube, quien, datos["Action"], datos["Resource"])
        print(f"  {quien:<26}" + ("no" if pasos is None else en_texto(pasos) if pasos else t("directo", "directly")))


def ver(carpeta, quien):
    nube, modulo = leer_nube(carpeta), cargar()
    if quien not in nube["identidades"]:
        raise Aviso(t(f"En {carpeta}/ no está {quien}. Las que hay: {', '.join(nube['identidades'])}.", f"{quien} isn't in {carpeta}/. The ones there are: {', '.join(nube['identidades'])}."))
    caminos = llamar(modulo.recorrer, nube, quien)
    if not isinstance(caminos, dict):
        raise Aviso(t("recorrer tiene que devolver el diccionario caminos.", "recorrer has to return the dictionary caminos."))
    for otra, pasos in caminos.items():
        print(f"{otra}: {en_texto(pasos) or t('es quien empieza', 'the one that starts')}")
        for linea in nube["identidades"].get(otra, {}).get("permisos", []):
            print("    " + mostrar_linea(linea))


def flechas(carpeta):
    nube, modulo = leer_nube(carpeta), cargar()
    for quien in identidades(nube):
        if puede_escribir(nube, quien, quien):
            print(en_texto([(quien, "escribir", CUALQUIERA)]))
            if quien == "user/nahuel":
                continue  # ya llega a todo: sus otras flechas no suman
        for paso, hacia in llamar(modulo.pasos_desde, nube, quien):
            print(en_texto([(quien, paso, hacia)]))
            if puede_escribir(nube, quien, hacia):
                print(en_texto([(quien, "escribir", CUALQUIERA)]) + t(f"   (le escribe los permisos a {hacia})", f"   (it writes the permissions of {hacia})"))


def principal(args):
    if args[:1] == ["preparar"] and args[1:] in ([], ["es"], ["en"]):
        preparar(args[1] if args[1:] else "es")
    elif len(args) == 2 and args[0] in ("lineas", "tabla", "flechas"):
        {"lineas": lineas, "tabla": tabla, "flechas": flechas}[args[0]](args[1])
    elif len(args) == 3 and args[0] == "ver":
        ver(args[1], args[2])
    else:
        raise Aviso(__doc__.strip())


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        principal(sys.argv[1:])
    except Aviso as aviso:
        sys.exit(str(aviso))
