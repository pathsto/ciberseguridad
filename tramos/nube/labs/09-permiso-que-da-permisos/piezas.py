"""Lo que ya viene hecho para recorrido.py. Se puede leer: no tiene las respuestas."""
import json
import re
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
CARPETAS = ("red", "parque", "astillero", "trabajo")
CUENTA = "arn:aws:iam::111122223333:"
EC2 = "ec2.amazonaws.com"
MAQUINA = "arn:aws:ec2:us-east-1:111122223333:instance/nueva"
CUALQUIERA = "cualquier permiso"
TOPE = 3000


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


def leer_nube(carpeta):
    """Las identidades de red/, parque/, astillero/ o trabajo/, y los datos que se cuidan."""
    if carpeta not in CARPETAS:
        raise Aviso(t(f"No conozco la carpeta «{carpeta}». Hay cuatro: {', '.join(CARPETAS)}.", f"I don't know the folder “{carpeta}”. There are four: {', '.join(CARPETAS)}."))
    archivo = AQUI / carpeta / "nube.json"
    if not archivo.is_file():
        raise Aviso(t(f"No encuentro {carpeta}/nube.json. Corré: python3 caminos.py preparar", f"I can't find {carpeta}/nube.json. Run: python3 caminos.py preparar en"))
    try:
        nube = json.loads(archivo.read_text(encoding="utf-8-sig"))
    except ValueError as error:
        raise Aviso(t(f"{carpeta}/nube.json está mal escrito cerca del renglón {getattr(error, 'lineno', '?')}. Suele ser una coma de más o de menos, o una comilla.",
                      f"{carpeta}/nube.json is badly written near line {getattr(error, 'lineno', '?')}. It is usually an extra or missing comma, or a quote."))
    if not isinstance(nube, dict) or not isinstance(nube.get("identidades"), dict) or not isinstance(nube.get("datos"), dict):
        raise Aviso(t(f"En {carpeta}/nube.json faltan «datos» o «identidades».", f"“datos” or “identidades” is missing from {carpeta}/nube.json."))
    return nube


def lista(valor):
    return valor if isinstance(valor, list) else [valor]


def coincide(patron, texto, minusculas=False):
    """* es cualquier cantidad de caracteres; ? es uno."""
    if minusculas:
        patron, texto = patron.lower(), texto.lower()
    forma = "".join(".*" if c == "*" else "." if c == "?" else re.escape(c) for c in patron)
    return re.fullmatch(forma, texto, re.S) is not None


def no_se(linea, que):
    sid = linea.get("Sid", "?") if isinstance(linea, dict) else "?"
    return Aviso(t(f"No lo puedo evaluar: la línea {sid} usa {que}, y este programa no lo lee.", f"I can't evaluate this: line {sid} uses {que}, and this program doesn't read it."))


def controlar(linea, conocidos):
    if not isinstance(linea, dict):
        raise no_se(linea, repr(linea))
    for clave in linea:
        if clave not in conocidos:
            raise no_se(linea, clave)
    for clave in conocidos - {"Sid", "Condition"}:
        if clave not in linea:
            raise Aviso(t(f"A la línea {linea.get('Sid', '?')} le falta {clave}.", f"Line {linea.get('Sid', '?')} is missing {clave}."))
    if linea["Effect"] not in ("Allow", "Deny"):
        raise no_se(linea, f"Effect: {linea['Effect']}")


def se_cumple(linea, datos):
    """Las condiciones de una línea. Hay que cumplirlas todas."""
    for operador, pares in linea.get("Condition", {}).items():
        if operador not in ("StringEquals", "StringLike", "StringNotEquals", "ArnEquals", "ArnLike"):
            raise no_se(linea, operador)
        for clave, valores in pares.items():
            dato = datos.get(clave)
            if operador == "StringNotEquals":
                bien = dato is None or dato not in lista(valores)
            elif operador == "StringEquals":
                bien = dato is not None and dato in lista(valores)
            else:
                bien = dato is not None and any(coincide(v, dato) for v in lista(valores))
            if not bien:
                return False
    return True


def permitido(nube, quien, accion, recurso, datos=None):
    """¿Los permisos de esa identidad aceptan el pedido? True o False, con las reglas de la clase 2."""
    hay_permiso = False
    for linea in nube["identidades"][quien].get("permisos", []):
        controlar(linea, {"Sid", "Effect", "Action", "Resource", "Condition"})
        for recurso_escrito in lista(linea["Resource"]):
            if "${" in recurso_escrito:
                raise no_se(linea, recurso_escrito)
        if not any(coincide(a, accion, True) for a in lista(linea["Action"])) or not any(coincide(r, recurso) for r in lista(linea["Resource"])):
            continue
        if se_cumple(linea, datos or {}):
            if linea["Effect"] == "Deny":
                return False
            hay_permiso = True
    return hay_permiso


def confia_en(nube, rol, nombre):
    """¿La confianza de ese rol nombra a un servicio (ec2.amazonaws.com) o a una identidad (user/teo)?"""
    confia = False
    for linea in nube["identidades"][rol].get("confianza", []):
        controlar(linea, {"Sid", "Effect", "Principal", "Action", "Condition"})
        if "Condition" in linea or not isinstance(linea["Principal"], dict) or set(linea["Principal"]) - {"AWS", "Service"}:
            raise no_se(linea, t("algo más en la confianza", "something else in the trust policy"))
        nombrados = lista(linea["Principal"].get("AWS", [])) + lista(linea["Principal"].get("Service", []))
        if any(n.endswith(":root") or "*" in n for n in nombrados):
            raise no_se(linea, t("una confianza en la cuenta entera", "trust in the whole account"))
        if (nombre if nombre.endswith(".com") else CUENTA + nombre) in nombrados and any(coincide(a, "sts:AssumeRole", True) for a in lista(linea["Action"])):
            if linea["Effect"] == "Deny":
                return False
            confia = True
    return confia


def identidades(nube):
    return list(nube["identidades"])


def roles(nube):
    return [i for i in identidades(nube) if i.startswith("role/")]


def arn(identidad):
    """user/teo -> arn:aws:iam::111122223333:user/teo"""
    return CUENTA + identidad


def prohibe(nube, quien, accion, recurso):
    """¿Los permisos de quien pide tienen un Deny que alcanza a este pedido?"""
    propias = [li for li in nube["identidades"][quien].get("permisos", []) if li.get("Effect") == "Deny"]
    sin_deny = {"identidades": {quien: {"permisos": [{"Effect": "Allow", "Action": "*", "Resource": "*"}] + propias}}}
    return not permitido(sin_deny, quien, accion, recurso)


def otros_pasos(nube, quien):
    """Los pasos «tomar», «abrir» y «clave» que puede dar una identidad: lista de (paso, hacia)."""
    nube["_vueltas"] = nube.get("_vueltas", 0) + 1
    if nube["_vueltas"] > TOPE:
        raise Aviso(t("Tu recorrido no termina. ¿Vuelve a sumar a «pendientes» una identidad que ya está en «caminos»?", "Your walk doesn't end. Does it add to “pendientes” an identity that is already in “caminos”?"))
    pasos = []
    for otra in identidades(nube):
        if otra == quien:
            continue
        if otra.startswith("role/"):
            if confia_en(nube, otra, quien) and not prohibe(nube, quien, "sts:AssumeRole", arn(otra)):
                pasos.append(("tomar", otra))
            elif permitido(nube, quien, "iam:UpdateAssumeRolePolicy", arn(otra)):
                pasos.append(("abrir", otra))
        elif permitido(nube, quien, "iam:CreateAccessKey", arn(otra)):
            pasos.append(("clave", otra))
    return pasos


def puede_escribir(nube, quien, otra):
    """¿Puede ponerle a otra identidad, o a sí misma, los permisos que quiera?"""
    clase = "User" if otra.startswith("user/") else "Role"
    enorme = {"iam:PolicyARN": "arn:aws:iam::aws:policy/AdministratorAccess"}
    return permitido(nube, quien, f"iam:Put{clase}Policy", arn(otra)) or permitido(nube, quien, f"iam:Attach{clase}Policy", arn(otra), enorme)


def se_da_permisos(nube, caminos):
    """El paso «escribir». caminos es lo que devuelve recorrer. Si alguna de esas identidades puede escribir los
    permisos de otra de la lista, o los propios, devuelve los pasos hasta «cualquier permiso». Si no, None."""
    hallados = []
    for quien in caminos:
        for otra in caminos:
            if puede_escribir(nube, quien, otra):
                pasos = list(caminos[otra]) + [p for p in caminos[quien] if p not in caminos[otra]]
                hallados.append(pasos + [(quien, "escribir", CUALQUIERA)])
    return min(hallados, key=len) if hallados else None


def puntos_de_partida(nube):
    """Quién puede empezar: las personas y los programas con clave, y los roles con los que ya corre algo.
    Un rol que solo se usa tomándolo no es un comienzo."""
    return [i for i in identidades(nube) if i.startswith("user/")
            or any("Service" in li.get("Principal", {}) for li in nube["identidades"][i].get("confianza", []))]
