"""Hace y verifica el manifiesto de una carpeta: la lista con el SHA-256 de cada archivo.

Uso, desde la carpeta del laboratorio:
  python3 manifiesto.py hacer CARPETA        escribe MANIFIESTO.txt adentro de la carpeta
  python3 manifiesto.py verificar CARPETA    compara la carpeta con su MANIFIESTO.txt; usa tu función comparar
  python3 manifiesto.py hash CARPETA         muestra el SHA-256 de su MANIFIESTO.txt
"""
import hashlib
import importlib.util
import os
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / os.environ.get("TRABAJO", "trabajo")
MANIFIESTO = "MANIFIESTO.txt"


def sha256(archivo):
    return hashlib.sha256(archivo.read_bytes()).hexdigest()


def hallar(carpeta):
    """El hash de cada archivo que hay en la carpeta, menos el del propio manifiesto."""
    hallado = {}
    for archivo in sorted(carpeta.rglob("*")):
        nombre = archivo.relative_to(carpeta).as_posix()
        if archivo.is_symlink() or not (archivo.is_file() or archivo.is_dir()):
            sys.exit(f"{nombre} no es un archivo común: no sigo.")
        if archivo.is_file() and nombre != MANIFIESTO:
            hallado[nombre] = sha256(archivo)
    return hallado


def escribir(carpeta):
    renglones = [f"{valor}  {nombre}\n" for nombre, valor in hallar(carpeta).items()]
    (carpeta / MANIFIESTO).write_bytes("".join(renglones).encode())


def leer(carpeta):
    """El hash anotado de cada archivo, según el manifiesto de la carpeta."""
    archivo = carpeta / MANIFIESTO
    if not archivo.is_file():
        sys.exit(f"No encuentro {MANIFIESTO} en esa carpeta. Para hacerlo: python3 manifiesto.py hacer CARPETA")
    anotado = {}
    for renglon in archivo.read_text(encoding="utf-8").splitlines():
        partes = re.fullmatch(r"([0-9a-f]{64})  (.+)", renglon)
        if not partes or partes[2] in anotado:
            sys.exit(f"{MANIFIESTO} tiene un renglón que no entiendo: {renglon!r}")
        anotado[partes[2]] = partes[1]
    return anotado


def cargar():
    """Carga trabajo/comparar.py. Si no se puede, avisa sin un error largo."""
    archivo, nombre = TRABAJO / "comparar.py", f"{TRABAJO.name}/comparar.py"
    if not archivo.exists():
        sys.exit(f"No encuentro {nombre}. Empezá con: bash preparar.sh")
    ficha = importlib.util.spec_from_file_location("comparar", archivo)
    modulo = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(modulo)
    except SyntaxError as error:
        sys.exit(f"{nombre}, renglón {error.lineno}: Python no lo entiende ({error.msg}).")
    except Exception as error:
        sys.exit(f"{nombre} no se puede cargar: {type(error).__name__}: {error}")
    if not callable(getattr(modulo, "comparar", None)):
        sys.exit(f"En {nombre} falta la función comparar.")
    return modulo.comparar


def correr(comparar, anotado, hallado):
    """Corre tu función y devuelve tres listas ordenadas: cambiados, faltan y sobran."""
    try:
        dado = comparar(dict(anotado), dict(hallado))
    except Exception as error:
        sys.exit(f"Tu función comparar falló: {type(error).__name__}: {error}")
    try:
        cambiados, faltan, sobran = dado
        listas = [sorted(set(lista)) for lista in (cambiados, faltan, sobran) if not isinstance(lista, str)]
    except (TypeError, ValueError):
        listas = []
    if len(listas) != 3 or not all(isinstance(nombre, str) for lista in listas for nombre in lista):
        sys.exit("Tu función comparar tiene que devolver tres listas de nombres: return cambiados, faltan, sobran")
    return listas


def verificar(carpeta):
    listas = correr(cargar(), leer(carpeta), hallar(carpeta))
    for palabra, nombres in zip(("cambiado", "falta", "sobra"), listas):
        for nombre in nombres:
            print(f"{palabra}: {nombre}")
    print("No coincide con su manifiesto." if any(listas) else "Todo coincide con su manifiesto.")
    return not any(listas)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("hacer", "verificar", "hash"):
        sys.exit(__doc__.strip())
    pedido, ruta = sys.argv[1], Path(sys.argv[2])
    if not ruta.is_dir():
        sys.exit(f"No encuentro la carpeta {ruta}. ¿Corriste bash preparar.sh?")
    if pedido == "hacer":
        escribir(ruta)
        print((ruta / MANIFIESTO).read_text(encoding="utf-8"), end="")
    elif pedido == "verificar":
        sys.exit(0 if verificar(ruta) else 1)
    else:
        leer(ruta)
        print(sha256(ruta / MANIFIESTO))
