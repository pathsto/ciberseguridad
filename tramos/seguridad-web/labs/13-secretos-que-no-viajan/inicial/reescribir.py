"""Arma limpio/: el mismo repositorio, con la historia reescrita sin ninguna clave.

No toca repo/ ni copia/. Reemplaza cada clave por asteriscos en todas las versiones guardadas.
"""
import re
import subprocess
import sys

from servicio import AQUI

LIMPIO = AQUI / "limpio"


def git(carpeta, *args, entrada=None):
    return subprocess.run(["git", *args], cwd=carpeta, input=entrada, check=True, stdout=subprocess.PIPE).stdout


def main():
    if LIMPIO.exists():
        sys.exit("Ya hay una carpeta limpio/. Para empezar de nuevo, movela a otro lado.")
    todo = git(AQUI / "repo", "fast-export", "--all")
    # Con el mismo largo: fast-export anota cuántos bytes tiene cada archivo.
    todo, cuantas = re.subn(rb"tlr_[A-Za-z0-9]{32}", b"tlr_" + b"*" * 32, todo)
    LIMPIO.mkdir()
    git(LIMPIO, "init", "-q", "-b", "main")
    git(LIMPIO, "fast-import", "--quiet", entrada=todo)
    git(LIMPIO, "reset", "-q", "--hard", "main")
    antes, despues = (git(c, "log", "--format=%H", "main").split() for c in (AQUI / "repo", LIMPIO))
    print(f"Claves reemplazadas en la historia: {cuantas}.")
    print(f"Commits: {len(despues)}. Conservan su número: {len(set(antes) & set(despues))}.")


if __name__ == "__main__":
    main()
