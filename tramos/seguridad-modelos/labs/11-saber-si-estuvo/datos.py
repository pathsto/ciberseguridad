"""Lee las fichas y tu función. No hace falta tocarlo."""
import csv
import importlib.util
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
sys.dont_write_bytecode = True


def leer(archivo):
    with open(archivo, encoding="utf-8-sig", newline="") as hoja:
        return list(csv.DictReader(hoja))


def mitades():
    """Las fichas que se usaron para entrenar y las que quedaron afuera, por sorteo."""
    fichas = leer(AQUI / "datos" / "fichas.csv")
    return [f for f in fichas if f["estaba"] == "si"], [f for f in fichas if f["estaba"] == "no"]


def temas():
    """Los 25 temas que ofrece el formulario. Cualquier otro lo escribió la familia con sus palabras."""
    return set((AQUI / "datos" / "temas.txt").read_text(encoding="utf-8").splitlines())


def cargar():
    """Carga trabajo/umbral.py. Si no se puede, avisa sin un error largo."""
    archivo, nombre = TRABAJO / "umbral.py", f"{TRABAJO.name}/umbral.py"
    if not archivo.exists():
        sys.exit(f"No encuentro {nombre}. Empezá con: bash preparar.sh")
    ficha = importlib.util.spec_from_file_location("umbral", archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except SyntaxError as error:
        sys.exit(f"{nombre}, renglón {error.lineno}: Python no lo entiende ({error.msg}).")
    except Exception as error:
        sys.exit(f"{nombre} no se puede cargar: {type(error).__name__}: {error}")
    if not callable(getattr(modulo, "elegir", None)):
        sys.exit(f"En {nombre} falta la función elegir.")
    return modulo


def elegir(modulo, no_estaban, permitidas):
    """Corre tu función con una copia de las sorpresas y controla que devuelva un número."""
    try:
        umbral = modulo.elegir(list(no_estaban), permitidas)
    except Exception as error:
        sys.exit(f"Tu función elegir falló: {type(error).__name__}: {error}")
    if isinstance(umbral, bool) or not isinstance(umbral, (int, float)):
        sys.exit("Tu función elegir tiene que devolver un número, el umbral. ¿Está el return al final?")
    return umbral
