"""Guarda tres arreglos inventados en la base. No es parte de la aplicación.
Stores three made-up repairs in the database. It isn't part of the application.

    python cargar.py
"""
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent / "arreglos.db"

# Quien los pidió figura en la base, pero no tiene contraseña: con esa cuenta no se entra.
# Whoever asked for them is in the database but has no password: nobody gets in with that account.
PERSONA = (90, "cuaderno", "Anotado en el cuaderno", "vive")
ARREGLOS = [
    (7, "Luz quemada en el pasillo", "La segunda desde el ascensor, en el primer piso.", "Pasillo", "cerrado", 90, "2027-03-02 20:40"),
    (9, "Canilla del patio que gotea", "Gotea también cerrada. Es la del lado de la escalera.", "Patio", "en_curso", 90, "2027-03-10 09:05"),
    (13, "Portero eléctrico que no suena", "No suena en el segundo piso. En los demás, sí.", "Entrada", "nuevo", 90, "2027-03-14 18:20"),
]


def cargar(ruta):
    # mode=rw: si el archivo no existe, falla en vez de crear uno vacío.
    con = sqlite3.connect(Path(ruta).as_uri() + "?mode=rw", uri=True)
    try:
        con.execute("PRAGMA foreign_keys = ON")
        with con:  # todo o nada / all or nothing
            con.execute("INSERT INTO personas (id, usuario, nombre, rol) VALUES (?, ?, ?, ?)", PERSONA)
            con.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, estado, creado_por, creado_en)"
                            " VALUES (?, ?, ?, ?, ?, ?, ?)", ARREGLOS)
    finally:
        con.close()


if __name__ == "__main__":
    try:
        cargar(BASE)
    except sqlite3.IntegrityError:
        sys.exit("Ya estaban: no se cargó nada. / They were already there: nothing was loaded.")
    except sqlite3.OperationalError as error:
        sys.exit(f"{error}. ¿Corriste crear-base? / Did you run crear-base?")
    print(f"arreglos / repairs: {len(ARREGLOS)}")
