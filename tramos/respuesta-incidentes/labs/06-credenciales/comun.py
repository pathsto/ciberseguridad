"""Lo que usan simular.py y revisar.py: dónde está cada archivo y cómo se lee."""
import csv
import io
import re
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path

from accesos import leer_inventario

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
INVENTARIO = leer_inventario()
TOCADO = "edicion"
INICIO = datetime(2027, 7, 8, 14, 0)
MINUTOS, MAXIMO = 5, 40
SERVICIO, AGENTE = "token-servicio", "token-agente"
COLUMNAS = ["numero", "hora_hecho", "hora_anotado", "quien", "tipo", "que", "motivo", "evidencia", "corrige"]
COLUMNAS_ALCANCE = [("credencial", "expuesta", "camino"), ("credential", "exposed", "route")]
CAMPOS_INFORME = [("servicio_cortado_min", "service_down_min"), ("agente_cortado_min", "agent_down_min"), ("por_que_esas", "why_those"),
                  ("borrar_no_alcanza", "deleting_is_not_enough"), ("no_se_sabe", "not_known")]
CAMPOS_FALLAS = [(f"{es}_{n}", f"{en}_{n}") for n in (1, 2, 3) for es, en in (("espero", "expect"), ("que_fallo", "what_failed"), ("arreglo", "fix"))]
VERBOS = [
    ("crear", r"crear|genera|create|generate|make|issue"),
    ("entregar", r"entreg|dar\b|deliver|hand|give"),
    ("anular", r"anul|revoc|invalid|revok|cancel"),
    ("cambiar", r"cambi|chang|reset"),
    ("cerrar", r"cerr|close|end\b"),
    ("aislar", r"aisl|isolat"),
    ("esperar", r"esper|wait"),
]
NOMBRES = {"crear": ("crear", "create"), "entregar": ("entregar", "deliver"), "anular": ("anular", "revoke"), "cambiar": ("cambiar", "change"),
           "cerrar": ("cerrar", "close"), "aislar": ("aislar", "isolate"), "esperar": ("esperar", "wait")}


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


def leer(ruta):
    if not ruta.is_file():
        raise Aviso(t(f"No encuentro {ruta.name}. Si todavía no preparaste la práctica, corré: python3 simular.py preparar",
                      f"I can't find {ruta.name}. If you haven't prepared the practice yet, run: python3 simular.py preparar en"))
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{ruta.name} no está guardado en UTF-8. Volvé a guardarlo con esa opción.", f"{ruta.name} is not saved as UTF-8. Save it again with that option."))


def filas_csv(nombre, columnas):
    """Acepta coma o punto y coma, que es lo que guardan algunas planillas."""
    texto = leer(TRABAJO / nombre).strip()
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


def leer_campos(nombre, campos):
    """Un archivo de renglones «campo: texto». El texto puede seguir en los renglones de abajo."""
    claves = {nombre: es for es, en in campos for nombre in (es, en)}
    valores, actual = {es: "" for es, _ in campos}, None
    for renglon in leer(TRABAJO / nombre).splitlines():
        if renglon.lstrip().startswith("#"):
            continue
        clave, dos_puntos, valor = renglon.partition(":")
        if dos_puntos and simple(clave) in claves:
            actual = claves[simple(clave)]
            valores[actual] = valor.strip()
        elif actual:
            valores[actual] = f"{valores[actual]} {renglon.strip()}".strip()
        elif renglon.strip():
            raise Aviso(t(f"{nombre}: este renglón está antes del primer campo: {renglon}", f"{nombre}: this line comes before the first field: {renglon}"))
    return valores


def credenciales_de(texto):
    """Las credenciales que nombra un texto, con guion o con espacio."""
    texto = simple(texto)
    return [c for c in INVENTARIO if re.search(rf"(?<![\w-]){c.replace('-', '[- ]')}(?![\w-])", texto)]


def leer_paso(renglon):
    texto = simple(re.sub(r"^\s*(?:[-*]|p?\d+\s*[.:)])\s*", "", renglon))
    verbo = next((v for v, palabras in VERBOS if re.match(palabras, texto)), None)
    creds = credenciales_de(texto)
    if verbo is None:
        raise Aviso(t(f"No entiendo este renglón: {renglon}. Empieza con crear, entregar, anular, cambiar, cerrar o esperar.",
                      f"I don't understand this line: {renglon}. It starts with create, deliver, revoke, change, close or wait."))
    if verbo == "esperar":
        return "esperar", None
    if verbo == "aislar":
        return "aislar", None
    if len(creds) != 1:
        raise Aviso(t(f"«{renglon}»: cada paso lleva una sola credencial, con el nombre del inventario.", f"“{renglon}”: each step takes a single credential, with its name from the inventory."))
    cred, clase = creds[0], INVENTARIO[creds[0]]["clase"]
    if clase == "sesion" and verbo in ("anular", "cerrar"):
        return "cerrar", cred
    if clase == "sesion":
        raise Aviso(t(f"«{renglon}»: una sesión no se cambia. Se cierra: cerrar {cred}", f"“{renglon}”: a session isn't changed. It is closed: close {cred}"))
    if clase == "contrasena" and verbo != "cambiar":
        raise Aviso(t(f"«{renglon}»: una contraseña se cambia en un solo paso: cambiar {cred}", f"“{renglon}”: a password is changed in a single step: change {cred}"))
    if clase == "clave" and verbo in ("cambiar", "cerrar"):
        raise Aviso(t(f"«{renglon}»: una clave o un token se cambia en tres pasos: crear, entregar y anular. Escribí cada uno en su renglón.",
                      f"“{renglon}”: a key or a token is changed in three steps: create, deliver and revoke. Write each one on its own line."))
    return verbo, cred


def leer_plan(ruta):
    """{pasos, espero, desde, aislado}"""
    plan = {"pasos": [], "espero": "", "desde": "", "aislado": True}
    for renglon in leer(ruta).splitlines():
        renglon = renglon.strip()
        if not renglon or renglon.startswith("#"):
            continue
        clave, dos_puntos, valor = renglon.partition(":")
        clave, valor = simple(clave), valor.strip()
        if dos_puntos and clave in ("espero", "expect"):
            plan["espero"] = valor
        elif dos_puntos and clave in ("desde", "from"):
            plan["desde"] = simple(valor)
            if plan["desde"] not in (TOCADO, "notebook-ivan", ""):
                raise Aviso(t(f"«{renglon}»: los cambios se hacen desde notebook-ivan o desde {TOCADO}.", f"“{renglon}”: the changes are made from notebook-ivan or from {TOCADO}."))
        elif dos_puntos and clave in ("edicion",):
            if simple(valor) not in ("aislado", "conectado", "isolated", "connected"):
                raise Aviso(t(f"«{renglon}»: va «aislado» o «conectado».", f"“{renglon}”: it takes “isolated” or “connected”."))
            plan["aislado"] = simple(valor) in ("aislado", "isolated")
        else:
            plan["pasos"].append(leer_paso(renglon))
    if not plan["pasos"]:
        raise Aviso(t(f"{ruta.name} no tiene ningún paso.", f"{ruta.name} has no steps."))
    if len(plan["pasos"]) > MAXIMO:
        raise Aviso(t(f"{ruta.name} tiene {len(plan['pasos'])} pasos, y entran {MAXIMO}.", f"{ruta.name} has {len(plan['pasos'])} steps, and {MAXIMO} fit."))
    if not plan["desde"]:
        raise Aviso(t(f"{ruta.name}: falta «desde:», con el equipo desde el que se hacen los cambios.", f"{ruta.name}: “from:” is missing, with the machine the changes are made from."))
    if plan["desde"] == TOCADO and plan["aislado"]:
        raise Aviso(t(f"{TOCADO} está aislado: desde ahí no se llega a cambiar nada. Elegí otro equipo.", f"{TOCADO} is isolated: nothing can be changed from there. Choose another machine."))
    return plan


def hora_paso(n):
    return INICIO + timedelta(minutes=MINUTOS * (n - 1))


def hora(valor):
    """2027-07-08T14:00:00Z, con o sin segundos. Si no es eso, None."""
    partes = re.fullmatch(r"(\d{4}-\d\d-\d\d)[T ](\d\d:\d\d)(:\d\d)?Z", valor.strip())
    try:
        return datetime.strptime(f"{partes[1]} {partes[2]}", "%Y-%m-%d %H:%M") if partes else None
    except ValueError:
        return None
