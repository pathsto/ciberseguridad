#!/usr/bin/env python3
"""Crea trabajo/, con la imagen del disquete y los archivos para completar.

    python3 preparar.py [en]            con «en», los mensajes van en inglés
    python3 preparar.py hash ARCHIVO    el SHA-256 de un archivo, para quien no tiene sha256sum
"""
import hashlib
import shutil
import sys
from pathlib import Path

import armar
from comun import BITACORA, BORRADOS, INFORME, ORIGINAL, TABLA, TRABAJO, Aviso, publicado, sha256, t


def preparar(en):
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar otra vez, cambiale el nombre a esa carpeta.", "trabajo/ already exists. To start again, rename that folder."))
    TRABAJO.mkdir()
    try:
        def escribir(nombre, texto):
            with (TRABAJO / nombre).open("w", encoding="utf-8", newline="\n") as archivo:
                archivo.write(texto)
        escribir("idioma.txt", "en\n" if en else "es\n")
        ORIGINAL.write_bytes(armar.armar())
        if sha256(ORIGINAL) != publicado():
            raise Aviso(t("La imagen no da el hash publicado. Descargá otra vez el laboratorio.", "The image doesn't give the published hash. Download the lab again."))
        ORIGINAL.chmod(0o444)
        # Los hashes de antes de borrar. En un caso real casi nunca los hay.
        textos = armar.contenidos()
        escribir("hashes-antes.csv", "entrada,sha256\n" + "".join(f"{n},{hashlib.sha256(textos[armar.ENTRADAS[n - 3][0]]).hexdigest()}\n" for n in BORRADOS))
        escribir("archivos.csv", ",".join(TABLA) + "\n" + "".join(f"{n}{',' * (len(TABLA) - 1)}\n" for n in BORRADOS))
        escribir("informe.txt", "".join(f"{c}: \n" for c in INFORME))
        escribir("bitacora.csv", ",".join(BITACORA) + "\n")
    except BaseException:
        shutil.rmtree(TRABAJO)
        raise
    print(t("Listo: trabajo/original.img, la imagen del disquete. Hacé una copia y trabajá sobre la copia.", "Done: trabajo/original.img, the image of the floppy disk. Make a copy and work on the copy."))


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
