#!/usr/bin/env python3
"""Corre un comando en el equipo que se investiga y guarda acá su salida, la hora y el hash.

    python3 guardar.py preparar [en]                          crea trabajo/ con la tabla para completar
    python3 guardar.py equipo ssh -p 2222 USUARIO@127.0.0.1   cómo se llega al equipo
    python3 guardar.py antes ARCHIVO "COMANDO"                junta algo antes de reiniciar
    python3 guardar.py despues ARCHIVO "COMANDO"              junta algo después de reiniciar
    python3 guardar.py antes cuaderno                         trae lo que anotó la escena al empezar (y despues cuaderno)
    python3 guardar.py ejemplo                                copia una corrida guardada, para quien no usa la máquina virtual

Se usa en tu computadora, no en el equipo que se investiga.
"""
import csv
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone

from comun import (AQUI, COLUMNAS, CUADERNO, RASTROS, COLUMNAS_TABLA, TRABAJO, Aviso, arranque_de, faltas_tabla, huella,
                   leer_recoleccion, leer_tabla, t)

TABLA, PREDICCION, EQUIPO = TRABAJO / "tabla.csv", TRABAJO / "tabla-antes-de-mirar.csv", TRABAJO / "equipo.json"
# Una sola conexión: los datos del comienzo, y dos archivos que dicen si el equipo volvió a arrancar.
PEDIR_CUADERNO = "cat ~/totoral-escena/inicio.json && echo --- && cat /proc/sys/kernel/random/boot_id /proc/1/stat"


def preparar(*opciones):
    if TRABAJO.exists() and any(TRABAJO.iterdir()):
        raise Aviso(t("Ya existe trabajo/. Para empezar de nuevo, cambiale el nombre.", "trabajo/ already exists. To start again, rename it."))
    TRABAJO.mkdir(exist_ok=True)
    (TRABAJO / "idioma.txt").write_text("en\n" if "en" in opciones else "es\n", encoding="utf-8")
    TABLA.write_text(",".join(COLUMNAS_TABLA) + "\n" + "".join(f"{r},,,,\n" for r in RASTROS), encoding="utf-8")
    print(t("Listo: completá trabajo/tabla.csv.", "Done: complete trabajo/tabla.csv."))


def equipo(*prefijo):
    if not TRABAJO.is_dir():
        raise Aviso(t("Primero: python3 guardar.py preparar", "First: python3 guardar.py preparar en"))
    if not prefijo:
        raise Aviso(t("Falta cómo se llega, por ejemplo: python3 guardar.py equipo ssh -p 2222 maia@127.0.0.1",
                      "How to reach it is missing, for example: python3 guardar.py equipo ssh -p 2222 maia@127.0.0.1"))
    EQUIPO.write_text(json.dumps(list(prefijo)) + "\n", encoding="utf-8")
    print(t("Anotado. Los comandos van a correr con: ", "Noted. Commands will run with: ") + " ".join(prefijo))


def congelar():
    """La primera vez que se mira, guarda la predicción como estaba."""
    if PREDICCION.exists():
        return
    faltas = faltas_tabla(leer_tabla(TABLA))
    if faltas:
        raise Aviso(t("Primero completá la tabla, sin mirar el equipo:\n  ", "First complete the table, without looking at the machine:\n  ") + "\n  ".join(faltas))
    shutil.copyfile(TABLA, PREDICCION)
    print(t("Guardé tu predicción en trabajo/tabla-antes-de-mirar.csv.", "I saved your prediction in trabajo/tabla-antes-de-mirar.csv."))


def correr(comando):
    if not EQUIPO.is_file():
        raise Aviso(t("Falta decir cómo se llega al equipo: python3 guardar.py equipo …", "I need to know how to reach the machine: python3 guardar.py equipo …"))
    prefijo = json.loads(EQUIPO.read_text(encoding="utf-8"))
    try:
        return subprocess.run([*prefijo, comando], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except FileNotFoundError:
        raise Aviso(t(f"No encuentro el programa «{prefijo[0]}» en esta computadora.", f"I can't find the program “{prefijo[0]}” on this computer."))


def juntar(etapa, archivo="", *comando):
    if etapa == "despues" and not (TRABAJO / "antes" / "recoleccion.csv").is_file():
        raise Aviso(t("Todavía no juntaste nada antes de reiniciar.", "You haven't collected anything before restarting yet."))
    congelar()
    carpeta = TRABAJO / etapa
    if archivo == "cuaderno":
        r = correr(PEDIR_CUADERNO)
        try:
            inicio, ahora = r.stdout.decode("utf-8").split("---\n")
            datos = {"inicio": json.loads(inicio), "arranque": arranque_de(ahora)}
        except (ValueError, IndexError):
            raise Aviso(t("No pude traer el cuaderno de la escena.\n", "I couldn't bring the scene's notebook.\n") + r.stderr.decode("utf-8", "replace"))
        carpeta.mkdir(exist_ok=True)
        (carpeta / CUADERNO).write_text(json.dumps(datos, indent=1) + "\n", encoding="utf-8")
        print(t(f"Guardado: {etapa}/{CUADERNO}. No lo abras: tiene las respuestas.", f"Saved: {etapa}/{CUADERNO}. Don't open it: it has the answers."))
        return
    if not re.fullmatch(r"[\w-][\w.-]*", archivo) or not comando:
        raise Aviso(t(f'Se usa así: python3 guardar.py {etapa} conexiones.txt "ss -tnp"', f'Use it like this: python3 guardar.py {etapa} conexiones.txt "ss -tnp"'))
    if (carpeta / archivo).exists() or archivo in (CUADERNO, "recoleccion.csv"):
        raise Aviso(t(f"Ya existe {etapa}/{archivo}: lo juntado no se pisa. Usá otro nombre.", f"{etapa}/{archivo} already exists: what was collected isn't overwritten. Use another name."))
    texto = " ".join(comando)
    hora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    r = correr(texto)
    error = r.stderr.decode("utf-8", "replace").strip()
    if r.returncode == 255 and not r.stdout:
        raise Aviso(t("No se pudo llegar al equipo. No guardé nada.\n", "The machine couldn't be reached. I saved nothing.\n") + error)
    # Si el comando falla sin mostrar nada, lo que dijo el error es el resultado.
    contenido = r.stdout or (error + "\n" if error else "").encode()
    carpeta.mkdir(exist_ok=True)
    (carpeta / archivo).write_bytes(contenido)
    filas = leer_recoleccion(carpeta)
    nuevo = not filas
    with (carpeta / "recoleccion.csv").open("a", encoding="utf-8", newline="") as salida:
        escribir = csv.writer(salida, lineterminator="\n")
        if nuevo:
            escribir.writerow(COLUMNAS)
        escribir.writerow([len(filas) + 1, hora, archivo, huella(contenido), r.returncode, texto])
    print(f"{hora}  {etapa}/{archivo}  {len(contenido)} bytes\nsha256 {huella(contenido)}")
    if error:
        print(t("El equipo avisó: ", "The machine said: ") + error)
    if r.returncode:
        print(t(f"El comando terminó con {r.returncode}. Eso también es un resultado, y quedó anotado.", f"The command ended with {r.returncode}. That is a result too, and it is noted."))


def ejemplo():
    congelar()
    for etapa in ("antes", "despues"):
        if (TRABAJO / etapa).exists():
            raise Aviso(t(f"Ya existe trabajo/{etapa}. Para usar el ejemplo, empezá con un trabajo/ nuevo.", f"trabajo/{etapa} already exists. To use the example, start with a new trabajo/."))
    for etapa in ("antes", "despues"):
        shutil.copytree(AQUI / "ejemplo" / etapa, TRABAJO / etapa)
    (TRABAJO / "ejemplo.txt").write_text("sí\n", encoding="utf-8")
    print(t("Copié la corrida de ejemplo en trabajo/antes y trabajo/despues. No abras despues/ todavía.",
            "I copied the example run to trabajo/antes and trabajo/despues. Don't open despues/ yet."))


if __name__ == "__main__":
    orden, resto = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    try:
        if orden in ("preparar", "equipo"):
            {"preparar": preparar, "equipo": equipo}[orden](*resto)
        elif orden == "ejemplo":
            ejemplo()
        elif orden in ("antes", "despues"):
            juntar(orden, *resto)
        else:
            sys.exit(__doc__)
    except Aviso as aviso:
        sys.exit(str(aviso))
