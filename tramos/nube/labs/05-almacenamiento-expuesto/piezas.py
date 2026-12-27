"""Lo que ya viene hecho para publico.py y enlaces.py. Se puede leer: no tiene las respuestas."""
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
ORGANIZACION = "o-ejemplo2027"

# A quién le llega el archivo.
CUALQUIERA = "cualquiera"
CON_CUENTA = "cualquiera con cuenta"
NADIE = "nadie de afuera"
NO_SE = "no lo puedo evaluar"
# Qué regla lo decidió, cuando no es una línea de la política.
LISTA = "lista"
BLOQUEO = "bloqueo"
# Qué pasa con un enlace firmado.
ENTRA = "entra"
FIRMA = "firma"
VENCIDO = "vencido"
CLAVE = "clave"

INGLES = {CUALQUIERA: "anyone", CON_CUENTA: "anyone with an account", NADIE: "nobody outside", NO_SE: "I can't evaluate this",
          LISTA: "list", BLOQUEO: "block", ENTRA: "gets in", FIRMA: "signature", VENCIDO: "expired", CLAVE: "key"}

# Los dos grupos de la lista de acceso que incluyen a gente de afuera, con el nombre que les pone AWS.
GRUPO_TODOS = "http://acs.amazonaws.com/groups/global/AllUsers"
GRUPO_CON_CUENTA = "http://acs.amazonaws.com/groups/global/AuthenticatedUsers"

ELEMENTOS = ("Sid", "Effect", "Principal", "Action", "Resource", "Condition")
OPERADORES = ("StringEquals", "StringLike", "StringNotEquals")
ETIQUETA = "s3:ExistingObjectTag/"


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def decir(palabra):
    return t(palabra, INGLES.get(palabra, str(palabra)))


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def como_lista(valor):
    """En una política, un solo valor se puede escribir suelto o en una lista."""
    return valor if isinstance(valor, list) else [valor]


def coincide(patron, texto):
    """Compara el texto entero con un patrón: * es cualquier cantidad de caracteres, también ninguno, y ? es uno solo."""
    regla = "".join(".*" if c == "*" else "." if c == "?" else re.escape(c) for c in patron)
    return re.fullmatch(regla, texto, re.DOTALL) is not None


def sentencias(deposito):
    """Recorre las líneas de la política del depósito, con el nombre de cada una."""
    for n, sentencia in enumerate(como_lista(deposito["politica"]["Statement"]), 1):
        yield sentencia.get("Sid", f"línea {n}"), sentencia


def permisos_de_lista(deposito):
    """Recorre la lista de acceso del archivo: el grupo, o None si no es un grupo, y el permiso."""
    for permiso in deposito["lista"]["Grants"]:
        yield permiso["Grantee"].get("URI"), permiso["Permission"]


def condiciones_cumplen(sentencia, datos):
    """Se tienen que cumplir todas. Un dato que el pedido no trae no es igual a nada: StringNotEquals se cumple."""
    datos = {clave.lower(): valor for clave, valor in datos.items()}
    for operador, claves in sentencia.get("Condition", {}).items():
        for clave, valores in claves.items():
            valor, valores = datos.get(clave.lower()), como_lista(valores)
            if operador == "StringNotEquals":
                cumple = valor not in valores
            elif operador == "StringEquals":
                cumple = valor in valores
            else:
                cumple = valor is not None and any(coincide(v, valor) for v in valores)
            if not cumple:
                return False
    return True


def habla_de(sentencia, accion, recurso, datos):
    """¿La línea habla de esta acción, sobre este recurso y con estos datos? No mira quién pide."""
    return (any(coincide(a.lower(), accion.lower()) for a in como_lista(sentencia["Action"]))
            and any(coincide(r, recurso) for r in como_lista(sentencia["Resource"]))
            and condiciones_cumplen(sentencia, datos))


def datos_del_archivo(deposito):
    return {ETIQUETA + nombre: valor for nombre, valor in deposito["etiquetas"].items()}


def recurso(deposito):
    return f"arn:aws:s3:::{deposito['nombre']}/{deposito['archivo']}"


def habla_de_leerlo(sentencia, deposito):
    """¿La línea habla de leer este archivo, para alguien de afuera? Quien es de afuera no trae el dato de la organización."""
    return habla_de(sentencia, "s3:GetObject", recurso(deposito), datos_del_archivo(deposito))


def forma_rara(deposito):
    """Lo que no entra en el recorte de la clase. Devuelve qué es, o None."""
    documento = deposito["politica"]
    if not isinstance(documento, dict) or not isinstance(documento.get("Statement"), (dict, list)):
        return "Statement"
    for clave in documento:
        if clave not in ("Version", "Id", "Statement"):
            return clave
    for sentencia in como_lista(documento["Statement"]):
        if not isinstance(sentencia, dict):
            return "Statement"
        for elemento in sentencia:
            if elemento not in ELEMENTOS:
                return elemento
        for elemento in ("Effect", "Principal", "Action", "Resource"):
            if elemento not in sentencia:
                return elemento
        if sentencia["Effect"] not in ("Allow", "Deny"):
            return "Effect"
        principal = sentencia["Principal"]
        if isinstance(principal, dict) and set(principal) != {"AWS"}:
            return "Principal"
        nombres = como_lista(principal["AWS"]) if isinstance(principal, dict) else [principal]
        if not nombres or (not isinstance(principal, dict) and principal != "*"):
            return "Principal"
        for nombre in nombres:
            if nombre != "*" and not re.fullmatch(r"arn:aws:iam::\d{12}:(user|role)/[^*?]+", str(nombre)):
                return "Principal"
        for elemento, comienzo in (("Action", "s3:"), ("Resource", "arn:aws:s3:::")):
            for texto in como_lista(sentencia[elemento]):
                if not isinstance(texto, str) or "${" in texto or (texto != "*" and not (texto.lower() if elemento == "Action" else texto).startswith(comienzo)):
                    return elemento
        condiciones = sentencia.get("Condition", {})
        if not isinstance(condiciones, dict):
            return "Condition"
        for operador, claves in condiciones.items():
            if operador not in OPERADORES:
                return operador
            if not isinstance(claves, dict):
                return "Condition"
            for clave, valores in claves.items():
                if not como_lista(valores) or any(not isinstance(v, str) or "${" in v for v in como_lista(valores)):
                    return clave
                # De quien es de afuera solo sabemos que no es de esta organización.
                de_la_red = clave.lower() == "aws:principalorgid" and operador != "StringLike" and como_lista(valores) == [ORGANIZACION]
                if not de_la_red and not clave.lower().startswith(ETIQUETA.lower()):
                    return clave
    lista = deposito["lista"]
    if not isinstance(lista, dict) or not isinstance(lista.get("Grants"), list):
        return "Grants"
    for permiso in lista["Grants"]:
        if not isinstance(permiso, dict) or not isinstance(permiso.get("Grantee"), dict) or not isinstance(permiso.get("Permission"), str):
            return "Grants"
    return None


def sin_repetidas(pares):
    """json se queda con la última clave repetida sin avisar. Acá se avisa."""
    claves = [clave for clave, _ in pares]
    for clave in claves:
        if claves.count(clave) > 1:
            raise Aviso(t(f"La clave {clave} está dos veces en el mismo lugar.", f"The key {clave} is there twice in the same place."))
    return dict(pares)


def leer_json(ruta):
    try:
        return json.loads(ruta.read_text(encoding="utf-8-sig"), object_pairs_hook=sin_repetidas)
    except FileNotFoundError:
        raise Aviso(t(f"No encuentro {ruta.name} en {ruta.parent.name}/.", f"I can't find {ruta.name} in {ruta.parent.name}/."))
    except Aviso as aviso:
        raise Aviso(f"{ruta.name}: {aviso}")
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise Aviso(t(f"{ruta.name} no se puede leer como JSON: {error}", f"{ruta.name} can't be read as JSON: {error}"))


def lugar(carpeta):
    """Dónde están los depósitos: los de trabajo/ son tus copias."""
    return TRABAJO / "depositos" if carpeta == "trabajo" else AQUI / carpeta


def nombres_de(carpeta):
    """En el orden en que los presenta la consigna."""
    return leer_json(AQUI / ("red" if carpeta == "trabajo" else carpeta) / "cuentas.json")["orden"]


def leer_deposito(carpeta, nombre):
    """El depósito y si el bloqueo general de su cuenta está prendido."""
    if nombre not in nombres_de(carpeta):
        raise Aviso(t(f"No hay un depósito «{nombre}» en {carpeta}. Los que hay: {', '.join(nombres_de(carpeta))}.",
                      f"There is no bucket “{nombre}” in {carpeta}. The ones there are: {', '.join(nombres_de(carpeta))}."))
    leido = leer_json(lugar(carpeta) / f"{nombre}.json")
    cuentas = leer_json(AQUI / ("red" if carpeta == "trabajo" else carpeta) / "cuentas.json")["cuentas"]
    for clave in ("cuenta", "archivo", "etiquetas", "politica", "lista"):
        if not isinstance(leido, dict) or clave not in leido:
            raise Aviso(t(f"A {nombre}.json le falta «{clave}».", f"“{clave}” is missing from {nombre}.json."))
    if leido["cuenta"] not in cuentas:
        raise Aviso(t(f"{nombre}.json: la cuenta «{leido['cuenta']}» no existe.", f"{nombre}.json: there is no account “{leido['cuenta']}”."))
    return {"nombre": nombre, **leido}, cuentas[leido["cuenta"]]["bloqueo"] == "prendido"


# Enlaces firmados

SERVIDOR = "https://almacen.example/"
HORA = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ"


def texto_a_firmar(pedido):
    """Todo lo que la firma protege, un dato por renglón."""
    return "\n".join(["GET", pedido["ruta"], pedido["clave"], pedido["vence"]])


def escribir_enlace(pedido):
    return f"{SERVIDOR}{pedido['ruta']}?clave={pedido['clave']}&vence={pedido['vence']}&firma={pedido['firma']}"


def leer_enlace(enlace):
    """Separa el enlace en sus cuatro datos."""
    partes = urlsplit(enlace.strip())
    datos = dict(parse_qsl(partes.query, keep_blank_values=True))
    if not enlace.strip().startswith(SERVIDOR) or set(datos) != {"clave", "vence", "firma"} or not enlace.isascii():
        raise Aviso(t("Ese enlace no tiene la forma de los de la clase: ruta, clave, vence y firma.", "That link isn't shaped like the ones in the class: path, clave (key), vence (expires) and firma (signature)."))
    return {"ruta": partes.path.lstrip("/"), **datos}
