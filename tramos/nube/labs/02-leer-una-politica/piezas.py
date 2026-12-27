"""Lo que ya viene hecho para evaluador.py. Se puede leer: no tiene las respuestas."""
import json
import re
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
CUENTA = "111122223333"

# Los cuatro resultados posibles.
PERMITIDO = "permitido"
PROHIBIDO = "está prohibido"
SIN_PERMISO = "no hay permiso"
NO_SE = "no lo puedo evaluar"
INGLES = {PERMITIDO: "allowed", PROHIBIDO: "it is forbidden", SIN_PERMISO: "there is no permission", NO_SE: "I can't evaluate this"}


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def decir(resultado):
    return t(resultado, INGLES.get(resultado, str(resultado)))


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


def dato(pedido, clave):
    """El valor que trae el pedido para esa clave, o None si no lo trae. En las claves no importan las mayúsculas."""
    for nombre, valor in pedido["datos"].items():
        if nombre.lower() == clave.lower():
            return valor
    return None


def quien_coincide(sentencia, pedido):
    """La política de una identidad no lleva Principal: ya es de quien pide."""
    if "Principal" not in sentencia:
        return True
    principal = sentencia["Principal"]
    nombres = como_lista(principal["AWS"] if isinstance(principal, dict) else principal)
    return "*" in nombres or pedido["quien"] in nombres


def sentencias(politicas):
    """Recorre todas las sentencias de todas las políticas, con el nombre de cada una."""
    for politica in politicas:
        for n, sentencia in enumerate(como_lista(politica["documento"]["Statement"]), 1):
            yield sentencia.get("Sid", f"{politica['nombre']}, {n}"), sentencia


def textos_raros(valores):
    """Devuelve lo que no se puede comparar: una lista vacía, algo que no es texto o una variable ${...}."""
    lista = como_lista(valores)
    raros = ["lista vacía"] if not lista else [str(v) for v in lista if not isinstance(v, str) or "${" in v]
    return raros[0] if raros else None


def forma_rara(politicas, pedido):
    """Lo que tampoco entra en el recorte y no se ve en los nombres de los elementos. Devuelve qué es, o None."""
    identidad = rf"arn:aws:iam::{CUENTA}:(user|role)/[^*?]+"
    if not re.fullmatch(identidad, pedido["quien"]):
        return "otra cuenta"
    if not (pedido["accion"].lower().startswith("s3:") and pedido["recurso"].startswith("arn:aws:s3:::")):
        return "un pedido que no es de S3"
    for politica in politicas:
        documento = politica["documento"]
        if not isinstance(documento, dict) or "Statement" not in documento:
            return "falta Statement"
        for clave in documento:
            if clave not in ("Version", "Id", "Statement"):
                return clave
        for sentencia in como_lista(documento["Statement"]):
            if not isinstance(sentencia, dict):
                return "Statement"
            if sentencia.get("Effect") not in ("Allow", "Deny"):
                return "Effect"
            # NotAction, NotResource y NotPrincipal los tiene que encontrar desconocido(), en evaluador.py.
            for elemento, comienzo in (("Action", "s3:"), ("Resource", "arn:aws:s3:::")):
                if elemento not in sentencia:
                    if "Not" + elemento not in sentencia:
                        return elemento
                    continue
                raro = textos_raros(sentencia[elemento])
                if raro:
                    return raro
                for texto in como_lista(sentencia[elemento]):
                    # Solo S3: en otros servicios, los nombres se comparan por partes.
                    if texto != "*" and not (texto.lower() if elemento == "Action" else texto).startswith(comienzo):
                        return texto
            if ("Principal" in sentencia or "NotPrincipal" in sentencia) != politica["del_recurso"]:
                return "Principal"
            if "Principal" in sentencia:
                principal = sentencia["Principal"]
                if isinstance(principal, dict) and set(principal) != {"AWS"}:
                    return "Principal"
                for nombre in como_lista(principal["AWS"] if isinstance(principal, dict) else principal):
                    if nombre != "*" and not re.fullmatch(identidad, str(nombre)):
                        return "Principal"
            condiciones = sentencia.get("Condition", {})
            if not isinstance(condiciones, dict) or not all(isinstance(c, dict) for c in condiciones.values()):
                return "Condition"
            for claves in condiciones.values():
                for valores in claves.values():
                    if textos_raros(valores):
                        return textos_raros(valores)
    return None


def sin_repetidas(pares):
    """json se queda con la última clave repetida sin avisar. Acá se avisa."""
    claves = [clave for clave, _ in pares]
    for clave in claves:
        if claves.count(clave) > 1:
            raise Aviso(t(f"Una política tiene la clave {clave} dos veces en el mismo lugar.", f"A policy has the key {clave} twice in the same place."))
    return dict(pares)


def leer_json(ruta):
    try:
        return json.loads(ruta.read_text(encoding="utf-8-sig"), object_pairs_hook=sin_repetidas)
    except FileNotFoundError:
        raise Aviso(t(f"No encuentro {ruta.name} en {ruta.parent.name}/.", f"I can't find {ruta.name} in {ruta.parent.name}/."))
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise Aviso(t(f"{ruta.name} no se puede leer como JSON: {error}", f"{ruta.name} can't be read as JSON: {error}"))


def politicas_de(carpeta, pedido):
    """Las políticas que tocan un pedido: la de quien pide y la del depósito que se pide. adjuntas.json dice dónde está puesta cada una."""
    elegidas = []
    for nombre, donde in leer_json(AQUI / carpeta / "adjuntas.json").items():
        deposito = donde.startswith("arn:aws:s3:::")
        if donde == (pedido["recurso"].split("/", 1)[0] if deposito else pedido["quien"]):
            elegidas.append({"nombre": nombre, "del_recurso": deposito, "documento": leer_json(AQUI / carpeta / f"{nombre}.json")})
    return elegidas


def con_permiso(politicas, pedido):
    """Las mismas políticas y una más, que le permite a esa identidad justo lo que pide."""
    nueva = {"Sid": "PermisoDeManana", "Effect": "Allow", "Action": pedido["accion"], "Resource": pedido["recurso"]}
    return politicas + [{"nombre": "manana", "del_recurso": False, "documento": {"Version": "2012-10-17", "Statement": [nueva]}}]
