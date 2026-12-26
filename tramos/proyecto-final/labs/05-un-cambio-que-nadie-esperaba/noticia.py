"""Elige al azar una de las cuatro noticias y la muestra. Antes pide que el estado esté guardado.

Uso, desde la carpeta de tu proyecto:  python3 noticia.py etapa-5
     en inglés:                         python3 noticia.py etapa-5 --idioma en
     para repetir con otra:             python3 noticia.py otra-carpeta --menos modelo
     para elegirla a mano:              python3 noticia.py otra-carpeta --cual copias

Deja en la entrega la hoja de la noticia, noticia.json y la carpeta antes/, un duplicado de tu copia
tal como estaba. Si la entrega ya tiene una noticia, la vuelve a mostrar y no cambia nada.
"""
import argparse
import json
import random
import re
import shutil
import sys
from pathlib import Path

import apoyo


def guardado(proyecto, carpeta, sin_git):
    """El commit con el estado de antes. Se corta si falta guardar algo."""
    archivo = carpeta / "antes.txt"
    if not archivo.is_file() or "== resumen" not in apoyo.etapa_1.leer(archivo):
        raise apoyo.Problema(f"falta {carpeta.name}/antes.txt con la salida de todo.py. Corré todo "
                             "antes de abrir la noticia: después ya no vas a saber cómo estaba")
    if sin_git:
        return "sin git"
    commit = apoyo.git(proyecto, "rev-parse", "HEAD")
    if commit is None:
        raise apoyo.Problema("no encuentro un commit en esta carpeta. Si no usás Git, copiá a mano "
                             "la carpeta entera del proyecto y agregá --sin-git")
    cambios = apoyo.git(proyecto, "status", "--porcelain").splitlines()
    if cambios:
        raise apoyo.Problema("hay cambios sin guardar:\n  " + "\n  ".join(cambios[:10])
                             + "\nGuardalos con git add y git commit, y volvé a correr esto")
    return commit.strip()


def abrir(proyecto, carpeta, elegida, idioma, sin_git):
    commit = guardado(proyecto, carpeta, sin_git)
    copia = apoyo.es_copia(proyecto / "percha")
    antes = carpeta / "antes"
    if antes.exists():
        raise apoyo.Problema(f"{carpeta.name}/antes ya existe y no la toqué")
    # copytree conserva los permisos y también lo que Git no guarda, como el secreto.
    shutil.copytree(copia, antes, ignore=shutil.ignore_patterns(".git", "__pycache__", "*-shm"))
    (antes / ".gitignore").write_text("*\n", "utf-8")     # esta carpeta no va a tus commits
    hoja = apoyo.LAB / "noticias" / f"{elegida}{'.en' if idioma == 'en' else ''}.md"
    # La hoja en inglés empieza con un dato para quien mantiene la clase: no hace falta copiarlo.
    texto = re.sub(r"\A---\n.*?\n---\n+", "", hoja.read_text("utf-8"), flags=re.S)
    (carpeta / "noticia.md").write_text(texto, "utf-8")
    if elegida == "modelo":
        shutil.copy(apoyo.LAB / "modelo_nuevo.py", carpeta)
    (carpeta / "noticia.json").write_text(
        json.dumps({"noticia": elegida, "commit": commit}, indent=2) + "\n", "utf-8")


def main():
    pedido = argparse.ArgumentParser(description="Abre una noticia elegida al azar.")
    pedido.add_argument("entrega", help="la carpeta de tu entrega, por ejemplo etapa-5")
    pedido.add_argument("--idioma", choices=("es", "en"), default="es")
    pedido.add_argument("--cual", choices=apoyo.NOTICIAS, help="elegirla a mano")
    pedido.add_argument("--menos", choices=apoyo.NOTICIAS, nargs="+", default=[],
                        help="las que ya usaste")
    pedido.add_argument("--sin-git", action="store_true", help="si no usás Git")
    datos = pedido.parse_args()
    proyecto, carpeta = Path.cwd(), Path(datos.entrega).resolve()
    if not carpeta.is_dir():
        raise apoyo.Problema(f"no existe la carpeta {datos.entrega}")
    if (carpeta / "noticia.json").is_file():
        print("Tu noticia ya estaba abierta.\n")
    else:
        quedan = [n for n in apoyo.NOTICIAS if n not in datos.menos]
        if not datos.cual and not quedan:
            raise apoyo.Problema("no queda ninguna noticia para sortear")
        abrir(proyecto, carpeta, datos.cual or random.choice(quedan), datos.idioma, datos.sin_git)
    print((carpeta / "noticia.md").read_text("utf-8").rstrip())


if __name__ == "__main__":
    with apoyo.explicar():
        main()
