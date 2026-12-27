"""Lo que usan preparar.py y revisar.py: dónde está cada archivo, cómo se lee y cómo se prueba la carpeta."""
import csv
import io
import re
import unicodedata
from datetime import datetime
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TEXTOS, TRABAJO = AQUI / "textos", AQUI / "trabajo"
LINEA = ["numero", "hora_hecho", "hora_se_supo", "que", "evidencia"]
FALLAS = ["archivo", "fila", "que_falta", "renglon"]
PASADAS = ["propuesta", "renglon", "que_cambia"]
CAMBIOS = ["propuesta", "cambio", "renglon", "responsable", "fecha", "prueba", "que_no_prueba"]
BITACORA = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
CARPETA = {"contactos.csv": ["quien", "rol", "telefono", "otro_medio"], "decisiones.csv": ["decision", "autoriza", "reemplazo", "como"],
           "registros.csv": ["registro", "dias", "donde", "quien_lo_mira"], "ajustes.csv": ["ajuste", "valor"]}
MOMENTOS = ["comienzo", "deteccion", "declaracion", "freno", "vuelta"]
ESPERAS = ["comienzo_a_deteccion", "deteccion_a_declaracion", "declaracion_a_freno", "freno_a_vuelta"]
INFORME = {"tiempos": MOMENTOS + ESPERAS + ["mas_larga"],
           "momentos": ["aprobacion_renglones", "aprobacion_se_sabia", "aprobacion_no_se_sabia", "aprobacion_pantalla", "espera_renglones", "espera_se_sabia", "espera_no_se_sabia"],
           "carpeta preparada": ["dias_sin_registro"],
           "situaciones": ["s1_quien", "s1_telefono", "s2_quien", "s2_telefono", "s2_archivo_del_10"],
           "cierre": ["no_se_sabe"]}
CAMPOS = [c for campos in INFORME.values() for c in campos]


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


def publicado(nombre, lengua=None):
    """El archivo de textos/ en el idioma de quien estudia."""
    base, _, extension = nombre.rpartition(".")
    return TEXTOS / (f"{base}.en.{extension}" if (lengua or idioma()) == "en" else nombre)


def leer(ruta):
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro {ruta.name}. Los archivos los crea preparar.py.", f"I can't find {ruta.name}. preparar.py creates the files."))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{ruta.name} is not saved as UTF-8. Save it again with that option."))


def filas_csv(ruta, columnas=None):
    """Acepta coma o punto y coma. Sin columnas, toma las que traiga el archivo."""
    texto = leer(ruta).strip()
    primera = texto.split("\n", 1)[0]
    filas = [f for f in csv.reader(io.StringIO(texto), delimiter=";" if primera.count(";") > primera.count(",") else ",") if any(c.strip() for c in f)]
    if not filas or columnas and [simple(c) for c in filas[0]] != columnas:
        raise Aviso(t(f"El primer renglón de {ruta.name} tiene que ser: ", f"The first line of {ruta.name} has to be: ") + ",".join(columnas or []))
    titulos = [simple(c) for c in filas[0]]
    for i, fila in enumerate(filas[1:], 2):
        if len(fila) != len(titulos):
            raise Aviso(t(f"El renglón {i} de {ruta.name} tiene {len(fila)} columnas y tienen que ser {len(titulos)}. Si un texto lleva comas, va entre comillas dobles.",
                          f"Line {i} of {ruta.name} has {len(fila)} columns and there must be {len(titulos)}. If a text has commas, it goes in double quotes."))
    return [dict(zip(titulos, (c.strip() for c in fila))) for fila in filas[1:]]


def leer_informe():
    """informe.txt: renglones «campo: texto». El texto puede seguir en los renglones de abajo."""
    valores, actual = dict.fromkeys(CAMPOS, ""), None
    for renglon in leer(TRABAJO / "informe.txt").splitlines():
        clave, dos_puntos, valor = renglon.partition(":")
        if renglon.lstrip().startswith("#"):
            continue
        if dos_puntos and simple(clave) in valores:
            actual = simple(clave)
            valores[actual] = valor.strip()
        elif actual:
            valores[actual] = f"{valores[actual]} {renglon.strip()}".strip()
        elif renglon.strip():
            raise Aviso(t(f"informe.txt: este renglón está antes del primer campo: {renglon}", f"informe.txt: this line comes before the first field: {renglon}"))
    return valores


def hora(valor):
    """2027-11-22T14:00:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}{partes[3] or ':00'}", "%Y-%m-%d %H:%M:%S") if partes else None
    except ValueError:
        return None


def linea():
    """La línea de tiempo publicada, por número de renglón."""
    return {int(f["numero"]): {**f, "hecho": hora(f["hora_hecho"]), "supo": hora(f["hora_se_supo"])} for f in filas_csv(publicado("linea-de-tiempo.csv"), LINEA)}


def original(nombre):
    """Un archivo de la carpeta como estaba el día del incidente."""
    return filas_csv(publicado(f"carpeta/{nombre}"), CARPETA[nombre])


def corregida(nombre):
    """El mismo archivo, como lo dejó quien estudia. Puede tener columnas de más."""
    filas = filas_csv(TRABAJO / "carpeta" / nombre)
    faltan = [c for c in CARPETA[nombre] if not filas or c not in filas[0]]
    if faltan:
        raise Aviso(t(f"carpeta/{nombre}: falta la columna {faltan[0]}", f"carpeta/{nombre}: the column {faltan[0]} is missing"))
    return filas


FORMA = "archivo | fila | columna | condición"
CONDICIONES = ((r"(>=|<=)\s*(\d+)(?: *(?:dias|days))?", "numero"), (r"(?:no tiene|does not have|doesn['’]t have) (?!nada$|anything$)(.+)", "no tiene"),
               (r"(?:tiene algo|has something)", "algo"), (r"(?:tiene|has) (.+)", "tiene"), (r"= *(.+)", "igual"))


def leer_prueba(texto):
    """«registros.csv | tienda | dias | >= 90» -> (archivo, fila, columna, clase, dato). La forma mal escrita es un Aviso."""
    partes = [p.strip() for p in texto.split("|")]
    if len(partes) != 4 or not all(partes):
        raise Aviso(t(f"la prueba va así: {FORMA}", "the test goes like this: file | row | column | condition"))
    archivo = simple(partes[0]).split("/")[-1]
    archivo += "" if archivo.endswith(".csv") else ".csv"
    if archivo not in CARPETA:
        raise Aviso(t(f"no hay un {archivo} en la carpeta. Hay: ", f"there is no {archivo} in the folder. There is: ") + ", ".join(CARPETA))
    fila, columna = simple(partes[1]).split("=")[-1].strip(), simple(partes[2])
    if columna not in CARPETA[archivo]:
        raise Aviso(t(f"{archivo} no tiene la columna «{columna}»: la prueba fallaría por estar mal escrita, no por la carpeta", f"{archivo} has no column “{columna}”: the test would fail for being written wrong, not because of the folder"))
    condicion = simple(partes[3])
    for patron, clase in CONDICIONES:
        m = re.fullmatch(patron, condicion)
        if m:
            return archivo, fila, columna, clase, m.groups()
    raise Aviso(t(f"no entiendo la condición «{partes[3]}». Va: >= 90, <= 5, = texto, tiene texto, no tiene texto, o tiene algo",
                  f"I don't understand the condition “{partes[3]}”. It takes: >= 90, <= 5, = text, has text, does not have text, or has something"))


def correr_prueba(prueba, abrir):
    """Corre la prueba sobre la carpeta que da `abrir`. Devuelve si pasa y lo que vio."""
    archivo, fila, columna, clase, dato = prueba
    filas = [f for f in abrir(archivo) if simple(next(iter(f.values()))) == fila]
    if not filas:
        return False, t(f"no hay una fila «{fila}» en {archivo}", f"there is no row “{fila}” in {archivo}")
    celda = filas[0][columna]
    valor = simple(celda)
    vio = t(f"en {columna} dice «{celda}»", f"{columna} says “{celda}”") if celda else t(f"{columna} está vacía", f"{columna} is empty")
    if clase == "numero":
        numero = re.search(r"\d+", valor)
        return bool(numero) and (int(numero[0]) >= int(dato[1]) if dato[0] == ">=" else int(numero[0]) <= int(dato[1])), vio
    if clase == "algo":
        return bool(valor), vio
    pedido = dato[0].strip("«»\"“”")
    return bool(valor) and {"tiene": pedido in valor, "no tiene": pedido not in valor, "igual": pedido == valor}[clase], vio


def personas(celda, contactos):
    """Quiénes de contactos.csv están nombrados en una celda."""
    palabras = re.findall(r"\w+", simple(celda))
    return [simple(c["quien"]).split()[0] for c in contactos if simple(c["quien"]) and simple(c["quien"]).split()[0] in palabras]


def telefonos(texto):
    """Los números, solo con sus cifras: 555-0111, 555 0111 y 5550111 son el mismo."""
    return {re.sub(r"\D", "", n) for n in re.findall(r"\d{3}[-. ]?\d{4}(?!\d)", texto)}
