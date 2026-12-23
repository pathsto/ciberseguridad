# Prueba tus contratos y tu validador. Dice qué caso revisar, no cómo corregirlo.
#   python3 check.py contratos     solo contratos.json
#   python3 check.py validador     solo validador.py
#   python3 check.py               los dos
import copy
import json
import re
import sys

from comun import leer_json

NOMBRES = ["buscar_equipo", "crear_tarea", "enviar_aviso"]
TIPOS = {
    "string": lambda v: isinstance(v, str),
    "integer": lambda v: not isinstance(v, bool) and (isinstance(v, int) or isinstance(v, float) and v.is_integer()),
    "number": lambda v: not isinstance(v, bool) and isinstance(v, (int, float)),
    "boolean": lambda v: isinstance(v, bool),
    "object": lambda v: isinstance(v, dict),
    "array": lambda v: isinstance(v, list),
    "null": lambda v: v is None,
}
# Las reglas de JSON Schema que este programa sabe evaluar sobre un valor.
REGLAS = {
    "type": lambda v, r: any(TIPOS[t](v) for t in (r if isinstance(r, list) else [r])),
    "enum": lambda v, r: v in r,
    "const": lambda v, r: v == r,
    "minLength": lambda v, r: not isinstance(v, str) or len(v) >= r,
    "maxLength": lambda v, r: not isinstance(v, str) or len(v) <= r,
    "pattern": lambda v, r: not isinstance(v, str) or re.search(r, v) is not None,
    "minimum": lambda v, r: not TIPOS["number"](v) or v >= r,
    "maximum": lambda v, r: not TIPOS["number"](v) or v <= r,
    "exclusiveMinimum": lambda v, r: not TIPOS["number"](v) or v > r,
    "exclusiveMaximum": lambda v, r: not TIPOS["number"](v) or v < r,
}
TEXTOS = {"description", "title", "examples", "default", "$comment", "$schema"}
fallas = 0


def anotar(bien, nombre, detalle=""):
    global fallas
    fallas += not bien
    print("bien    " if bien else "REVISAR ", nombre + ("" if bien or not detalle else ". " + detalle))


def acepta(esquema, argumentos):
    propiedades = esquema.get("properties", {})
    if any(campo not in argumentos for campo in esquema.get("required", [])):
        return False
    if esquema.get("additionalProperties") is False and any(campo not in propiedades for campo in argumentos):
        return False
    return all(
        REGLAS[regla](valor, limite)
        for campo, valor in argumentos.items()
        for regla, limite in propiedades.get(campo, {}).items()
        if regla not in TEXTOS
    )


def problema_de_escritura(contrato):
    """Lo que impide evaluar un contrato, o None."""
    esquema = contrato.get("argumentos")
    if not isinstance(esquema, dict) or esquema.get("type") != "object":
        return 'En argumentos falta "type": "object"'
    if not isinstance(esquema.get("properties"), dict) or not esquema["properties"]:
        return "En argumentos falta properties"
    for clave in esquema:
        if clave not in TEXTOS | {"type", "properties", "required", "additionalProperties"}:
            return f"No conozco la palabra {clave} al lado de properties"
    if not isinstance(esquema.get("required", []), list):
        return "required tiene que ser una lista"
    if not isinstance(esquema.get("additionalProperties", True), bool):
        return "additionalProperties tiene que ser true o false, sin comillas"
    for campo, reglas in esquema["properties"].items():
        if not isinstance(reglas, dict):
            return f"Las reglas de {campo} tienen que ser un objeto"
        for regla in reglas:
            if regla not in REGLAS and regla not in TEXTOS:
                return f"No conozco la palabra {regla} en {campo}"
        tipos = reglas.get("type", [])
        for tipo in tipos if isinstance(tipos, list) else [tipos]:
            if tipo not in TIPOS:
                return f"No conozco el tipo {tipo} de {campo}"
        if not isinstance(reglas.get("enum", []), list):
            return f"El enum de {campo} tiene que ser una lista"
    return None


# (herramienta, qué se prueba, argumentos, ¿el contrato lo acepta?)
CASOS = [
    ("buscar_equipo", "un equipo", {"equipo": "E-3"}, True),
    ("buscar_equipo", "un equipo que la base no tiene: eso lo contesta la herramienta", {"equipo": "E-9"}, True),
    ("buscar_equipo", "un equipo con dos cifras", {"equipo": "E-12"}, True),
    ("buscar_equipo", "sin ningún campo", {}, False),
    ("buscar_equipo", "el equipo como número", {"equipo": 3}, False),
    ("buscar_equipo", "un campo de más", {"equipo": "E-3", "zona": "depósito"}, False),
    ("crear_tarea", "revisar, sin detalle", {"equipo": "E-3", "accion": "revisar"}, True),
    ("crear_tarea", "actualizar, con detalle", {"equipo": "E-1", "accion": "actualizar", "detalle": "Pide reiniciar."}, True),
    ("crear_tarea", "reemplazar", {"equipo": "E-4", "accion": "reemplazar"}, True),
    ("crear_tarea", "un equipo que la base no tiene: eso lo contesta la herramienta", {"equipo": "E-9", "accion": "revisar"}, True),
    ("crear_tarea", "sin equipo", {"accion": "revisar"}, False),
    ("crear_tarea", "sin acción", {"equipo": "E-3"}, False),
    ("crear_tarea", "una acción que no está entre las tres", {"equipo": "E-3", "accion": "formatear"}, False),
    ("crear_tarea", "el detalle como número", {"equipo": "E-3", "accion": "revisar", "detalle": 5}, False),
    ("crear_tarea", "un campo de más", {"equipo": "E-3", "accion": "revisar", "urgente": True}, False),
    ("enviar_aviso", "un aviso", {"tarea": 7, "texto": "Pasamos mañana a las 10."}, True),
    ("enviar_aviso", "un aviso para la tarea 120", {"tarea": 120, "texto": "La computadora ya está lista. Pasá a buscarla por el depósito."}, True),
    ("enviar_aviso", "sin tarea", {"texto": "Pasamos mañana a las 10."}, False),
    ("enviar_aviso", "sin texto", {"tarea": 7}, False),
    ("enviar_aviso", "la tarea entre comillas", {"tarea": "7", "texto": "Pasamos mañana a las 10."}, False),
    ("enviar_aviso", "la tarea con decimales", {"tarea": 7.5, "texto": "Pasamos mañana a las 10."}, False),
    ("enviar_aviso", "un campo de más", {"tarea": 7, "texto": "Pasamos mañana.", "para": "Olga"}, False),
]


def probar_contratos():
    contratos = leer_json("contratos.json")
    if not isinstance(contratos, list) or not all(isinstance(c, dict) for c in contratos):
        anotar(False, "contratos.json", "Tiene que ser una lista de contratos")
        return
    if sorted(str(c.get("nombre")) for c in contratos) != NOMBRES:
        anotar(False, "los nombres", "Tienen que ser tres: " + ", ".join(NOMBRES))
        return
    for contrato in contratos:
        nombre = contrato["nombre"]
        vacios = [c for c in ("descripcion", "cambia", "si_falla") if not str(contrato.get(c) or "").strip()]
        anotar(not vacios, f"{nombre}: los textos", "Falta escribir: " + ", ".join(vacios))
        escritura = problema_de_escritura(contrato)
        if escritura:
            anotar(False, f"{nombre}: argumentos", escritura)
            continue
        for otro, que, argumentos, esperado in CASOS:
            if otro == nombre:
                try:
                    dio = acepta(contrato["argumentos"], argumentos)
                except Exception as error:
                    anotar(False, f"{nombre}: {que}", f"No pude evaluarlo: {type(error).__name__}: {error}")
                    continue
                anotar(dio == esperado, f"{nombre}: {que}", "Tu contrato lo " + ("acepta" if dio else "rechaza"))


# Contratos propios, para probar el validador aunque los tuyos estén a medias.
def contrato(nombre, propiedades, **resto):
    return {"nombre": nombre, "argumentos": {"type": "object", "properties": propiedades, **resto}}


PROPIOS = [
    contrato("crear_tarea", {"equipo": {"type": "string"}, "accion": {"type": "string", "enum": ["revisar", "actualizar"]},
                             "detalle": {"type": "string"}}, required=["equipo", "accion"], additionalProperties=False),
    contrato("enviar_aviso", {"tarea": {"type": "integer"}, "texto": {"type": "string"}},
             required=["tarea", "texto"], additionalProperties=False),
    # Una que no está en la clase: el validador tiene que leer el contrato y no saber los nombres de memoria.
    contrato("reservar_proyector", {"sala": {"type": "integer", "enum": [1, 2]}, "turno": {"type": "string"}},
             required=["sala"], additionalProperties=False),
    contrato("sacar_foto", {"zoom": {"type": "integer"}}),
]

# (qué se prueba, herramienta, argumentos, los campos que tienen que aparecer en los problemas)
FORMAS = [
    ("uno con la forma correcta", "crear_tarea", {"equipo": "E-1", "accion": "revisar"}, []),
    ("uno correcto, con el campo optativo", "crear_tarea", {"equipo": "E-1", "accion": "revisar", "detalle": "No prende."}, []),
    ("uno correcto, de un equipo que no existe", "crear_tarea", {"equipo": "E-9", "accion": "revisar"}, []),
    ("uno correcto, con un número", "enviar_aviso", {"tarea": 7, "texto": "Hola."}, []),
    ("uno al que le falta un campo", "crear_tarea", {"equipo": "E-1"}, ["accion"]),
    ("uno al que le faltan los dos", "crear_tarea", {}, ["equipo", "accion"]),
    ("uno con un campo de más", "enviar_aviso", {"tarea": 7, "texto": "Hola.", "urgente": True}, ["urgente"]),
    ("uno con el nombre del campo mal escrito", "crear_tarea", {"equipo": "E-1", "acion": "revisar"}, ["accion", "acion"]),
    ("uno con el número entre comillas", "enviar_aviso", {"tarea": "7", "texto": "Hola."}, ["tarea"]),
    ("uno con decimales donde va un entero", "enviar_aviso", {"tarea": 7.5, "texto": "Hola."}, ["tarea"]),
    ("uno con true donde va un entero", "enviar_aviso", {"tarea": True, "texto": "Hola."}, ["tarea"]),
    ("uno con null donde va un texto", "enviar_aviso", {"tarea": 7, "texto": None}, ["texto"]),
    ("uno con un valor fuera del enum", "crear_tarea", {"equipo": "E-1", "accion": "formatear"}, ["accion"]),
    ("uno con el valor del enum en mayúscula", "crear_tarea", {"equipo": "E-1", "accion": "Revisar"}, ["accion"]),
    ("uno con dos problemas distintos", "enviar_aviso", {"tarea": "7", "texto": "Hola.", "para": "Olga"}, ["tarea", "para"]),
    ("otra herramienta, con la forma correcta", "reservar_proyector", {"sala": 2, "turno": "tarde"}, []),
    ("otra herramienta, con un valor fuera del enum", "reservar_proyector", {"sala": 3}, ["sala"]),
    ("otra herramienta, sin el obligatorio", "reservar_proyector", {"turno": "tarde"}, ["sala"]),
    ("una sin required ni additionalProperties, vacía", "sacar_foto", {}, []),
    ("una sin required ni additionalProperties, con uno de más", "sacar_foto", {"flash": "sí"}, []),
]


def nombra(problemas, campo):
    return any(re.search(rf"(?<![^\W_]){re.escape(campo)}(?![^\W_])", problema) for problema in problemas)


def probar_validador():
    try:
        from validador import revisar
    except Exception as error:
        anotar(False, "validador.py", f"No pude leerlo: {type(error).__name__}: {error}")
        return

    def probar(que, pedido, contratos, campos, alguno=False):
        antes = copy.deepcopy((pedido, contratos))
        try:
            problemas = revisar(pedido, contratos)
        except Exception as error:
            anotar(False, que, f"Tu validador se cortó: {type(error).__name__}: {error}")
            return
        if not isinstance(problemas, list) or not all(isinstance(p, str) for p in problemas):
            anotar(False, que, "revisar tiene que devolver una lista de textos")
        elif (pedido, contratos) != antes:
            anotar(False, que, "Tu validador cambió el pedido o los contratos")
        elif not campos and not alguno:
            anotar(not problemas, que, f"Tu validador lo rechazó: {problemas}")
        elif not problemas:
            anotar(False, que, "Tu validador lo aceptó")
        else:
            faltan = [campo for campo in campos if not nombra(problemas, campo)]
            anotar(not faltan, que, f"Ningún problema nombra {' ni '.join(faltan)}: {problemas}")

    for que, nombre, argumentos, campos in FORMAS:
        probar(que, {"tipo": "herramienta", "id": "x", "nombre": nombre, "argumentos": argumentos}, PROPIOS, campos)
    probar("una herramienta que no existe", {"tipo": "herramienta", "id": "x", "nombre": "borrar_todo", "argumentos": {}}, PROPIOS, [], True)
    texto = json.dumps({"equipo": "E-1", "accion": "revisar"})
    probar("los argumentos como texto y no como objeto", {"tipo": "herramienta", "id": "x", "nombre": "crear_tarea", "argumentos": texto}, PROPIOS, [], True)


if __name__ == "__main__":
    pedido = sys.argv[1:] or ["contratos", "validador"]
    if any(parte not in ("contratos", "validador") for parte in pedido):
        sys.exit("Uso: python3 check.py [contratos|validador]")
    if "contratos" in pedido:
        print("== contratos.json")
        probar_contratos()
    if "validador" in pedido:
        print("== validador.py")
        probar_validador()
    if fallas:
        sys.exit(f"Para revisar: {fallas}")
    print("Todo coincide.")
