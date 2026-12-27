"""Lo que usan simular.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import io
import re
import unicodedata
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
MEDIDAS = {
    "pausar": ("pausar al agente", "pause the agent"),
    "suspender": ("suspender la cuenta", "suspend the account"),
    "cortar": ("cortar la salida", "cut outbound traffic"),
    "aislar": ("aislar el equipo", "isolate the machine"),
    "apagar": ("apagar en orden", "shut down cleanly"),
    "quitar": ("quitar la corriente", "pull the power"),
}
RASTROS = {
    "conexiones": ("conexiones", "connections"),
    "sesiones": ("sesiones", "sessions"),
    "procesos": ("procesos", "processes"),
    "tmp": ("tmp", "tmp"),
    "registro": ("registro", "log"),
}
# «quitar» y «apagar» se miran antes que «cortar»: «cortar la corriente» y «turn off» son otra cosa.
PALABRAS_MEDIDA = [
    ("apagar", r"apag|shut|switch(ing)? (it )?off|turn(ing)? (it )?off|power(ing)? (it )?(off|down)"),
    ("quitar", r"corriente|desench|power|unplug"),
    ("pausar", r"paus"),
    ("suspender", r"cuenta|account"),  # «la cuenta del agente» es la cuenta; «suspender al agente» es pausarlo
    ("pausar", r"agente?\b"),
    ("suspender", r"suspen"),
    ("aislar", r"aisl|isolat"),
    ("cortar", r"cort|salida|cut|outbound|block"),
]
PALABRAS_RASTRO = [
    ("conexiones", r"conexi|connection"),
    ("sesiones", r"sesi|session"),
    ("procesos", r"proces|programa|program"),
    ("tmp", r"\btmp\b"),
    ("registro", r"registro|\blogs?\b"),
]
COLUMNAS_TABLA = [("medida", "que_frena", "que_sigue", "que_se_pierde", "sin_trabajar", "quien_autoriza", "como_se_vuelve"),
                  ("measure", "what_it_stops", "what_goes_on", "what_is_lost", "without_work", "who_authorises", "how_to_undo")]
COLUMNAS = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
NEGACIONES = set("no ni nada sin salvo excepto menos pero quizas not nor nothing without except but unless maybe".split())
CLAVES = {"espero": "espero", "expect": "espero", "caso": "caso", "case": "caso", "diferencia": "diferencia", "difference": "diferencia"}


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower())
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def leer(nombre):
    ruta = TRABAJO / nombre
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}. Si no lo hiciste, corré: python3 simular.py preparar",
                      f"I can't find trabajo/{nombre}. If you haven't done it, run: python3 simular.py preparar en"))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{nombre} is not saved as UTF-8. Save it again with that option."))


def medida_de(texto):
    for medida, palabras in PALABRAS_MEDIDA:
        if re.search(palabras, simple(texto)):
            return medida
    return None


def rastros_de(texto):
    return {rastro for rastro, palabras in PALABRAS_RASTRO if re.search(palabras, simple(texto))}


def filas_csv(nombre, columnas):
    """Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = leer(nombre).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    cabeza = tuple(simple(c) for c in filas[0]) if filas else ()
    if cabeza not in columnas:
        raise Aviso(t(f"El primer renglón de {nombre} tiene que ser: ", f"The first line of {nombre} has to be: ") + ",".join(columnas[-1 if idioma() == "en" else 0]))
    for i, fila in enumerate(filas[1:], 2):
        if len(fila) != len(cabeza):
            raise Aviso(t(f"El renglón {i} de {nombre} tiene {len(fila)} columnas y tienen que ser {len(cabeza)}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of {nombre} has {len(fila)} columns and there must be {len(cabeza)}. If a text has commas, it goes in double quotes."))
    return [dict(zip(columnas[0], (c.strip() for c in fila))) for fila in filas[1:]]


def lo_que_se_lleva(celda):
    """Los rastros de una celda. Con un «no» o un «menos» en el medio no se puede saber: None."""
    palabras = set(re.findall(r"[a-z]+", celda))
    if palabras & {"todo", "todos", "all", "everything"} and not rastros_de(celda):
        return set(RASTROS)
    if rastros_de(celda):
        return None if palabras & NEGACIONES else rastros_de(celda)
    return set() if palabras & {"nada", "ninguno", "ninguna", "nothing", "none"} else None


def leer_tabla(nombre="tabla.csv"):
    """{medida: fila}, con «se_lleva»: los rastros de la columna que_se_pierde, o None si no se entiende."""
    tabla = {}
    for fila in filas_csv(nombre, COLUMNAS_TABLA):
        medida = medida_de(fila["medida"])
        if not medida or medida in tabla:
            raise Aviso(t(f"tabla.csv: «{fila['medida']}» no es una de las seis medidas, o está repetida.", f"tabla.csv: “{fila['medida']}” is not one of the six measures, or appears twice."))
        fila["se_lleva"] = lo_que_se_lleva(simple(fila["que_se_pierde"]))
        tabla[medida] = fila
    return tabla


def problemas_tabla(tabla):
    salida = []
    for medida, nombres in MEDIDAS.items():
        nombre, fila = t(*nombres), tabla.get(medida)
        if not fila:
            salida.append(t(f"falta el renglón «{nombre}»", f"the line “{nombre}” is missing"))
            continue
        vacias = [c for c, en in zip(*COLUMNAS_TABLA) if not fila[c]]
        if vacias:
            falta = ", ".join(t(c, dict(zip(*COLUMNAS_TABLA))[c]) for c in vacias)
            salida.append(t(f"{nombre}: falta {falta}", f"{nombre}: {falta} is missing"))
        elif fila["se_lleva"] is None:
            salida.append(t(f"{nombre}: en que_se_pierde van solo estos nombres, separados por espacios: {' '.join(RASTROS)}. O «nada»",
                            f"{nombre}: what_is_lost takes only these names, separated by spaces: {' '.join(n for _, n in RASTROS.values())}. Or “nothing”"))
    return salida


def leer_paso(renglon):
    """Un renglón del plan: («medida», cuál), («juntar», rastro), («volver», medida) o («esperar», None)."""
    texto = simple(re.sub(r"^\s*(?:-|\d+\s*[.:)])\s*", "", renglon))
    medida, rastros = medida_de(texto), rastros_de(texto)
    if re.match(r"esper|wait", texto):
        return "esperar", None
    if re.match(r"junt|collect", texto):
        if len(rastros) == 1:
            return "juntar", rastros.pop()
        raise Aviso(t(f"«{renglon}»: se junta una cosa por turno, y es una de estas: {', '.join(RASTROS)}.",
                      f"“{renglon}”: you collect one thing per turn, and it is one of these: {', '.join(n for _, n in RASTROS.values())}."))
    if medida:
        return ("volver" if re.match(r"volv|undo", texto) else "medida"), medida
    raise Aviso(t(f"No entiendo este renglón: {renglon}. Empieza con una medida, con «juntar», con «volver» o con «esperar».",
                  f"I don't understand this line: {renglon}. It starts with a measure, or with “collect”, “undo” or “wait”."))


def leer_planes():
    """{1..5 o «invertido»: {pasos, espero, caso, diferencia}}"""
    planes, actual = {}, None
    for renglon in leer("planes.txt").splitlines():
        renglon = renglon.strip()
        if not renglon or renglon.startswith("#"):
            continue
        titulo = re.fullmatch(r"\[(.+)\]", renglon)
        clave, dos_puntos, valor = renglon.partition(":")
        if titulo:
            nombre = simple(titulo[1])
            numero = re.fullmatch(r"(?:caso|case) ([1-5])", nombre)
            if not numero and nombre not in ("invertido", "reversed"):
                raise Aviso(t(f"No conozco el título [{titulo[1]}].", f"I don't know the title [{titulo[1]}]."))
            cual = int(numero[1]) if numero else "invertido"
            if cual in planes:
                raise Aviso(t(f"El título [{titulo[1]}] está dos veces.", f"The title [{titulo[1]}] appears twice."))
            actual = planes[cual] = {"pasos": [], "espero": "", "caso": "", "diferencia": ""}
        elif actual is None:
            raise Aviso(t(f"Este renglón está antes del primer título: {renglon}", f"This line comes before the first title: {renglon}"))
        elif dos_puntos and simple(clave) in CLAVES:
            actual[CLAVES[simple(clave)]] = valor.strip()
        else:
            actual["pasos"].append(leer_paso(renglon))
    return planes


def hora(valor):
    """2027-06-14T13:00:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}", "%Y-%m-%d %H:%M") if partes else None
    except ValueError:
        return None
