"""Para quien mantiene la clase: corre lo que muestran los textos y compara.

Lee los bloques que empiezan con «sqlite>» en los .md de la clase, corre cada
uno en una base nueva y compara fila por fila. Los espacios no cuentan, porque
la alineación cambia con la versión de SQLite.
"""
import re
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path


def partir(bloque):
    ordenes, salida = [], []
    for linea in bloque.splitlines():
        if linea.startswith("sqlite> ") or linea.startswith("   ...> "):
            ordenes.append(linea[8:])
        elif linea.strip():
            salida.append(linea.split())
    return "\n".join(ordenes) + "\n", salida


def main(clase, script):
    total = 0
    for archivo in sorted(Path(clase).glob("*.md")):
        bloques = re.findall(r"^ *```text\n(sqlite> .*?)^ *```", archivo.read_text(encoding="utf-8"), re.S | re.M)
        for bloque in bloques:
            ordenes, esperada = partir(bloque)
            with tempfile.TemporaryDirectory() as carpeta:
                ruta = str(Path(carpeta) / "base.db")
                base = sqlite3.connect(ruta)
                base.executescript(Path(script).read_text(encoding="utf-8"))
                base.close()
                r = subprocess.run(["sqlite3", "-batch", "-header", "-column", ruta], input=ordenes,
                                   capture_output=True, text=True, check=False)
            obtenida = [x.split() for x in r.stdout.splitlines() if x.strip()]
            if r.returncode or r.stderr or obtenida != esperada:
                print(f"FALLÓ {archivo.name}:\n{ordenes}{r.stdout}{r.stderr}")
                return 1
            total += 1
    print(f"Salidas de los textos: {total} bloques iguales.")
    return 0 if total else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
