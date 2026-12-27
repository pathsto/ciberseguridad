"""Lo que ya viene hecho para busquedas.py. Se puede leer: no tiene las respuestas."""
import json
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
CARPETAS = ("red", "museo", "taller")


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def leer_registro(carpeta):
    """La lista de eventos de red/, museo/ o taller/, en el orden del archivo."""
    if carpeta not in CARPETAS:
        raise Aviso(t(f"No conozco la carpeta «{carpeta}». Hay tres: {', '.join(CARPETAS)}.", f"I don't know the folder “{carpeta}”. There are three: {', '.join(CARPETAS)}."))
    return json.loads((AQUI / carpeta / "registro.json").read_text(encoding="utf-8"))["Records"]


def archivos_elegidos(evento):
    """En un PutEventSelectors, qué archivos se eligió anotar. Lista vacía: ninguno."""
    elegidos = []
    for selector in evento["requestParameters"]["eventSelectors"]:
        for recurso in selector["dataResources"]:
            elegidos += recurso["values"]
    return elegidos


def sin_sesion(evento):
    """Una copia del evento con el nombre de la sesión tapado."""
    copia = json.loads(json.dumps(evento))
    quien, pedido = copia["userIdentity"], copia["requestParameters"]
    if quien["type"] == "AssumedRole":
        tapado = quien["arn"].rsplit("/", 1)[0] + "/???"
        if "errorMessage" in copia:
            copia["errorMessage"] = copia["errorMessage"].replace(quien["arn"], tapado)
        quien["arn"] = tapado
    if "roleSessionName" in pedido:
        pedido["roleSessionName"] = "???"
    return copia


def nombre_corto(evento):
    """El final del arn, que es lo que cambia: assumed-role/ROL/SESION o user/NOMBRE."""
    quien = evento["userIdentity"]
    return quien["arn"].split(":")[-1] if "arn" in quien else f"accountId: {quien['accountId']}"
