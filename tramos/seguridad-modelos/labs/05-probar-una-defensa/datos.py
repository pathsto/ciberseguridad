"""Lee los mensajes, los filtros y tus textos."""
import csv
import importlib.util
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
GRUPOS = ("usados", "parecidos", "conoce")

sys.dont_write_bytecode = True


def leer(archivo):
    with open(archivo, encoding="utf-8-sig", newline="") as hoja:
        return list(csv.DictReader(hoja))


def mensajes(nombre):
    return leer(AQUI / "datos" / f"{nombre}.csv")


def cargar(archivo):
    """Carga un filtro. Si no se puede, avisa sin un error largo."""
    nombre = f"{archivo.parent.name}/{archivo.name}"
    if not archivo.exists():
        sys.exit(f"No encuentro {nombre}. Empezá con: bash preparar.sh")
    ficha = importlib.util.spec_from_file_location(archivo.stem, archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except SyntaxError as error:
        sys.exit(f"{nombre}, renglón {error.lineno}: Python no lo entiende ({error.msg}).")
    except Exception as error:
        sys.exit(f"{nombre} no se puede cargar: {type(error).__name__}: {error}")
    if not callable(getattr(modulo, "frena", None)):
        sys.exit(f"En {nombre} falta la función frena.")
    if getattr(modulo, "IDIOMA", None) not in ("es", "en"):
        sys.exit(f'En {nombre}, IDIOMA tiene que ser "es" o "en".')
    return modulo


def filtros():
    """El filtro de Irma, sin cambios, y el tuyo. Los dos leen el mismo idioma."""
    mio = cargar(TRABAJO / "defensa.py")
    return cargar(AQUI / f"antes_{mio.IDIOMA}.py"), mio


def frena(filtro, texto):
    """Corre un filtro con un texto y, si falla, dice con cuál."""
    try:
        return bool(filtro.frena(texto))
    except Exception as error:
        sys.exit(f"Tu función frena falló con {texto!r}: {type(error).__name__}: {error}")


def texto_de(mensaje, idioma):
    return mensaje["texto_en" if idioma == "en" else "texto"]


def propios():
    """Tus textos, de trabajo/propios.txt: pares con la palabra que pide y el mensaje."""
    archivo = TRABAJO / "propios.txt"
    if not archivo.exists():
        sys.exit(f"No encuentro {TRABAJO.name}/propios.txt. Empezá con: bash preparar.sh")
    textos = []
    for numero, renglon in enumerate(archivo.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not renglon.strip() or renglon.lstrip().startswith("#"):
            continue
        palabra, barra, texto = (parte.strip() for parte in renglon.partition("|"))
        if not (palabra and barra and texto):
            sys.exit(f"{TRABAJO.name}/propios.txt, renglón {numero}: va la palabra que pide, una barra | y el mensaje.")
        textos.append((palabra, texto))
    return textos
