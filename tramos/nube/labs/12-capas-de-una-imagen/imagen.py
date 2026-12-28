#!/usr/bin/env python3
"""Prepara la práctica y abre las imágenes de trabajo/. IMAGEN es calafate, faro, curtiembre o una que armaste.

    python3 imagen.py preparar [en]
    python3 imagen.py seguir IMAGEN            del índice al manifiesto, y de ahí a la configuración y las capas
    python3 imagen.py capas IMAGEN             qué archivos trae cada capa, con sus marcas
    python3 imagen.py leer IMAGEN CAPA RUTA    lo que dice un archivo de una capa
    python3 imagen.py config IMAGEN            la configuración
    python3 imagen.py ver IMAGEN               qué se ve al final (usa tu programa)
    python3 imagen.py digests IMAGEN           cada digest, vuelto a calcular (usa tu programa)
    python3 imagen.py buscar IMAGEN TEXTO      en qué capas y en qué parte de la configuración está (usa tu programa)
    python3 imagen.py alterar                  crea alterada y rehecha, con una letra cambiada
    python3 imagen.py armar NOMBRE             uno, dos o tres, de recetas/; corregida, de trabajo/Dockerfile
"""
import importlib.util
import json
import re
import shutil
import sys
import traceback

from piezas import AQUI, TRABAJO, Aviso, Imagen, armar, guardar_imagen, hacer_tar, t

FUNCIONES = ("digest", "tapar", "aplicar", "buscar")
CALAFATE = ["etc/version-base", "srv/app/catalogo.clave", "srv/app/config.ini", "srv/app/ejemplos/dos.txt", "srv/app/ejemplos/uno.txt", "srv/app/ejemplos-es.txt", "srv/app/indice.json", "srv/app/leeme.txt", "srv/app/servidor.py", "usr/bin/bajar-catalogo"]
FARO = ["etc/version-base", "opt/turnos/app.py", "opt/turnos/correo.conf", "opt/turnos/ejemplo.env", "opt/turnos/plantillas/aviso.html", "opt/turnos/plantillas/entrada.html", "opt/turnos/plantillas/grupo.html", "opt/turnos/plantillas/visita.html"]
TABLAS = {"vista": ((("archivo", "se_ve", "capa", "explicacion"), ("file", "visible", "layer", "explanation")), CALAFATE),
          "recetas": ((("receta", "en_capa", "en_configuracion", "explicacion"), ("recipe", "in_layer", "in_config", "explanation")), ["uno", "dos", "tres"]),
          "faro": ((("archivo", "se_ve", "capa", "clave_en", "explicacion"), ("file", "visible", "layer", "key_in", "explanation")), FARO + ["configuracion"])}
INGLES = {"manifiesto": "manifest", "configuracion": "config", "capa": "layer"}


def decir(parte):
    """capa 2, manifiesto o configuracion, en el idioma de la práctica."""
    nombre, _, numero = parte.partition(" ")
    return t(parte, f"{INGLES[nombre]} {numero}".strip())


def preparar(lengua):
    if TRABAJO.exists():
        raise Aviso(t("trabajo/ ya existe. Seguí con esos archivos, o cambiale el nombre para empezar de nuevo.", "trabajo/ already exists. Carry on with those files, or rename it to start again."))
    TRABAJO.mkdir()
    (TRABAJO / "idioma.txt").write_text(lengua + "\n", encoding="utf-8")
    shutil.copyfile(AQUI / "inicial" / ("aplicar.en.py" if lengua == "en" else "aplicar.py"), TRABAJO / "aplicar.py")
    shutil.copyfile(AQUI / "sitio" / "Dockerfile", TRABAJO / "Dockerfile")
    for nombre, (columnas, filas) in TABLAS.items():
        renglones = [",".join(columnas[lengua == "en"])] + [f + "," * (len(columnas[0]) - 1) for f in filas]
        (TRABAJO / f"{nombre}.csv").write_text("\n".join(renglones) + "\n", encoding="utf-8")
    armar(AQUI / "sitio" / "Dockerfile", "calafate")
    for caso in ("faro", "curtiembre"):
        crear(caso)
    print(t("Listo: trabajo/ tiene las imágenes calafate, faro y curtiembre, y aplicar.py, Dockerfile, vista.csv, recetas.csv y faro.csv.",
            "Done: trabajo/ has the images calafate, faro and curtiembre, and aplicar.py, Dockerfile, vista.csv, recetas.csv and faro.csv."))


def crear(caso):
    datos = json.loads((AQUI / caso / "imagen.json").read_text(encoding="utf-8"))
    tares = [hacer_tar({r: c.encode("utf-8") for r, c in capa.items()}) for capa in datos["capas"]]
    guardar_imagen(caso, tares, {"config": datos["config"], "history": datos["history"]}, datos["etiqueta"])


def cargar(archivo=TRABAJO / "aplicar.py"):
    if not archivo.is_file():
        raise Aviso(t("No encuentro trabajo/aplicar.py. Corré: python3 imagen.py preparar", "I can't find trabajo/aplicar.py. Run: python3 imagen.py preparar en"))
    espec = importlib.util.spec_from_file_location("aplicar", archivo)
    modulo = importlib.util.module_from_spec(espec)
    try:
        espec.loader.exec_module(modulo)
    except Exception as error:
        raise Aviso(t(f"trabajo/aplicar.py no se puede cargar: {error}", f"trabajo/aplicar.py can't be loaded: {error}"))
    for funcion in FUNCIONES:
        if not callable(getattr(modulo, funcion, None)):
            raise Aviso(t(f"En trabajo/aplicar.py falta la función {funcion}.", f"The function {funcion} is missing from trabajo/aplicar.py."))
    return modulo


def llamar(funcion, *datos):
    """Llama a una función tuya y traduce lo que salga mal."""
    try:
        return funcion(*datos)
    except NotImplementedError:
        quedan = ", ".join(re.findall(r'^ *raise NotImplementedError\("(?:hueco|gap) (\d)"', (TRABAJO / "aplicar.py").read_text(encoding="utf-8"), re.M))
        raise Aviso(t(f"Falta completar el hueco {quedan} en trabajo/aplicar.py.", f"Gap {quedan} in trabajo/aplicar.py still has to be completed."))
    except Exception as error:
        renglon = [m.lineno for m in traceback.extract_tb(error.__traceback__) if m.filename.endswith("aplicar.py")]
        raise Aviso(t(f"Tu programa se cortó en el renglón {renglon[-1] if renglon else '?'} de aplicar.py: {type(error).__name__}: {error}",
                      f"Your program stopped at line {renglon[-1] if renglon else '?'} of aplicar.py: {type(error).__name__}: {error}"))


def seguir(nombre):
    imagen = Imagen(nombre)
    print(f"index.json: {imagen.etiqueta}")
    for parte, digest, datos in imagen.blobs:
        print(f"{'  ' if parte == 'manifiesto' else '    '}{decir(parte):<16}{digest}  {len(datos)} bytes")


def capas(nombre):
    for n, capa in enumerate(Imagen(nombre).capas, 1):
        print(decir(f"capa {n}"))
        for ruta in capa:
            print(f"    {ruta}")


def leer(nombre, numero, ruta):
    imagen = Imagen(nombre)
    if not numero.isdigit() or not 1 <= int(numero) <= len(imagen.capas):
        raise Aviso(t(f"La capa va de 1 a {len(imagen.capas)}.", f"The layer goes from 1 to {len(imagen.capas)}."))
    capa = imagen.capas[int(numero) - 1]
    if ruta.strip("/") not in capa:
        raise Aviso(t(f"La capa {numero} no trae {ruta}. Trae: {', '.join(capa)}.", f"Layer {numero} doesn't have {ruta}. It has: {', '.join(capa)}."))
    print(capa[ruta.strip("/")].decode("utf-8", "replace").rstrip("\n"))


def config(nombre):
    datos = Imagen(nombre).config
    print("config")
    for clave, valor in datos.get("config", {}).items():
        for v in valor if isinstance(valor, list) and clave == "Env" else [valor]:
            print(f"    {clave}: {json.dumps(v, ensure_ascii=False) if isinstance(v, list) else v}")
    print("history")
    for paso in datos.get("history", []):
        print(f"    {paso['created_by']}" + (t("   (sin capa)", "   (no layer)") if paso.get("empty_layer") else ""))


def ver(nombre):
    imagen, modulo = Imagen(nombre), cargar()
    vista = llamar(modulo.aplicar, imagen.capas)
    if not isinstance(vista, dict):
        raise Aviso(t("aplicar tiene que devolver el diccionario vista.", "aplicar has to return the dictionary vista."))
    for ruta in sorted(vista):
        print(f"{decir(f'capa {vista[ruta]}')}   {ruta}")


def digests(nombre):
    imagen, modulo = Imagen(nombre), cargar()
    for parte, digest, datos in imagen.blobs:
        calculado = llamar(modulo.digest, datos)
        print(f"{decir(parte):<16}{t('dice', 'says')} {digest[:19]}…  {t('da', 'gives')} {str(calculado)[:19]}…  {t('igual', 'same') if calculado == digest else t('DISTINTO', 'DIFFERENT')}")


def en_config(datos, texto, lugar=""):
    """Las partes de la configuración que contienen ese texto: config.Env[1], history[2].created_by"""
    if isinstance(datos, dict):
        return [x for k, v in datos.items() for x in en_config(v, texto, f"{lugar}.{k}".strip("."))]
    if isinstance(datos, list):
        return [x for n, v in enumerate(datos) for x in en_config(v, texto, f"{lugar}[{n}]")]
    return [lugar] if texto in str(datos) else []


def buscar(nombre, texto):
    if not texto:
        raise Aviso(t("Falta el texto que buscás.", "The text you are looking for is missing."))
    imagen, modulo = Imagen(nombre), cargar()
    try:
        hallados = [t(f"en la capa {n}: {ruta}", f"in layer {n}: {ruta}") for n, ruta in llamar(modulo.buscar, imagen.capas, texto.encode("utf-8"))]
    except (TypeError, ValueError):
        raise Aviso(t("buscar tiene que devolver una lista de (número de capa, ruta).", "buscar has to return a list of (layer number, path)."))
    hallados += [t(f"en la configuración: {lugar}", f"in the config: {lugar}") for lugar in en_config(imagen.config, texto)]
    print("\n".join(hallados) or t("no está en ninguna capa ni en la configuración", "it isn't in any layer or in the config"))


def alterar():
    """alterada: una letra cambiada y nada más. rehecha: la misma letra, y todos los digests vueltos a escribir."""
    imagen = Imagen("calafate")
    vieja, nueva = b"Cuentos del faro", b"Cuentos del foro"
    numero = next(n for n, datos in enumerate(imagen.tares) if vieja in datos)
    tares = [datos.replace(vieja, nueva) for datos in imagen.tares]
    destino = TRABAJO / "alterada"
    if destino.exists():
        shutil.rmtree(destino)
    shutil.copytree(TRABAJO / "calafate", destino)
    (destino / "blobs" / imagen.blobs[numero + 2][1].replace(":", "/")).write_bytes(tares[numero])
    guardar_imagen("rehecha", tares, {k: v for k, v in imagen.config.items() if k not in ("architecture", "os", "rootfs")}, imagen.etiqueta)
    print(t(f"Listo: en alterada y en rehecha, la capa {numero + 1} dice «{nueva.decode()}» donde decía «{vieja.decode()}».",
            f"Done: in alterada and in rehecha, layer {numero + 1} says “{nueva.decode()}” where it said “{vieja.decode()}”."))


def armar_por_nombre(nombre):
    if nombre not in ("uno", "dos", "tres", "corregida"):
        raise Aviso(t("Se pueden armar: uno, dos, tres y corregida.", "You can build: uno, dos, tres and corregida."))
    armar(TRABAJO / "Dockerfile" if nombre == "corregida" else AQUI / "recetas" / f"{nombre}.Dockerfile", nombre)
    print(t(f"Listo: trabajo/{nombre}, con {len(Imagen(nombre).capas)} capas.", f"Done: trabajo/{nombre}, with {len(Imagen(nombre).capas)} layers."))


ORDENES = {"seguir": (seguir, 1), "capas": (capas, 1), "leer": (leer, 3), "config": (config, 1), "ver": (ver, 1), "digests": (digests, 1), "buscar": (buscar, 2), "alterar": (alterar, 0), "armar": (armar_por_nombre, 1)}


def principal(args):
    if args[:1] == ["preparar"] and args[1:] in ([], ["es"], ["en"]):
        preparar(args[1] if args[1:] else "es")
    elif args and args[0] in ORDENES and len(args) == ORDENES[args[0]][1] + 1:
        ORDENES[args[0]][0](*args[1:])
    else:
        raise Aviso(__doc__.strip())


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        principal(sys.argv[1:])
    except Aviso as aviso:
        sys.exit(str(aviso))
