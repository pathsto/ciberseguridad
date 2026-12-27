#!/usr/bin/env python3
"""Arma el disco de la práctica y las copias que hacen falta.

    python3 disco.py crear [en]      crea trabajo/original.img y las tablas. Con «en», los mensajes van en inglés
    python3 disco.py ejemplo [en]    lo mismo, con el disco y las salidas de la corrida guardada
    python3 disco.py otra            crea trabajo/otra.img, una copia que no coincide
    python3 disco.py donde POSICION  qué hay en esa posición, contada desde 1, en copia.img y en otra.img
    python3 disco.py hash ARCHIVO    el SHA-256 de un archivo, para quien no tiene sha256sum
"""
import csv
import gzip
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from comun import BLOQUE, COLUMNAS, COPIA, DIFERENCIAS, EJEMPLO, FICHA, MONTAJES, ORIGINAL, OTRA, TRABAJO, Aviso, distintos, exigir, leer_inicio, sha256, t

BLOQUES = 4096  # 16 MB
DIAS = {"lunes": "Discos que llegaron", "martes": "La huerta en casa", "miercoles": "Cuentos cortos", "jueves": "Radio escuela",
        "viernes": "La vuelta de la semana", "sabado": "Pedidos de oyentes", "domingo": "Tangos del domingo"}
PENDIENTE = "ultimo-cambio.txt"


def herramienta(nombre):
    """En Debian, los programas de e2fsprogs están en /usr/sbin, que no suele estar en el PATH de una cuenta común."""
    ruta = shutil.which(nombre, path="/usr/sbin:/sbin:" + os.environ.get("PATH", ""))
    if not ruta:
        raise Aviso(t(f"No encuentro {nombre}. Viene con Debian, en el paquete e2fsprogs. Si no estás en Linux, usá las salidas guardadas: python3 disco.py ejemplo",
                      f"I can't find {nombre}. It comes with Debian, in the e2fsprogs package. If you aren't on Linux, use the saved output: python3 disco.py ejemplo en"))
    return ruta


def correr(*args):
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, env={**os.environ, "LC_ALL": "C"})
    if r.returncode != 0:
        raise Aviso(f"{Path(args[0]).name}: {(r.stderr or r.stdout).strip()}")
    return r.stdout


def bloques_distintos(a, b):
    return [i for i in range(BLOQUES) if a[i * BLOQUE:(i + 1) * BLOQUE] != b[i * BLOQUE:(i + 1) * BLOQUE]]


def armar(destino):
    """Una imagen ext4 con un archivo borrado y con el último cambio todavía en el journal, como tras un corte de corriente.

    No hace falta ser root. Se arma el disco de antes y el de después del último cambio. En el de antes se escribe el contenido
    del archivo nuevo, que ext4 guarda primero, y los demás bloques que cambiaron van al journal, sin pasar a su lugar.
    """
    mke2fs, debugfs = herramienta("mke2fs"), herramienta("debugfs")
    with tempfile.TemporaryDirectory() as carpeta:
        tmp = Path(carpeta)
        raiz, antes, despues = tmp / "raiz", tmp / "antes.img", tmp / "despues.img"
        for sub in ("programacion", "notas"):
            (raiz / sub).mkdir(parents=True)
            (raiz / sub).chmod(0o755)
        for dia, programa in DIAS.items():
            (raiz / f"programacion/{dia}.txt").write_text(f"TOTORAL-GRILLA {dia}\n10:00 Ronda de mate\n20:00 {programa}\n", encoding="utf-8")
        (raiz / "notas/borrada.txt").write_text("TOTORAL-BORRADA\nPedir la lista de oyentes del sabado.\n", encoding="utf-8")
        (raiz / "notas/equipo.txt").write_text("TOTORAL-EQUIPO\nEsta computadora arma la programacion.\n", encoding="utf-8")
        for archivo in raiz.rglob("*.txt"):
            archivo.chmod(0o644)
        (tmp / "nuevo").write_text("TOTORAL-PENDIENTE\nEl domingo empieza a las 19:00.\n", encoding="utf-8")
        correr(mke2fs, "-q", "-F", "-t", "ext4", "-b", BLOQUE, "-L", "grilla", "-d", raiz, antes, BLOQUES)
        shutil.copyfile(antes, despues)
        # Primero el nuevo y después el borrado: al revés, el nuevo ocuparía el lugar que dejó el otro.
        correr(debugfs, "-w", "-R", f"write {tmp / 'nuevo'} /programacion/{PENDIENTE}", despues)
        for imagen in (antes, despues):
            correr(debugfs, "-w", "-R", "rm /notas/borrada.txt", imagen)

        a, b = bytearray(antes.read_bytes()), despues.read_bytes()
        al_journal = []
        for i in bloques_distintos(a, b):
            bloque = b[i * BLOQUE:(i + 1) * BLOQUE]
            if i == 0 or b"TOTORAL-PENDIENTE" in bloque:
                a[i * BLOQUE:(i + 1) * BLOQUE] = bloque
            else:
                al_journal.append(i)
        antes.write_bytes(a)
        (tmp / "cambios").write_bytes(b"".join(b[i * BLOQUE:(i + 1) * BLOQUE] for i in al_journal))
        (tmp / "ordenes").write_text(f"journal_open\njournal_write -b {','.join(map(str, al_journal))} {tmp / 'cambios'}\njournal_close\n")
        correr(debugfs, "-w", "-f", tmp / "ordenes", antes)
        if "needs_recovery" not in correr(herramienta("dumpe2fs"), "-h", antes) or b"TOTORAL-BORRADA" not in antes.read_bytes():
            raise Aviso(t("La imagen no quedó con cambios pendientes en su journal. Usá las salidas guardadas.", "The image didn't end up with pending changes in its journal. Use the saved output."))
        shutil.copyfile(antes, destino)


def hoja(nombre, texto):
    (TRABAJO / nombre).write_text(texto, encoding="utf-8")


def preparar(crear_original, en):
    if TRABAJO.exists():
        raise Aviso(t("Ya existe trabajo/. Para empezar otra vez, cambiale el nombre a esa carpeta.", "trabajo/ already exists. To start again, rename that folder."))
    TRABAJO.mkdir()
    try:
        hoja("idioma.txt", "en\n" if en else "es\n")
        crear_original()
        ORIGINAL.chmod(0o444)
    except BaseException:
        shutil.rmtree(TRABAJO)
        raise
    hoja("inicio.json", json.dumps({"creada": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "sha256": sha256(ORIGINAL)}, indent=2) + "\n")
    hoja("montajes.csv", ",".join(COLUMNAS) + "\n" + "".join(f"{m},,,\n" for m in MONTAJES))
    hoja("ficha.txt", "".join(f"{c}: \n" for c in FICHA))
    hoja("diferencias.txt", "".join(f"{c}: \n" for c in DIFERENCIAS))


def crear(en=False):
    preparar(lambda: armar(ORIGINAL), en)
    print(t("Listo: trabajo/original.img, de 16 MB. Es el disco de «grilla». Primero, su hash.", "Done: trabajo/original.img, 16 MB. It is the disk of “grilla”. First, its hash."))


def ejemplo(en=False):
    def desplegar():
        with gzip.open(EJEMPLO / "original.img.gz") as archivo:
            ORIGINAL.write_bytes(archivo.read())
        shutil.copyfile(ORIGINAL, COPIA)
        otra = bytearray(ORIGINAL.read_bytes())
        with (EJEMPLO / "otra.csv").open(encoding="utf-8", newline="") as archivo:
            for fila in csv.DictReader(archivo):
                otra[int(fila["posicion"]) - 1] = int(fila["valor"])
        OTRA.write_bytes(otra)
        hoja("ejemplo.txt", "corrida de ejemplo\n")
    preparar(desplegar, en)
    print(t("Listo: el original, copia.img y otra.img de la corrida guardada. Las salidas están en ejemplo/.", "Done: the original, copia.img and otra.img of the saved run. The output is in ejemplo/."))


def libres():
    """Bloques sin usar y todos en cero, lejos de los archivos."""
    contenido = COPIA.read_bytes()
    candidatos = [i for i in range(3000, BLOQUES - 10) if not any(contenido[i * BLOQUE:(i + 1) * BLOQUE])]
    random.shuffle(candidatos)
    for i in candidatos:
        if "not in use" in correr(herramienta("debugfs"), "-R", f"testb {i}", COPIA):
            return i
    raise Aviso(t("No encontré espacio libre en copia.img.", "I found no free space in copia.img."))


def otra():
    exigir(COPIA, ("Primero hacé la copia con dd.", "First make the copy with dd."))
    if sha256(COPIA) != leer_inicio()["sha256"]:
        raise Aviso(t("copia.img ya no es igual al original. Borrala y hacela de nuevo.", "copia.img is no longer equal to the original. Delete it and make it again."))
    if OTRA.exists():
        raise Aviso(t("Ya existe trabajo/otra.img.", "trabajo/otra.img already exists."))
    contenido = bytearray(COPIA.read_bytes())
    # Un byte en un archivo: 20:00 pasa a 21:00. Los demás, en un bloque que ningún archivo usa.
    contenido[contenido.index(b"20:00 " + DIAS["domingo"].encode()) + 1] = ord("1")
    bloque = libres()
    for lugar in random.sample(range(BLOQUE), random.randint(2, 8)):
        contenido[bloque * BLOQUE + lugar] = random.randint(1, 255)
    OTRA.write_bytes(contenido)
    print(t("Listo: trabajo/otra.img. Alguien dice que es otra copia del mismo disco.", "Done: trabajo/otra.img. Someone says it is another copy of the same disk."))


def alrededor(ruta, posicion):
    """El renglón de texto donde cae la posición, o el valor del byte si no es texto."""
    contenido = ruta.read_bytes()
    inicio = (posicion - 1) // BLOQUE * BLOQUE
    trozo, lugar = contenido[inicio:inicio + BLOQUE], posicion - 1 - inicio
    renglon = trozo[trozo.rfind(b"\n", 0, lugar) + 1:].split(b"\n", 1)[0]
    if re.fullmatch(rb"[\x20-\x7e]{2,200}", renglon):
        return f"«{renglon.decode()}»"
    return t(f"el byte vale {contenido[posicion - 1]}", f"the byte is {contenido[posicion - 1]}")


def donde(texto):
    exigir(OTRA, ("Primero corré: python3 disco.py otra", "First run: python3 disco.py otra"))
    numero = re.sub(r"[.,\s]", "", texto)
    if not numero.isdigit() or not 1 <= int(numero) <= COPIA.stat().st_size:
        raise Aviso(t("La posición es un número, como los de la primera columna de cmp -l.", "The position is a number, like the ones in the first column of cmp -l."))
    posicion = int(numero)
    bloque = (posicion - 1) // BLOQUE
    debugfs = herramienta("debugfs")
    inodo = re.search(rf"^{bloque}\s+(\d+)$", correr(debugfs, "-R", f"icheck {bloque}", COPIA), re.M)
    ruta = re.search(rf"^{inodo[1]}\s+(/.*)$", correr(debugfs, "-R", f"ncheck {inodo[1]}", COPIA), re.M) if inodo else None
    if ruta:
        uso = ruta[1].replace("//", "/")
    elif "not in use" in correr(debugfs, "-R", f"testb {bloque}", COPIA):
        uso = t("ningún archivo: el bloque está libre", "no file: the block is free")
    else:
        uso = t("el propio sistema de archivos", "the filesystem itself")
    print(t(f"posición {posicion}: bloque {bloque}", f"position {posicion}: block {bloque}"))
    print(t(f"lo usa      {uso}", f"used by     {uso}"))
    print(f"copia.img   {alrededor(COPIA, posicion)}")
    print(f"otra.img    {alrededor(OTRA, posicion)}")


if __name__ == "__main__":
    orden, *resto = sys.argv[1:] or [""]
    try:
        if orden in ("crear", "ejemplo") and resto in ([], ["en"]):
            (crear if orden == "crear" else ejemplo)(bool(resto))
        elif orden == "otra" and not resto:
            otra()
        elif orden == "donde" and len(resto) == 1:
            donde(resto[0])
        elif orden == "hash" and len(resto) == 1:
            archivo = Path(resto[0])
            if not archivo.is_file():
                raise Aviso(t(f"No encuentro {archivo}", f"I can't find {archivo}"))
            print(f"{sha256(archivo)}  {resto[0]}")
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(f"{t('FALTA', 'MISSING')}  {aviso}")
