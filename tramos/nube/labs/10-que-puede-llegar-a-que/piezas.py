"""Lo que ya viene hecho para alcance.py. Se puede leer: no tiene las respuestas."""
import json
import unicodedata
from ipaddress import ip_address
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
CARPETAS = ("calafate", "astillero", "club")

# Los cuatro resultados posibles. alcance.py devuelve uno de estos.
LLEGA, SIN_DIRECCION, SIN_RUTA, SIN_PERMISO = "llega", "falta dirección pública", "falta ruta", "falta permiso"
EN_INGLES = {LLEGA: "gets there", SIN_DIRECCION: "no public address", SIN_RUTA: "no route", SIN_PERMISO: "no permission"}


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def nombre_resultado(resultado):
    return t(resultado, EN_INGLES.get(resultado, resultado))


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def leer_red(carpeta):
    if carpeta not in CARPETAS:
        raise Aviso(t(f"No conozco la carpeta «{carpeta}». Hay tres: {', '.join(CARPETAS)}.", f"I don't know the folder “{carpeta}”. There are three: {', '.join(CARPETAS)}."))
    return json.loads((AQUI / carpeta / "red.json").read_text(encoding="utf-8"))


def punta(red, nombre):
    """Una punta de la conexión: su dirección y su máquina. Si es de internet, la máquina es None."""
    for m in red["maquinas"]:
        if m["nombre"] == nombre:
            return {"direccion": m["direccion"], "maquina": m}
    try:
        ip_address(nombre)
    except ValueError:
        nombres = ", ".join(m["nombre"] for m in red["maquinas"])
        raise Aviso(t(f"«{nombre}» no es una máquina de esta red ni una dirección. Las máquinas: {nombres}.", f"“{nombre}” is neither a machine in this network nor an address. The machines: {nombres}."))
    if any(nombre in (m["direccion"], m["publica"]) for m in red["maquinas"]):
        raise Aviso(t(f"{nombre} es de una máquina de esta red: usá su nombre.", f"{nombre} belongs to a machine in this network: use its name."))
    return {"direccion": nombre, "maquina": None}


def lados(red, desde, hacia):
    """Las máquinas de la conexión, en orden: (máquina, sentido, la otra punta).

    La que empieza va primero, con sus reglas de "salida". La que recibe, después, con las de "entrada".
    Si una punta está en internet, queda un solo lado: las reglas de allá no son nuestras.
    """
    a, b = punta(red, desde), punta(red, hacia)
    if a["maquina"] is None and b["maquina"] is None:
        raise Aviso(t("Una de las dos puntas tiene que ser una máquina de esta red.", "One of the two ends has to be a machine in this network."))
    if a["maquina"] is b["maquina"]:
        raise Aviso(t("Las dos puntas son la misma máquina.", "Both ends are the same machine."))
    return [(uno["maquina"], sentido, otra) for uno, sentido, otra in ((a, "salida", b), (b, "entrada", a)) if uno["maquina"]]


def nombra(texto, direccion, maquina, contiene):
    """¿Este texto de una regla nombra a esta punta? "todas", "grupo:X", "identidad:X" o un rango."""
    if texto == "todas":
        return True
    clase, _, valor = texto.partition(":")
    if clase == "grupo":
        return maquina is not None and valor in maquina["grupos"]
    if clase == "identidad":
        return maquina is not None and valor == maquina["identidad"]
    return contiene(texto, direccion)


def reglas_que_aplican(red, maquina, sentido, otra, puerto, contiene):
    """Las reglas que hablan de esta conexión, en el orden del archivo. Usa tu función contiene."""
    return [
        r for r in red["reglas"]
        if r["sentido"] == sentido
        and nombra(r["aplica_a"], maquina["direccion"], maquina, contiene)
        and nombra(r["otra_punta"], otra["direccion"], otra["maquina"], contiene)
        and (r["puertos"] == "todos" or puerto in r["puertos"])
    ]
