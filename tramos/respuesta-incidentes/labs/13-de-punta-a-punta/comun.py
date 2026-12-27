"""Lo que usan incidente.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import hashlib
import io
import json
import re
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
COLUMNAS = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
COLUMNAS_LINEA = ["numero", "hora", "hecho", "fuente", "cita", "se_deduce", "falta"]
TIPOS = {"hecho": "hecho", "fact": "hecho", "decision": "decision", "accion": "accion", "action": "accion", "pregunta": "pregunta", "question": "pregunta"}
EXPEDIENTE = [("entrada", "entry"), ("primer_rastro", "first_trace"), ("lo_que_quedo", "left_behind"), ("agente", "agent"),
              ("credenciales", "credentials"), ("dato_alterado", "altered_record"), ("copia", "backup"), ("operaciones", "operations"),
              ("limpiar_o_reinstalar", "clean_or_reinstall"), ("para_abrir", "to_open"), ("no_se_sabe", "not_known"), ("correcciones", "corrections")]
OPTATIVA = ("borrado", "deleted")
DECISIONES = [("ya-esta", r"ya[- ]esta|already"), ("no-cargar", r"no\b|not\b|do[- ]not|don'?t|leave"), ("dudosa", r"dudos|doubt|pendiente|pending"),
              ("cargar", r"cargar|load|replay")]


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


def leer(ruta):
    ruta = Path(ruta)
    if not TRABAJO.is_dir():
        raise Aviso("Primero prepará un incidente: python3 incidente.py preparar 13 / First prepare an incident: python3 incidente.py preparar 13 en")
    if not ruta.is_file():
        falta = ruta.relative_to(AQUI).as_posix()
        raise Aviso(t(f"No encuentro {falta}. Mirá en el README qué comando lo crea.", f"I can't find {falta}. See in the README which command creates it."))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{ruta.name} is not saved as UTF-8. Save it again with that option."))


def leer_estado():
    leer(TRABAJO / "numero.txt")
    return json.loads(leer(TRABAJO / ".estado.json"))


def guardar_estado(estado):
    (TRABAJO / ".estado.json").write_text(json.dumps(estado), encoding="utf-8")


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def hora(valor):
    """2027-11-08T02:41:10Z, con o sin segundos. Si no es eso, None."""
    for forma in ("%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%MZ"):
        try:
            return datetime.strptime(valor.strip().upper().replace(" ", "T"), forma)
        except ValueError:
            pass
    return None


def mas(valor, minutos):
    """La hora de un texto en UTC, con los minutos que se le suman."""
    return (hora(valor) + timedelta(minutes=minutos)).strftime("%Y-%m-%dT%H:%M:%SZ")


def filas_csv(nombre, columnas):
    """[{columna: valor}]. Acepta coma o punto y coma, que es lo que guardan algunas planillas. Las filas vacías no cuentan."""
    texto = leer(TRABAJO / nombre).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or [simple(c) for c in filas[0]] != list(columnas):
        raise Aviso(t(f"El primer renglón de {nombre} tiene que ser: ", f"The first line of {nombre} has to be: ") + ",".join(columnas))
    for i, fila in enumerate(filas[1:], 2):
        if len(fila) != len(columnas):
            raise Aviso(t(f"El renglón {i} de {nombre} tiene {len(fila)} columnas y tienen que ser {len(columnas)}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of {nombre} has {len(fila)} columns and there must be {len(columnas)}. If a text has commas, it goes in double quotes."))
    return [dict(zip(columnas, (c.strip() for c in fila))) for fila in filas[1:]]


def leer_campos(nombre, campos):
    """Un archivo de renglones «campo: texto». El texto puede seguir en los renglones de abajo."""
    claves = {n: es for es, en in campos for n in (es, en)}
    valores, actual = {es: "" for es, _ in campos}, None
    for renglon in leer(TRABAJO / nombre).splitlines():
        if renglon.lstrip().startswith("#"):
            continue
        clave, dos_puntos, valor = renglon.partition(":")
        if dos_puntos and simple(clave).replace(" ", "_") in claves:
            actual = claves[simple(clave).replace(" ", "_")]
            valores[actual] = valor.strip()
        elif actual:
            valores[actual] = f"{valores[actual]} {renglon.strip()}".strip()
    return valores


def leer_decisiones(conocidas):
    """{numero: decision, o None si no se entiende}"""
    salida = {}
    for fila in filas_csv("decisiones.csv", ["numero", "decision", "por_que"]):
        numero = int(fila["numero"]) if fila["numero"].isdigit() else 0
        if numero not in conocidas or numero in salida:
            raise Aviso(t(f"decisiones.csv: «{fila['numero']}» no está en el registro, o está repetida.", f"decisiones.csv: “{fila['numero']}” isn't in the log, or appears twice."))
        salida[numero] = next((d for d, forma in DECISIONES if re.match(forma, simple(fila["decision"]))), None)
    return salida
