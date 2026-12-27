#!/usr/bin/env python3
"""Las fechas de un archivo.

    python3 fechas.py preparar [en]     crea trabajo/, con los archivos para completar
    python3 fechas.py mirar ARCHIVO     las cuatro fechas, en UTC. Sirve si tu stat no las muestra
    python3 fechas.py repetir           hace las diez pruebas en una carpeta propia y muestra qué cambió
"""
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from comun import (COLUMNAS_BITACORA, COLUMNAS_FICHAS, COLUMNAS_OBSERVADO, COLUMNAS_PREDICCION, FECHAS, FECHAS_EN, OPERACIONES, TRABAJO, Aviso,
                   cuatro_fechas, en_utc, t)
from datos import ENTRADA, FICHAS, texto_fichas

PAUSA = 2  # segundos entre una prueba y la siguiente
PEDIDA, PEDIDA_SEGUNDOS = "2019-04-02T15:20:10Z", 1554218410
EN = {"ahora": "now", "igual": "same", "original": "original", "pedida": "given", "otra": "other", "-": "-"}


def preparar(en):
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar otra vez, cambiale el nombre a esa carpeta.", "trabajo/ already exists. To start again, rename that folder."))
    TRABAJO.mkdir()

    def escribir(nombre, renglones):
        (TRABAJO / nombre).write_text("\n".join(renglones) + "\n", encoding="utf-8")

    escribir("idioma.txt", ["en" if en else "es"])
    (TRABAJO / "carpeta").mkdir()
    for nombre, columnas in (("prediccion.csv", COLUMNAS_PREDICCION), ("observado.csv", COLUMNAS_OBSERVADO)):
        escribir(nombre, [",".join(columnas), *(o + "," * (len(columnas) - 1) for o in OPERACIONES)])
    escribir("fichas.txt", texto_fichas(en))
    escribir("fichas.csv", [",".join(COLUMNAS_FICHAS), *(f"{n},,," for n in FICHAS)])
    escribir("bitacora.csv", [",".join(COLUMNAS_BITACORA), ENTRADA[1 if en else 0]])
    print(t("Listo: trabajo/. Las pruebas a mano van en trabajo/carpeta/.", "Done: trabajo/. The tests by hand go in trabajo/carpeta/ (folder)."))


def mirar(ruta):
    if not Path(ruta).exists():
        raise Aviso(t(f"No encuentro {ruta}", f"I can't find {ruta}"))
    for es, en, valor in zip(FECHAS, FECHAS_EN, cuatro_fechas(ruta).values()):
        print(f"{t(es, en):<11} {en_utc(valor)}")


def sistema(ruta):
    """El sistema de archivos de una carpeta y sus opciones, según la tabla de montajes."""
    ruta, mejor = os.path.realpath(ruta), ("", "?", "")
    try:
        if os.path.exists("/proc/self/mounts"):
            with open("/proc/self/mounts", encoding="utf-8") as tabla:
                partes = [r.split() for r in tabla]
            montajes = [(p[1].replace("\\040", " "), p[2], p[3]) for p in partes]
        else:
            salida = subprocess.run(["mount"], capture_output=True, text=True).stdout
            montajes = [(m[1], m[2], m[3].strip(", ")) for m in re.finditer(r" on (.+?) \((\w+)(.*?)\)", salida)]
    except OSError:
        return "?", ""
    for punto, tipo, opciones in montajes:
        try:
            mismo = os.stat(punto).st_dev == os.stat(ruta).st_dev
        except OSError:
            continue
        if mismo and len(punto) >= len(mejor[0]):
            mejor = (punto, tipo, opciones)
    return mejor[1], mejor[2]


def decir(valor, antes, inicio):
    """Una palabra para una fecha: ahora, igual o la del original, la pedida, otra, o «-» si no se ve."""
    if valor is None:
        return "-"
    if valor >= inicio - 1.2:  # el nacimiento viene sin fracciones, y entre prueba y prueba hay más que eso
        return "ahora"
    if antes is not None and int(valor) == int(antes):
        return "igual"
    return "pedida" if int(valor) == PEDIDA_SEGUNDOS else "otra"


def repetir():
    if not TRABAJO.is_dir():
        raise Aviso(t("Todavía no hay trabajo/. Corré: python3 fechas.py preparar", "There is no trabajo/ yet. Run: python3 fechas.py preparar en"))
    carpeta = TRABAJO / "repeticion"
    shutil.rmtree(carpeta, ignore_errors=True)
    (carpeta / "sacado").mkdir(parents=True)
    a, b = "grilla.txt", "grilla-lunes.txt"

    def escribir(texto, modo):
        with open(carpeta / a, modo, encoding="utf-8") as f:
            f.write(texto)

    # operación, qué hace, qué archivo se mira y con cuál se compara. Si se compara con otro, es una copia.
    pruebas = [
        ("crear", lambda: escribir("Lunes 9:00 Noticias\n", "x"), a, None),
        ("agregar", lambda: escribir("Lunes 10:00 Folclore\n", "a"), a, a),
        ("leer", ["cat", a], a, a),
        ("leer-otra-vez", ["cat", a], a, a),
        ("permisos", ["chmod", "600", a], a, a),
        ("renombrar", ["mv", a, b], b, a),
        ("cp", ["cp", b, "copia.txt"], "copia.txt", b),
        ("cp-p", ["cp", "-p", b, "conservada.txt"], "conservada.txt", b),
        ("tar", ["tar", "-xf", "grilla.tar", "-C", "sacado"], f"sacado/{b}", b),
        ("touch", ["touch", "-d", PEDIDA, b], b, b),
    ]
    tipo, opciones = sistema(carpeta)
    print(t("Sistema de archivos: ", "File system: ") + tipo + (f" ({opciones})" if opciones else ""))
    print(t(f"Diez pruebas, con {PAUSA} segundos entre una y otra…", f"Ten tests, {PAUSA} seconds apart…"))
    print(f"\n{t('operacion', 'operation'):<14}" + "".join(f"{f:<12}" for f in t(FECHAS, FECHAS_EN)).rstrip())
    filas = []
    for nombre, orden, mirado, original in pruebas:
        if nombre == "tar":
            subprocess.run(["tar", "-cf", "grilla.tar", b], cwd=carpeta, check=True)
        time.sleep(PAUSA)
        antes = cuatro_fechas(carpeta / original) if original else dict.fromkeys(FECHAS)
        inicio = time.time()
        if callable(orden):
            orden()
        else:
            subprocess.run(orden, cwd=carpeta, check=True, stdout=subprocess.DEVNULL)
        despues = cuatro_fechas(carpeta / mirado)
        palabras = [decir(despues[f], antes[f], inicio) for f in FECHAS]
        if nombre in ("cp", "cp-p", "tar"):
            palabras = ["original" if p == "igual" else p for p in palabras]
        filas.append(",".join((nombre, *palabras)))
        print(f"{nombre:<14}" + "".join(f"{t(p, EN[p]):<12}" for p in palabras).rstrip(), flush=True)
    (TRABAJO / "repeticion.csv").write_text("\n".join([",".join(COLUMNAS_PREDICCION), *filas]) + "\n", encoding="utf-8")


if __name__ == "__main__":
    args = sys.argv[1:]
    try:
        if args in (["preparar"], ["preparar", "en"]):
            preparar(len(args) == 2)
        elif len(args) == 2 and args[0] == "mirar":
            mirar(args[1])
        elif args == ["repetir"]:
            repetir()
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"{t('FALLA', 'FAIL')}  {error}")
