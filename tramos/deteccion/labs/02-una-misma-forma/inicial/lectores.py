"""Un lector por fuente: recibe una línea y devuelve un evento con las columnas comunes."""
import csv
import json
import shlex
from datetime import datetime, timezone


class NoSeEntiende(Exception):
    """La línea no se puede leer. El texto dice por qué y va a la tabla rechazados."""


def a_utc(texto, zona):
    """Pasa una hora a UTC, siempre con la misma escritura: 2026-11-10T11:02:10Z."""
    texto = texto.replace(" ", "T")
    try:
        momento = datetime.strptime(texto, "%Y-%m-%dT%H:%M:%S%z")
    except ValueError:
        try:
            momento = datetime.strptime(texto, "%Y-%m-%dT%H:%M:%S")
        except ValueError:
            raise NoSeEntiende(f"no es una hora: {texto!r}")
        if zona is None:
            raise NoSeEntiende("hora sin zona, y la ficha no dice cuál es")
        momento = momento.replace(tzinfo=datetime.strptime(zona, "%z").tzinfo)
    return momento.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def exigir(campos, *nombres):
    """Rechaza la línea si falta alguno de esos campos o está vacío."""
    for nombre in nombres:
        if not campos.get(nombre):
            raise NoSeEntiende(f"falta {nombre}")


def evento(ficha, comparar, llegada, hora, equipo, accion,
           actor=None, en_nombre_de=None, objeto=None, resultado=None, origen=None):
    """Arma el evento. Lo que la línea no dice queda en None, que en la tabla es NULL."""
    if resultado:
        resultado = ficha["resultados"].get(resultado, "desconocido")
    return {
        "hora": a_utc(hora, ficha["zona"]),
        "hora_llegada": a_utc(llegada, None),
        "equipo": equipo,
        "actor": actor or None,
        "en_nombre_de": en_nombre_de or None,
        "accion": accion,
        "objeto": objeto or None,
        "resultado": resultado or None,
        "origen": origen or None,
        "comparar": comparar,  # la línea sin la hora de llegada: sirve para encontrar repetidas
    }


def leer_csv(linea, ficha):
    try:
        valores = next(csv.reader([linea], strict=True), [])
    except csv.Error as error:
        raise NoSeEntiende(f"CSV mal formado: {error}")
    if len(valores) != len(ficha["columnas"]):
        raise NoSeEntiende(f"tiene {len(valores)} campos y van {len(ficha['columnas'])}")
    campos = dict(zip(ficha["columnas"], valores))
    exigir(campos, "llegada", "hora", "equipo", "operacion")
    if campos["operacion"] != "señal":
        exigir(campos, "resultado")
    return evento(ficha, comparar=json.dumps(valores[1:]),
                  llegada=campos["llegada"], hora=campos["hora"], equipo=campos["equipo"],
                  accion=campos["operacion"], actor=campos["usuario"], objeto=campos["registro"],
                  resultado=campos["resultado"], origen=campos["direccion"])


def leer_json(linea, ficha):
    try:
        campos = json.loads(linea)
    except json.JSONDecodeError as error:
        raise NoSeEntiende(f"JSON mal formado: {error.msg}")
    if not isinstance(campos, dict):
        raise NoSeEntiende("no es un objeto JSON")
    if not all(valor is None or isinstance(valor, str) for valor in campos.values()):
        raise NoSeEntiende("hay un valor que no es texto")
    exigir(campos, "llegada", "hora", "equipo", "accion")
    if campos["accion"] != "señal":
        exigir(campos, "resultado")
    sin_llegada = {nombre: valor for nombre, valor in campos.items() if nombre != "llegada"}
    return evento(ficha, comparar=json.dumps(sin_llegada, sort_keys=True),
                  llegada=campos["llegada"], hora=campos["hora"], equipo=campos["equipo"],
                  accion=campos["accion"], actor=campos.get("agente"),
                  en_nombre_de=campos.get("en_nombre_de"), objeto=campos.get("objeto"),
                  resultado=campos.get("resultado"), origen=campos.get("direccion"))


def leer_texto(linea, ficha):
    """<llegada>|<fecha> <hora> <equipo> <accion> [clave=valor ...]"""
    llegada, _, resto = linea.partition("|")
    try:
        palabras = shlex.split(resto)  # corta por espacios y respeta las comillas dobles
    except ValueError:
        raise NoSeEntiende("quedó una comilla sin cerrar")

    # Para completar. Borrá la línea de raise cuando termines.
    # 1. Si hay menos de cuatro palabras, rechazá la línea y decí por qué.
    # 2. Las cuatro primeras son fecha, hora, equipo y accion.
    # 3. Las demás son clave=valor. Guardalas en un diccionario, campos.
    #    Un valor puede tener otro signo = adentro: "a=b=c".partition("=") da ("a", "=", "b=c").
    # 4. Exigí lo que toda línea tiene que traer, salvo la señal.
    # 5. Devolvé evento(...). La ficha dice qué clave va en cada columna.
    raise NotImplementedError


LECTORES = {"texto": leer_texto, "csv": leer_csv, "json": leer_json}
