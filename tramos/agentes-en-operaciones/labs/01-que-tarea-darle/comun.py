# Lee tabla.txt. No hace falta cambiarlo.
import hashlib
import re
import sys
import unicodedata

TAREAS = [f"T-{n:02}" for n in range(1, 13)]
SI_NO = ("regla", "deshace", "lee", "dato")
MINUTOS = ("hacer", "comprobar")
DATOS = ("regla", "deshace", "nota", "hacer", "comprobar", "lee", "dato", "recorrido")
CAMPOS = DATOS + ("decision", "con", "vuelta", "como", "me aparto")

# Las mismas respuestas, dichas de otra manera o en inglés.
FORMAS = {
    "si": True, "s": True, "yes": True, "y": True, "no": False, "n": False,
    "fijo": "fijo", "fija": "fijo", "fixed": "fijo", "depende": "depende", "depends": "depende", "it depends": "depende",
}
DECISIONES = {
    "regla": "regla", "una regla": "regla", "regla fija": "regla", "una regla fija": "regla", "reglas": "regla",
    "rule": "regla", "a rule": "regla", "fixed rule": "regla", "a fixed rule": "regla", "rules": "regla",
    "persona": "persona", "una persona": "persona", "person": "persona", "a person": "persona",
    "hace": "hace", "lo hace": "hace", "la hace": "hace", "el modelo la hace": "hace", "el agente la hace": "hace",
    "does": "hace", "does it": "hace", "the model does it": "hace", "the agent does it": "hace",
    "propone": "propone", "el modelo propone": "propone", "el agente propone": "propone",
    "proposes": "propone", "propose": "propone", "the model proposes": "propone", "the agent proposes": "propone",
}
CON = {
    "": "-", "-": "-", "–": "-", "—": "-", "nada": "-", "ninguno": "-", "nothing": "-", "none": "-",
    "llamada": "llamada", "una llamada": "llamada", "una llamada al modelo": "llamada", "llamada al modelo": "llamada",
    "una sola llamada": "llamada", "call": "llamada", "one call": "llamada", "a call": "llamada",
    "model call": "llamada", "one model call": "llamada", "one call to the model": "llamada",
    "agente": "agente", "un agente": "agente", "agent": "agente", "an agent": "agente",
}
NADIE = re.compile(r"((no lo (nota|notaria|ve|veria)|no hay|there is|there's|there’s) )?(nadie|nobody|no one|ninguno|none)\b")


def limpiar(texto):
    """Minúsculas, sin acentos, sin comillas de código y sin puntos ni espacios en las puntas."""
    plano = unicodedata.normalize("NFD", texto.lower())
    plano = "".join(c for c in plano if not unicodedata.combining(c))
    return " ".join(plano.replace("`", "").split()).strip(" .")


def leer_valor(campo, texto):
    """Pasa lo escrito a un valor. Si no lo entiende, da un ValueError que dice qué se esperaba."""
    valor = limpiar(texto)
    if campo in SI_NO:
        # «sí, lo dice la ficha» también vale: cuenta la primera palabra.
        primera = re.split(r"[ ,;:(]", valor)[0]
        if FORMAS.get(primera) not in (True, False) or not isinstance(FORMAS.get(primera), bool):
            raise ValueError("va «sí» o «no»")
        return FORMAS[primera]
    if campo in MINUTOS:
        numero = re.fullmatch(r"(\d+(?:[.,]\d+)?) ?(m|min|minutos?|minutes?)?", valor)
        if not numero or float(numero[1].replace(",", ".")) <= 0:
            raise ValueError("van minutos, en cifras y más que cero")
        return float(numero[1].replace(",", "."))
    if campo == "recorrido":
        if FORMAS.get(valor) not in ("fijo", "depende"):
            raise ValueError("va «fijo» o «depende»")
        return FORMAS[valor]
    if not valor:
        raise ValueError("va quién lo notaría, o «nadie»")
    return "nadie" if NADIE.match(valor) else valor


def leer_tabla(archivo="tabla.txt"):
    """Devuelve el umbral y un diccionario por tarea, con los textos tal como están escritos."""
    umbral, tabla, actual = "", {}, None
    with open(archivo, encoding="utf-8-sig") as abierto:
        for n, renglon in enumerate(abierto, 1):
            renglon = renglon.strip()
            if not renglon or renglon.startswith("#"):
                continue
            titulo = re.fullmatch(r"(T-\d\d)\b.*", renglon, re.I)
            if titulo:
                actual = titulo[1].upper()
                if actual not in TAREAS or actual in tabla:
                    sys.exit(f"tabla.txt, renglón {n}: {actual} está repetida o no es del caso")
                tabla[actual] = {}
                continue
            campo, dos_puntos, valor = renglon.partition(":")
            campo = limpiar(campo)
            if campo == "umbral" and dos_puntos and actual is None:
                umbral = valor.strip()
            elif campo in CAMPOS and dos_puntos and actual:
                tabla[actual][campo] = valor.strip()
            else:
                sys.exit(f"tabla.txt, renglón {n}: no lo entiendo. Cada renglón es «nombre: valor», con un nombre de la lista")
    faltan = [t for t in TAREAS if t not in tabla]
    if faltan:
        sys.exit("En tabla.txt falta " + ", ".join(faltan))
    return umbral, tabla


def leer_umbral(texto):
    numero = re.fullmatch(r"(\d+)(?:[.,]0+)? ?%?", limpiar(texto))
    if not numero or not 20 <= int(numero[1]) <= 100:
        sys.exit("Primero fijá el umbral, arriba de todo en tabla.txt: un número entero de 20 a 100. Por ejemplo, 45 quiere decir 45 %")
    return int(numero[1])


def huella(*partes):
    return hashlib.sha256("/".join(str(p) for p in partes).encode()).hexdigest()[:16]
