#!/usr/bin/env python3
"""Revisa lo que hay en trabajo/. Tiene las respuestas: abrilo después de terminar.

    python3 revisar.py vista        lo que previste de calafate
    python3 revisar.py programa     los huecos 1 a 4, con capas chicas
    python3 revisar.py recetas      lo que previste de los tres Dockerfile
    python3 revisar.py corregida    arma tu Dockerfile, busca la clave y mira que el sitio esté entero
    python3 revisar.py faro         el caso nuevo
    python3 revisar.py              todo
"""
import csv
import io
import re
import sys

from imagen import CALAFATE, FARO, TABLAS, cargar, en_config, llamar
from piezas import AQUI, CLAVE, INDICE, TRABAJO, Aviso, Imagen, armar, simple, t

VACIOS = {"", "...", "…", "?"}
SI, NO = r"(si|yes|y|s)\b.*", r"(no|n|ningun\w*|none|nowhere)\b.*|-+"
# Dónde queda la clave en cada Dockerfile: en una capa, en la configuración.
RECETAS = {"uno": (True, False), "dos": (False, True), "tres": (False, False)}
CLAVE_FARO = {"opt/turnos/correo.conf": {2}}
problemas = 0


def bien(texto):
    print(f"{t('bien', 'fine')}   {texto}")


def nota(texto):
    print(f"{t('nota', 'note')}   {texto}")


def falla(texto):
    global problemas
    problemas += 1
    print(f"{t('FALLA', 'FAIL')}  {texto}")


def leer_tabla(nombre):
    """Las filas de trabajo/NOMBRE.csv, por su primera columna. Acepta coma o punto y coma."""
    archivo = TRABAJO / f"{nombre}.csv"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}.csv. Corré: python3 imagen.py preparar", f"I can't find trabajo/{nombre}.csv. Run: python3 imagen.py preparar en"))
    try:
        texto = archivo.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre}.csv: guardalo con codificación UTF-8.", f"{nombre}.csv: save it with UTF-8 encoding."))
    es, en = TABLAS[nombre][0]
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or tuple(simple(c) for c in filas[0]) not in (es, en):
        raise Aviso(t(f"El primer renglón de {nombre}.csv tiene que ser: {','.join(es)}", f"The first line of {nombre}.csv has to be: {','.join(en)}"))
    tabla = {}
    for n, fila in enumerate(filas[1:], 2):
        if any(c.strip() for c in fila[len(es):]):
            raise Aviso(t(f"{nombre}.csv, renglón {n}: hay columnas de más. Si un texto lleva comas, va entre comillas dobles.", f"{nombre}.csv, line {n}: there are too many columns. If a text has commas, put it in double quotes."))
        fila = [c.strip() for c in fila] + [""] * len(es)
        tabla[simple(fila[0]).strip("/")] = dict(zip(es, fila))
    return tabla


def si_no(texto):
    """True, False o None si no se entiende."""
    texto = simple(texto)
    if re.fullmatch(SI, texto):
        return True
    return False if re.fullmatch(NO, texto) else None


def numeros(texto):
    return {int(n) for n in re.findall(r"\d+", texto)}


def comparar(nombre, filas, leer, forma):
    """Cada fila contra su respuesta. Una predicción distinta vale si explicaste qué no viste."""
    antes, tabla, explicadas = problemas, leer_tabla(nombre), []
    for fila, esperado in filas.items():
        datos = tabla.get(fila)
        puso = leer(datos) if datos else None
        if puso is None:
            falla(f"{fila}: {forma}")
        elif puso != esperado:
            if simple(datos["explicacion"]) in VACIOS:
                falla(t(f"{fila}: da otra cosa. Dejá tu predicción y escribí en «explicacion» qué no viste", f"{fila}: the result is different. Leave your prediction and write in “explanation” what you missed"))
            else:
                explicadas.append(fila)
    if problemas == antes:
        bien(t(f"las {len(filas)} filas", f"the {len(filas)} rows"))
        if explicadas:
            print("       " + t("Previstas distinto y explicadas: ", "Predicted differently and explained: ") + ", ".join(explicadas))


def leer_vista(datos):
    """(se ve, de qué capa)"""
    ve, capa = si_no(datos["se_ve"]), numeros(datos["capa"])
    if ve is None or (ve and len(capa) != 1):
        return None
    return (True, capa.pop()) if ve else (False, None)


def se_ven(nombre, rutas):
    final = cargar(AQUI / "solucion" / "aplicar.py").aplicar(Imagen(nombre).capas)
    return {r: (True, final[r]) if r in final else (False, None) for r in rutas}


FORMA_VISTA = ("en «se_ve» va sí o no; si es sí, en «capa» va un número", "“visible” takes yes or no; if it is yes, “layer” takes one number")


def vista():
    print(t("Lo que se ve al final en calafate", "What is visible at the end in calafate"))
    comparar("vista", se_ven("calafate", CALAFATE), leer_vista, t(*FORMA_VISTA))


def recetas():
    print(t("Los tres Dockerfile", "The three Dockerfiles"))

    def leer(datos):
        capa = si_no(datos["en_capa"])
        if capa is None and re.search(r"\b2\b", datos["en_capa"]):
            capa = True
        puso = (capa, si_no(datos["en_configuracion"]))
        return None if None in puso else puso
    comparar("recetas", RECETAS, leer, t("en «en_capa» y en «en_configuracion» va sí o no", "“in_layer” and “in_config” take yes or no"))


def capas(*listas):
    """capas(["a", "b/c"], [".wh.a"]): capas de prueba, donde el contenido dice capa y ruta."""
    return [{r: b"" if ".wh." in r else f"{n}:{r}".encode() for r in lista} for n, lista in enumerate(listas, 1)]


TAPAR = [
    ("una marca borra un archivo", "a marker deletes a file", ["a.txt", "b.txt"], ".wh.a.txt"),
    ("adentro de una carpeta, solo el de esa carpeta", "inside a folder, only the one in that folder", ["a.txt", "x/a.txt"], "x/.wh.a.txt"),
    ("si nombra una carpeta, se va todo lo que hay adentro", "if it names a folder, everything inside goes", ["x/a", "x/y/b", "z"], ".wh.x"),
    ("un nombre que solo empieza igual se queda", "a name that only starts the same stays", ["x/a", "xy/a", "x-viejo", "x.txt"], ".wh.x"),
    ("la marca opaca vacía su carpeta", "the opaque marker empties its folder", ["x/a", "x/y/b", "xy/c", "z"], "x/.wh..wh..opq"),
    ("la marca opaca arriba de todo vacía la imagen", "the opaque marker at the very top empties the image", ["a", "x/b"], ".wh..wh..opq"),
    ("si no hay nada que borrar, no pasa nada", "if there is nothing to delete, nothing happens", ["a"], "x/.wh.b"),
]
APLICAR = [
    ("una sola capa", "a single layer", capas(["a", "x/b"])),
    ("la de más arriba reemplaza", "the higher one replaces", capas(["a", "b"], ["a"])),
    ("borrar en la capa siguiente", "deleting in the next layer", capas(["a", "b"], [".wh.a"])),
    ("la marca no se ve", "the marker isn't visible", capas(["a"], ["x/.wh.b", "c"])),
    ("borrar y volver a crear en otra capa", "deleting and creating again in another layer", capas(["a"], [".wh.a"], ["a"])),
    ("una marca no borra lo de su misma capa", "a marker doesn't delete what is in its own layer", capas(["x/a", "x/b"], ["x/c", "x/.wh..wh..opq"])),
    ("borrar y volver a crear en la misma capa", "deleting and creating again in the same layer", capas(["a"], ["a", ".wh.a"])),
    ("una carpeta borrada que vuelve con otra cosa", "a deleted folder that comes back with something else", capas(["x/a", "x/b"], [".wh.x"], ["x/c"])),
    ("una capa no borra lo que trae una posterior", "a layer doesn't delete what a later one brings", capas(["a"], [".wh.b"], ["b"])),
    ("una capa vacía", "an empty layer", capas(["a"], [], ["b"])),
]
BUSCAR = [
    ("en una capa de abajo, tapada", "in a lower layer, covered", [{"a": b"clave=XYZ\n"}, {".wh.a": b""}], b"XYZ"),
    ("reemplazada por otro contenido", "replaced by other content", [{"a": b"XYZ"}, {"a": b"nada"}], b"XYZ"),
    ("dos veces en la misma capa", "twice in the same layer", [{"a": b"XYZ", "b": b"..XYZ..", "c": b"XY"}], b"XYZ"),
    ("en dos capas", "in two layers", [{"a": b"XYZ"}, {"b": b"-"}, {"a": b"XYZ"}], b"XYZ"),
    ("no está", "it isn't there", [{"a": b"xyz"}], b"XYZ"),
]


def programa():
    print(t("Tu programa (huecos 1 a 4)", "Your program (gaps 1 to 4)"))
    antes, tuyo, ref, casos = problemas, cargar(), cargar(AQUI / "solucion" / "aplicar.py"), 0

    def probar(hueco, que, da, espera):
        nonlocal casos
        casos += 1
        if da != espera:
            falla(t(f"hueco {hueco}, {que[0]}: da {mostrar(da)} y va {mostrar(espera)}", f"gap {hueco}, {que[1]}: it gives {mostrar(da)} and it should be {mostrar(espera)}"))

    for que, datos in ((("bytes vacíos", "empty bytes"), b""), (("un texto", "a text"), b"hola\n"), (("bytes que no son texto", "bytes that aren't text"), bytes(range(256)))):
        probar(1, que, llamar(tuyo.digest, datos), ref.digest(datos))
    for es, en, rutas, marca in TAPAR:
        mia, suya = {r: 1 for r in rutas}, {r: 1 for r in rutas}
        llamar(tuyo.tapar, mia, marca)
        ref.tapar(suya, marca)
        probar(2, (es, en), mia, suya)
    tuyo.tapar = ref.tapar  # así el hueco 3 se prueba solo
    for es, en, datos in APLICAR:
        probar(3, (es, en), llamar(tuyo.aplicar, [dict(c) for c in datos]), ref.aplicar(datos))
    for es, en, datos, texto in BUSCAR:
        da = llamar(tuyo.buscar, [dict(c) for c in datos], texto)
        try:
            da = sorted({(n, r) for n, r in da})
        except (TypeError, ValueError):
            pass
        probar(4, (es, en), da, sorted(ref.buscar(datos, texto)))
    if problemas == antes:
        bien(t(f"los {casos} casos dan lo que tienen que dar", f"the {casos} cases give what they should"))


def mostrar(valor):
    texto = repr(valor)
    return texto if len(texto) <= 110 else texto[:107] + "..."


def corregida():
    print(t("La imagen corregida", "The corrected image"))
    antes, ref, clave = problemas, cargar(AQUI / "solucion" / "aplicar.py"), CLAVE.strip()
    armar(TRABAJO / "Dockerfile", "corregida")
    imagen = Imagen("corregida")
    for numero, ruta in ref.buscar(imagen.capas, clave):
        falla(t(f"la clave sigue en la capa {numero}: {ruta}", f"the key is still in layer {numero}: {ruta}"))
    for lugar in en_config(imagen.config, clave.decode()):
        falla(t(f"la clave quedó en la configuración: {lugar}", f"the key was left in the config: {lugar}"))
    if problemas == antes:
        bien(t("la clave no está en ninguna capa ni en la configuración", "the key isn't in any layer or in the config"))
    medio, final = problemas, ref.aplicar(imagen.capas)
    sitio = {f"srv/app/{n}": (AQUI / "sitio" / n).read_bytes() for n in ("servidor.py", "config.ini", "leeme.txt")}
    for ruta, contenido in {**sitio, "srv/app/indice.json": INDICE}.items():
        if ruta not in final:
            falla(t(f"al sitio le falta {ruta}", f"the site is missing {ruta}"))
        elif imagen.capas[final[ruta] - 1][ruta] != contenido:
            falla(t(f"{ruta} no es el del sitio: se ve el de la capa {final[ruta]}", f"{ruta} isn't the site's: the one visible is from layer {final[ruta]}"))
    if not " ".join(imagen.config["config"].get("Cmd", [])).endswith("python3 /srv/app/servidor.py"):
        falla(t("falta el CMD que arranca el sitio", "the CMD that starts the site is missing"))
    if problemas == medio:
        bien(t("el sitio está entero: sus tres archivos, el índice y el CMD", "the site is whole: its three files, the index and the CMD"))
    if problemas == antes and any(r.startswith("srv/app/ejemplos/") for r in final):
        nota(t("la carpeta ejemplos/ de la base todavía se ve. Vale: no tiene que ver con la clave", "the base's ejemplos/ folder is still visible. That's valid: it has nothing to do with the key"))


def faro():
    print(t("El caso del faro", "The lighthouse case"))
    antes, tabla, ven = problemas, leer_tabla("faro"), se_ven("faro", FARO)
    for ruta in FARO + ["configuracion"]:
        datos = tabla.get(ruta) or tabla.get("config" if ruta == "configuracion" else ruta)
        if not datos:
            falla(t(f"falta la fila {ruta}", f"the row {ruta} is missing"))
            continue
        clave = simple(datos["clave_en"])
        if clave in VACIOS:
            falla(t(f"{ruta}: falta «clave_en»", f"{ruta}: “key_in” is missing"))
            continue
        if ruta == "configuracion":
            if si_no(clave) is not False:
                falla(t(f"{ruta}: mirá qué hay en cada valor. ¿Es una clave, o dice dónde buscarla?", f"{ruta}: look at what each value holds. Is it a key, or does it say where to look for it?"))
            continue
        puso = leer_vista(datos)
        if puso is None:
            falla(f"{ruta}: {t(*FORMA_VISTA)}")
        elif puso != ven[ruta]:
            falla(t(f"{ruta}: no es eso lo que se ve al final. Volvé a las marcas", f"{ruta}: that isn't what is visible at the end. Go back to the markers"))
        if (set() if si_no(clave) is False else numeros(clave) or {0}) != CLAVE_FARO.get(ruta, set()):
            falla(t(f"{ruta}: en «clave_en» va el número de cada capa donde ese archivo trae una clave de verdad, o ninguna. Abrilo en cada capa", f"{ruta}: “key_in” takes the number of each layer where that file has a real key, or none. Open it in each layer"))
    if problemas == antes:
        bien(t(f"las {len(FARO) + 1} filas", f"the {len(FARO) + 1} rows"))


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    partes = {"vista": vista, "programa": programa, "recetas": recetas, "corregida": corregida, "faro": faro}
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in partes):
        sys.exit(__doc__.strip())
    try:
        for nombre, parte in partes.items():
            if len(sys.argv) == 1 or nombre == sys.argv[1]:
                parte()
    except Aviso as aviso:
        sys.exit(str(aviso))
    if problemas:
        sys.exit(t(f"Quedan {problemas} por arreglar.", f"{problemas} left to fix."))
    print(t("Listo: no falta nada.", "Done: nothing is missing.") if len(sys.argv) == 1 else t("Bien esta parte.", "This part is fine."))
