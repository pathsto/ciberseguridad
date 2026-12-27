"""Lo que usan preparar.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import hashlib
import io
import re
import unicodedata
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
ORIGINAL, COPIA, PUBLICADO = TRABAJO / "original.img", TRABAJO / "copia.img", AQUI / "disquete.sha256"
TABLA = ["entrada", "nombre", "tamano", "primer_cluster", "clusters", "ocupados", "prediccion", "coincide"]
BITACORA = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
INFORME = ["archivo_4", "archivo_5", "archivo_6", "quien_los_borro", "leyeron_la_lista"]
BORRADOS = (4, 5, 6)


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


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def publicado():
    return PUBLICADO.read_text(encoding="ascii").split()[0]


def leer(nombre):
    ruta = TRABAJO / nombre
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro trabajo/{nombre}. Lo crea preparar.py.", f"I can't find trabajo/{nombre}. preparar.py creates it."))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{nombre} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{nombre} is not saved as UTF-8. Save it again with that option."))


def filas_csv(nombre, columnas):
    """Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = leer(nombre).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or [simple(c) for c in filas[0]] != columnas:
        raise Aviso(t(f"El primer renglón de {nombre} tiene que ser: ", f"The first line of {nombre} has to be: ") + ",".join(columnas))
    for i, fila in enumerate(filas[1:], 2):
        if len(fila) != len(columnas):
            raise Aviso(t(f"El renglón {i} de {nombre} tiene {len(fila)} columnas y tienen que ser {len(columnas)}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of {nombre} has {len(fila)} columns and there must be {len(columnas)}. If a text has commas, it goes in double quotes."))
    return [dict(zip(columnas, (c.strip() for c in fila))) for fila in filas[1:]]


def leer_campos(nombre, campos):
    """Un archivo de renglones «campo: texto». El texto puede seguir en los renglones de abajo."""
    valores, actual = dict.fromkeys(campos, ""), None
    for renglon in leer(nombre).splitlines():
        clave, dos_puntos, valor = renglon.partition(":")
        if renglon.lstrip().startswith("#"):
            continue
        if dos_puntos and simple(clave) in valores:
            actual = simple(clave)
            valores[actual] = valor.strip()
        elif actual:
            valores[actual] = f"{valores[actual]} {renglon.strip()}".strip()
        elif renglon.strip():
            raise Aviso(t(f"{nombre}: este renglón está antes del primer campo: {renglon}", f"{nombre}: this line comes before the first field: {renglon}"))
    return valores


def hora(valor):
    """2027-09-09T14:00:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}{partes[3] or ':00'}", "%Y-%m-%d %H:%M:%S") if partes else None
    except ValueError:
        return None
