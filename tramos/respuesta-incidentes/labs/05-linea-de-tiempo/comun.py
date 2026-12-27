"""Lo que usan preparar.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import hashlib
import io
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO, IMAGEN = AQUI / "trabajo", AQUI / "imagen"
ORIGINAL, COPIA = TRABAJO / "original.img", TRABAJO / "copia.img"
COLUMNAS = ["numero", "hora", "hecho", "fuente", "cita", "se_deduce", "falta"]
FICHA = ["ruta", "inodo", "sha256", "guardado_en", "por_que", "no_se_sabe"]
PREGUNTA = ["se_puede", "respuesta", "renglones", "haria_falta"]
REGISTROS = ["/var/log/auth.log", "/var/log/dpkg.log", "/var/log/cron.log"]
HISTORIAL = "/home/turno/.bash_history"
RENGLONES, PREGUNTAS, DE_FECHAS = 10, 5, 3
SI, NO = {"si", "s", "yes", "y"}, {"no", "n"}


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


def si_no(valor):
    """True, False o None si no es ninguna de las dos. Vale «no se puede»."""
    palabra = simple(valor).replace(",", " ").strip(" .;").split(" ")[0]
    return True if palabra in SI else False if palabra in NO else None


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def sha_publicado():
    return (IMAGEN / "cabina.sha256").read_text(encoding="ascii").split()[0]


def texto_de(nombre):
    ruta = TRABAJO / nombre
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}. Lo crea preparar.py.", f"I can't find trabajo/{nombre}. preparar.py creates it."))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{nombre} is not saved as UTF-8. Save it again with that option."))


def leer_campos(renglones, campos, donde):
    """{campo: valor} de renglones «campo: valor». Lo que sigue sin campo se suma al anterior."""
    datos, ultimo = {}, None
    for renglon in renglones:
        if renglon.lstrip().startswith("#") or not renglon.strip():
            continue
        clave, dos_puntos, valor = renglon.partition(":")
        clave = simple(clave).replace(" ", "_")
        if dos_puntos and clave in campos:
            if clave in datos:
                raise Aviso(t(f"{donde}: «{clave}» está dos veces.", f"{donde}: “{clave}” appears twice."))
            datos[clave], ultimo = valor.strip(), clave
        elif ultimo:
            datos[ultimo] = f"{datos[ultimo]} {renglon.strip()}".strip()
    for campo in campos:
        if campo not in datos:
            raise Aviso(t(f"{donde}: falta el renglón «{campo}:».", f"{donde}: the line “{campo}:” is missing."))
    return datos


def leer_preguntas():
    """{número: campos}, de bloques que empiezan con [1], [2]…"""
    bloques, actual = {}, None
    for renglon in texto_de("preguntas.txt").splitlines():
        marca = renglon.strip()
        if marca.startswith("[") and marca.endswith("]") and marca[1:-1].strip().isdigit():
            actual = bloques.setdefault(int(marca[1:-1]), [])
        elif actual is not None:
            actual.append(renglon)
    for n in range(1, PREGUNTAS + 1):
        if n not in bloques:
            raise Aviso(t(f"preguntas.txt: falta el bloque [{n}].", f"preguntas.txt: block [{n}] is missing."))
    return {n: leer_campos(bloques[n], PREGUNTA, f"preguntas.txt [{n}]") for n in range(1, PREGUNTAS + 1)}


def leer_linea():
    """Las filas de linea.csv que tienen algo escrito. Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = texto_de("linea.csv").strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or [simple(c) for c in filas[0]] != COLUMNAS:
        raise Aviso(t("El primer renglón de linea.csv tiene que ser: ", "The first line of linea.csv has to be: ") + ",".join(COLUMNAS))
    tabla, vistos = [], set()
    for fila in filas[1:]:
        if len(fila) != len(COLUMNAS):
            raise Aviso(t(f"El renglón «{fila[0]}» tiene {len(fila)} columnas y tienen que ser {len(COLUMNAS)}. Un texto con comas va entre comillas dobles.",
                          f"Line “{fila[0]}” has {len(fila)} columns and there must be {len(COLUMNAS)}. A text with commas goes in double quotes."))
        datos = {c: v.strip() for c, v in zip(COLUMNAS, fila)}
        if not datos["numero"].isdigit() or datos["numero"] in vistos:
            raise Aviso(t(f"«{datos['numero']}» en la columna numero: va un número distinto por renglón.", f"“{datos['numero']}” in the numero column: each line takes a different number."))
        vistos.add(datos["numero"])
        if any(v for c, v in datos.items() if c != "numero"):
            tabla.append(datos)
    return tabla
