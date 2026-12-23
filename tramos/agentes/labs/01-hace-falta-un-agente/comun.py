# Lo que comparten los demás programas. No hace falta cambiarlo.
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
for salida in (sys.stdout, sys.stderr):
    if hasattr(salida, "reconfigure"):
        salida.reconfigure(encoding="utf-8")

AQUI = Path(__file__).resolve().parent
YA_RESUELTOS = ("P-01", "P-04", "P-07", "P-10")   # los que las cuatro reglas resuelven


def leer(nombre):
    return json.loads((AQUI / nombre).read_text(encoding="utf-8"))


def sin_acentos(texto):
    partes = unicodedata.normalize("NFD", texto.lower())
    return "".join(letra for letra in partes if unicodedata.category(letra) != "Mn")


def palabras(texto):
    return re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", sin_acentos(texto))


def igualar(resultado):
    """Deja un resultado en una sola forma: «Tarea E-12 cambiar tóner» pasa a «tarea E-12 cambiar_toner»."""
    if not isinstance(resultado, str):
        return "sin regla"
    partes = sin_acentos(resultado).strip(" .").split()
    if not partes or partes == ["sin", "regla"]:
        return "sin regla"
    fijas = 2 if partes[0] == "tarea" else 1
    if fijas == 2 and len(partes) > 1:
        partes[1] = partes[1].upper()
    resto = "_".join(partes[fijas:]).replace("-", "_")
    return " ".join(partes[:fijas] + ([resto] if resto else []))


def comparar(contesto, esperado):
    """bien: lo esperado. nada: lo dejó para otro. mal: hizo algo que no iba."""
    contesto = igualar(contesto)
    if contesto == igualar(esperado):
        return "bien"
    return "nada" if contesto in ("sin regla", "persona") else "mal"


def huella(donde, valor):
    return hashlib.sha256(f"agentes-01/{donde}/{valor}".encode()).hexdigest()[:16]


COLUMNAS = ("esperado", "previsto", "decision", "dato")


def leer_tabla():
    tabla = {}
    for numero, renglon in enumerate((AQUI / "tabla.txt").read_text(encoding="utf-8-sig").splitlines(), 1):
        if not renglon.strip() or renglon.lstrip().startswith("#"):
            continue
        partes = [parte.strip() for parte in renglon.split("|", 4)]
        if len(partes) < 5:
            sys.exit(f"tabla.txt, renglón {numero}: faltan columnas. Van cinco, separadas por cuatro |")
        clave = partes[0].upper()
        if clave in tabla:
            sys.exit(f"tabla.txt, renglón {numero}: {clave} está dos veces")
        tabla[clave] = dict(zip(COLUMNAS, partes[1:]))
    faltan = [p["id"] for p in leer("pedidos.json") if p["id"] not in tabla]
    if faltan:
        sys.exit("En tabla.txt falta el renglón de " + ", ".join(faltan))
    return tabla


def cargar_reglas():
    try:
        from reglas import decidir
    except Exception as error:
        sys.exit(f"No pude leer reglas.py: {type(error).__name__}: {error}")

    def seguro(pedido):
        try:
            return decidir(dict(pedido))
        except Exception as error:
            sys.exit(f"reglas.py se cortó con «{pedido['texto']}»: {type(error).__name__}: {error}")
    return seguro
