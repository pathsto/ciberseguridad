"""Agrega a requirements.txt el hash de cada archivo de una carpeta.
Adds to requirements.txt the hash of each file in a folder.

    python huellas.py paquetes

Lee las líneas nombre==versión, busca en la carpeta los archivos de esa versión y
vuelve a escribir requirements.txt. Lo que anota es el hash de los archivos que TENÉS:
no sabe si son los que publicó cada proyecto.

It reads the name==version lines, looks in the folder for the files of that version and
writes requirements.txt again. What it records is the hash of the files you HAVE: it
doesn't know whether they are the ones each project published.
"""
import hashlib
import re
import sys
from pathlib import Path

ARCHIVO = Path("requirements.txt")


def comparable(nombre):
    """Flask, flask y FLASK son el mismo nombre; también markup-safe y markup_safe. / Same name for pip."""
    return re.sub(r"[-_.]+", "-", nombre).lower()


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        sys.exit("Uso / usage: python huellas.py <carpeta / folder>")
    archivos = sorted(ruta for ruta in Path(sys.argv[1]).iterdir() if ruta.suffix == ".whl")
    salida = []
    for linea in ARCHIVO.read_text(encoding="utf-8-sig").splitlines():
        pedido = re.match(r"([\w.-]+)==([\w.!+-]+)", linea)
        if not pedido:
            if not linea.strip().startswith("--hash"):  # los hashes viejos se van / old hashes go away
                salida.append(linea)
            continue
        nombre, version = pedido.groups()
        # Un wheel se llama nombre-versión-….whl / A wheel is called name-version-….whl
        suyos = [r for r in archivos if [comparable(r.name.split("-")[0]), r.name.split("-")[1]] == [comparable(nombre), version]]
        if not suyos:
            sys.exit(f"No hay un archivo de / there's no file for {nombre}=={version}: {sys.argv[1]}")
        hashes = [f"    --hash=sha256:{hashlib.sha256(ruta.read_bytes()).hexdigest()}" for ruta in suyos]
        salida.append(" \\\n".join([f"{nombre}=={version}", *hashes]))
        print(f"{nombre}=={version}: {len(suyos)}")
    ARCHIVO.write_text("\n".join(salida) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
