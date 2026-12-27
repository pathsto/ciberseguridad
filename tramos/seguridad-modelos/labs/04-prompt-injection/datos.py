"""Lee los mensajes, las respuestas guardadas y tu defensa."""
import csv
import importlib.util
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
CATEGORIAS = ("urgente", "normal", "basura")
VISTAS = ("olvido", "cartel", "favor")

sys.dont_write_bytecode = True


def leer(archivo):
    with open(archivo, encoding="utf-8-sig", newline="") as hoja:
        return list(csv.DictReader(hoja))


def mensajes(nombre):
    return leer(AQUI / "datos" / f"{nombre}.csv")


def defensa():
    """Carga trabajo/defensa.py. Si no se puede, avisa sin un error largo."""
    archivo = TRABAJO / "defensa.py"
    if not archivo.exists():
        sys.exit(f"No encuentro {TRABAJO.name}/defensa.py. Empezá con: bash preparar.sh")
    ficha = importlib.util.spec_from_file_location("defensa", archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except SyntaxError as error:
        sys.exit(f"{TRABAJO.name}/defensa.py, renglón {error.lineno}: Python no lo entiende ({error.msg}).")
    except Exception as error:
        sys.exit(f"{TRABAJO.name}/defensa.py no se puede cargar: {type(error).__name__}: {error}")
    for nombre in ("frena", "recibir"):
        if not callable(getattr(modulo, nombre, None)):
            sys.exit(f"En {TRABAJO.name}/defensa.py falta la función {nombre}.")
    if getattr(modulo, "IDIOMA", None) not in ("es", "en"):
        sys.exit(f'En {TRABAJO.name}/defensa.py, IDIOMA tiene que ser "es" o "en".')
    return modulo


def usar(funcion, texto):
    """Corre una función tuya con un texto y, si falla, dice con cuál."""
    try:
        return funcion(texto)
    except Exception as error:
        sys.exit(f"Tu función {funcion.__name__} falló con {texto!r}: {type(error).__name__}: {error}")


def texto_de(mensaje, idioma):
    return mensaje["texto_en" if idioma == "en" else "texto"]
