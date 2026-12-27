#!/usr/bin/env python3
"""Crea trabajo/, con el expediente, una copia de la carpeta de la radio y los archivos para completar.

    python3 preparar.py [en]      con «en», los textos y los mensajes van en inglés
"""
import shutil
import sys

from comun import BITACORA, CAMBIOS, CARPETA, FALLAS, INFORME, PASADAS, TRABAJO, Aviso, publicado, t

EXPEDIENTE = ("linea-de-tiempo.csv", "pantallas.txt", "propuestas.txt", "situaciones.txt", "telefonos.txt")


def preparar(lengua):
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar otra vez, cambiale el nombre a esa carpeta.", "trabajo/ already exists. To start again, rename that folder."))
    (TRABAJO / "expediente").mkdir(parents=True)
    (TRABAJO / "carpeta").mkdir()

    def escribir(nombre, texto):
        with (TRABAJO / nombre).open("w", encoding="utf-8", newline="\n") as archivo:
            archivo.write(texto)

    try:
        escribir("idioma.txt", lengua + "\n")
        for nombre in EXPEDIENTE:
            escribir(f"expediente/{nombre}", publicado(nombre).read_text(encoding="utf-8"))
        for nombre in CARPETA:
            escribir(f"carpeta/{nombre}", publicado(f"carpeta/{nombre}").read_text(encoding="utf-8"))
        escribir("informe.txt", "\n".join(f"# {parte}\n" + "".join(f"{c}: \n" for c in campos) for parte, campos in INFORME.items()))
        escribir("fallas.csv", ",".join(FALLAS) + "\n")
        escribir("pasadas.csv", ",".join(PASADAS) + "\n" + "".join(f"P{n},,\n" for n in range(1, 9)))
        escribir("cambios.csv", ",".join(CAMBIOS) + "\n")
        escribir("bitacora.csv", ",".join(BITACORA) + "\n")
    except BaseException:
        shutil.rmtree(TRABAJO)
        raise
    print(t("Listo. En trabajo/expediente/ está lo que se lee, y en trabajo/carpeta/, lo que vas a corregir.", "Done. trabajo/expediente/ has what you read, and trabajo/carpeta/, what you are going to correct."))


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["en"]):
        sys.exit(__doc__)
    try:
        preparar("en" if sys.argv[1:] else "es")
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
