"""Pasa los registros de una carpeta a una sola tabla.

Uso: python3 normalizar.py [carpeta de datos] [base]
     Sin nada más, lee datos/ y escribe eventos.db.
"""
import json
import sqlite3
import sys
from pathlib import Path

from lectores import LECTORES, NoSeEntiende

TABLAS = """
CREATE TABLE IF NOT EXISTS eventos (
    id TEXT PRIMARY KEY NOT NULL,
    hora TEXT NOT NULL,
    hora_llegada TEXT NOT NULL,
    fuente TEXT NOT NULL,
    equipo TEXT NOT NULL,
    actor TEXT,
    en_nombre_de TEXT,
    accion TEXT NOT NULL,
    objeto TEXT,
    resultado TEXT CHECK (resultado IN ('éxito', 'fallo', 'desconocido')),
    origen TEXT,
    original TEXT NOT NULL,
    repite TEXT REFERENCES eventos (id)
);
CREATE TABLE IF NOT EXISTS rechazados (
    id TEXT PRIMARY KEY NOT NULL,
    fuente TEXT NOT NULL,
    motivo TEXT NOT NULL,
    original TEXT NOT NULL
);
"""
YA_ESTA = "SELECT original FROM eventos WHERE id = ? UNION ALL SELECT original FROM rechazados WHERE id = ?"
GUARDAR = """
INSERT INTO eventos (id, hora, hora_llegada, fuente, equipo, actor, en_nombre_de,
                     accion, objeto, resultado, origen, original, repite)
VALUES (:id, :hora, :hora_llegada, :fuente, :equipo, :actor, :en_nombre_de,
        :accion, :objeto, :resultado, :origen, :original, :repite)
"""


def cargar(con, archivo, ficha):
    leer = LECTORES[ficha["formato"]]
    primeras = {}  # línea sin la hora de llegada -> id de la primera
    nuevas = {"eventos": 0, "rechazados": 0}
    with open(archivo, encoding="utf-8") as lineas:
        for numero, linea in enumerate(lineas, start=1):
            original = linea.rstrip("\n")
            id_ = f"{archivo.name}:{numero}"
            guardada = con.execute(YA_ESTA, (id_, id_)).fetchone()
            if guardada and guardada[0] != original:
                raise SystemExit(f"{id_} cambió desde la última carga. No guardé nada: "
                                 "revisá si reemplazaron el archivo.")
            try:
                evento = leer(original, ficha)
            except NoSeEntiende as motivo:
                if not guardada:
                    con.execute("INSERT INTO rechazados VALUES (?, ?, ?, ?)",
                                (id_, ficha["fuente"], str(motivo), original))
                    nuevas["rechazados"] += 1
                continue
            primera = primeras.setdefault(evento.pop("comparar"), id_)
            if not guardada:
                evento.update(id=id_, fuente=ficha["fuente"], original=original,
                              repite=None if primera == id_ else primera)
                con.execute(GUARDAR, evento)
                nuevas["eventos"] += 1
    return nuevas


def main(datos="datos", base="eventos.db"):
    fichas = json.loads((Path(datos) / "fuentes.json").read_text("utf-8"))
    con = sqlite3.connect(base)
    con.executescript(TABLAS)
    with con:  # se guarda todo junto, o nada si algo falla
        for nombre, ficha in fichas.items():
            try:
                nuevas = cargar(con, Path(datos) / nombre, ficha)
            except NotImplementedError:
                print(f"{nombre}: falta completar su lector")
                continue
            print(f"{nombre}: eventos nuevos {nuevas['eventos']}, rechazados nuevos {nuevas['rechazados']}")
    con.close()


if __name__ == "__main__":
    main(*sys.argv[1:])
