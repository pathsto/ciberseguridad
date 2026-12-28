"""Lo que la clase da hecho: leer lo que escribiste y los resúmenes. No hace falta cambiarlo."""
import re
import sys
import unicodedata
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
ESCALAR, NO_ESCALAR, FALTA = "escalar", "no escalar", "falta"
DECISIONES = {
    "escalar": ESCALAR, "escalate": ESCALAR,
    "no escalar": NO_ESCALAR, "don't escalate": NO_ESCALAR, "do not escalate": NO_ESCALAR,
    "falta": FALTA, "missing": FALTA,
}
CLASES = {"hecho": "hecho", "fact": "hecho", "relacion": "relacion", "relation": "relacion", "relationship": "relacion"}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def limpio(texto):
    """Minúsculas, sin acentos y con un solo espacio entre palabras."""
    letras = unicodedata.normalize("NFD", texto.replace("’", "'").casefold())
    return " ".join("".join(c for c in letras if not unicodedata.combining(c)).split())


def nombra(frase, dato):
    """¿La frase trae ese dato, entero? «bar» no cuenta como «bar-1». Un dato vacío está siempre."""
    if not dato:
        return True
    return re.search(rf"(?<![\w.-]){re.escape(limpio(dato))}(?![\w-]|\.\w)", limpio(frase)) is not None


def leer(ruta):
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except OSError as error:
        sys.exit(f"No puedo leer / I can't read {ruta.name}: {error.strerror}")
    except UnicodeDecodeError:
        sys.exit(f"{ruta.name}: guardalo como texto UTF-8 / save it as UTF-8 text")


def caso_de(renglon):
    """El número, si el renglón empieza un caso: «## Caso 3», «caso 3» o «case 3»."""
    m = re.fullmatch(r"[#\s]*(?:caso|case)\s+(\d+)\s*:?\s*", renglon, re.I)
    return int(m[1]) if m else None


def leer_resumenes(ruta):
    """Un diccionario: por cada caso, la lista de sus frases. Cada frase es un renglón que empieza con un guion."""
    casos, actual = {}, None
    for renglon in leer(ruta).splitlines():
        numero = caso_de(renglon)
        if numero is not None:
            actual = casos.setdefault(numero, [])
        elif actual is not None and re.match(r"\s*[-*–—]\s+\S", renglon):
            actual.append(renglon.strip()[1:].strip())
    return casos


def fake_model(idioma):
    """Devuelve los seis resúmenes que ya estaban escritos. No hay ningún modelo ni se usa internet."""
    return leer_resumenes(CARPETA / idioma / "2-resumenes.md")


def leer_lista(texto, nombre="lista.txt"):
    """Por cada caso, sus renglones. Con un problema de forma, corta y dice en qué renglón."""
    casos, actual, problemas = {}, None, []
    for n, crudo in enumerate(texto.splitlines(), 1):
        renglon = crudo.strip()
        numero = caso_de(renglon)
        if numero is not None:
            actual = casos.setdefault(numero, [])
            continue
        if not renglon or renglon.startswith("#"):
            continue
        partes = [p.strip() for p in renglon.split("|")]
        nueva = partes[0].startswith("+")
        clase = CLASES.get(limpio(partes[0].lstrip("+")))
        if actual is None or clase is None or len(partes) != 4:
            problemas.append(f"  {n}: {renglon}")
            continue
        ids = [i.upper() for i in re.split(r"[\s,]+", partes[1]) if i]
        dato = "" if partes[2] in ("-", "–", "?") else partes[2]
        actual.append({"clase": clase, "ids": ids, "dato": dato, "que": partes[3], "nueva": nueva, "renglon": n})
    if problemas:
        sys.exit(f"{nombre}: no entiendo estos renglones / I don't understand these lines:\n" + "\n".join(problemas)
                 + "\n  hecho | A-01 | dato | qué es        fact | A-01 | item | what it is")
    return casos


def es_ausencia(item):
    return bool(item["ids"]) and all(i in ("-", "–") for i in item["ids"])


def revisar_ids(casos, nombre="lista.txt"):
    """Cada id tiene que ser un evento de su caso. Una relación junta dos o más."""
    problemas = []
    for numero, items in casos.items():
        letra = chr(ord("A") + numero - 1)
        for item in items:
            if es_ausencia(item):
                continue
            bien = item["ids"] and all(re.fullmatch(rf"{letra}-(0[1-9]|1[0-2])", i) for i in item["ids"])
            cantidad = len(item["ids"]) == 1 if item["clase"] == "hecho" else len(set(item["ids"])) >= 2
            if not (bien and cantidad):
                problemas.append(f"  {item['renglon']}: {' '.join(item['ids']) or '?'} | {item['que']}")
    if problemas:
        sys.exit(f"{nombre}: revisá estos ids. Un hecho lleva uno; una relación, dos o más; una ausencia, un guion.\n"
                 "Check these ids. A fact takes one; a relationship, two or more; an absence, a dash.\n" + "\n".join(problemas))


def leer_decisiones(ruta):
    """Por cada caso, la decisión con el resumen y la decisión con los eventos. None si falta o no se entiende."""
    salida = {}
    for renglon in leer(ruta).splitlines():
        partes = [p.strip() for p in renglon.split("|")]
        if len(partes) >= 3 and partes[0].isdigit():
            salida[int(partes[0])] = tuple(DECISIONES.get(limpio(p)) for p in partes[1:3])
    return salida
