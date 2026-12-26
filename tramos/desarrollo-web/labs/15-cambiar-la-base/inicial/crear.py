"""Crea una base de práctica en la versión 0, con arreglos inventados.
Creates a practice database in version 0, with made-up repairs.

    python3 crear.py arreglos.db
"""
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

PERSONAS = [(1, "olmo", "Olmo", "vive"), (2, "tala", "Tala", "vive"),
            (3, "taller", "Taller", "mantenimiento"), (4, "agente", "Agente", "agente")]
COSAS = ["Canilla que gotea", "Luz quemada", "Baranda floja", "Portero que no suena", "Puerta que no cierra",
         "Baldosa rota", "Vidrio rajado"]
SECTORES = ["Patio", "Pasillo", "Escalera", "Entrada", "Garaje"]
ESTADOS = ["cerrado", "cerrado", "en_curso", "nuevo"]


def crear(ruta, cuantos=300):
    con = sqlite3.connect(ruta)
    con.executescript(Path(__file__).with_name("esquema.sql").read_text(encoding="utf-8"))
    con.executemany("INSERT INTO personas (id, usuario, nombre, rol) VALUES (?, ?, ?, ?)", PERSONAS)
    inicio = datetime(2027, 1, 4, 8, 30)
    for n in range(cuantos):
        cosa, sector = COSAS[n % len(COSAS)], SECTORES[n % len(SECTORES)]
        con.execute(
            "INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por, creado_en) VALUES (?, ?, ?, ?, ?, ?)",
            (cosa, f"{cosa}. Aviso {n + 1}.", sector, ESTADOS[n % len(ESTADOS)], 1 + n % 2,
             (inicio + timedelta(hours=7 * n)).strftime("%Y-%m-%d %H:%M")))
    con.commit()
    con.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("python3 crear.py arreglos.db")
    if Path(sys.argv[1]).exists():
        sys.exit(f"{sys.argv[1]} ya existe: no lo toco. / {sys.argv[1]} already exists: I'm leaving it alone.")
    crear(sys.argv[1])
    print("personas: 4, arreglos: 300, user_version: 0")
