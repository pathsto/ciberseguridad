#!/usr/bin/env python3
"""Crea trabajo/, con la imagen y los tres archivos para completar.

    python3 preparar.py [en]       con «en», las preguntas y los mensajes van en inglés
    python3 preparar.py hash ARCHIVO    el SHA-256 de un archivo, para quien no tiene sha256sum
"""
import gzip
import shutil
import sys
from pathlib import Path

from comun import COLUMNAS, FICHA, IMAGEN, ORIGINAL, PREGUNTA, RENGLONES, TRABAJO, Aviso, sha256, sha_publicado, t

TEXTO_PREGUNTAS = [
    ("¿Cuál es el primer rastro de la madrugada del 23?", "What is the first trace from the early hours of the 23rd?"),
    ("¿Por dónde pudo entrar?", "Which way could they have come in?"),
    ("¿Qué se tocó después de entrar, y con qué seguridad lo decís de cada cosa?", "What was touched after they came in, and how sure are you of each thing?"),
    ("¿Los 180 archivos que cambiaron en menos de un minuto son parte de lo mismo?", "Are the 180 files that changed in less than a minute part of the same thing?"),
    ("¿De dónde sacó la contraseña quien entró?", "Where did whoever came in get the password from?"),
]


def preparar(en):
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar otra vez, cambiale el nombre a esa carpeta.", "trabajo/ already exists. To start again, rename that folder."))
    TRABAJO.mkdir()
    try:
        escribir = lambda nombre, texto: (TRABAJO / nombre).write_text(texto, encoding="utf-8")
        escribir("idioma.txt", "en\n" if en else "es\n")
        ORIGINAL.write_bytes(gzip.decompress((IMAGEN / "cabina.img.gz").read_bytes()))
        if sha256(ORIGINAL) != sha_publicado():
            raise Aviso(t("La imagen no da el hash publicado. Descargá otra vez el laboratorio.", "The image doesn't give the published hash. Download the lab again."))
        ORIGINAL.chmod(0o444)
        escribir("linea.csv", ",".join(COLUMNAS) + "\n" + "".join(f"{n}{',' * (len(COLUMNAS) - 1)}\n" for n in range(1, RENGLONES + 1)))
        escribir("ficha.txt", "".join(f"{c}: \n" for c in FICHA))
        escribir("preguntas.txt", "\n".join(f"[{n}]\n# {t(*texto)}\n" + "".join(f"{c}: \n" for c in PREGUNTA) for n, texto in enumerate(TEXTO_PREGUNTAS, 1)))
    except BaseException:
        shutil.rmtree(TRABAJO)
        raise
    print(t("Listo: trabajo/original.img, la imagen de «cabina». Hacé una copia y trabajá sobre la copia.", "Done: trabajo/original.img, the image of “cabina”. Make a copy and work on the copy."))


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if args in ([], ["en"]):
            preparar(bool(args))
        elif len(args) == 2 and args[0] == "hash":
            if not Path(args[1]).is_file():
                raise Aviso(t(f"No encuentro {args[1]}", f"I can't find {args[1]}"))
            print(f"{sha256(args[1])}  {args[1]}")
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
