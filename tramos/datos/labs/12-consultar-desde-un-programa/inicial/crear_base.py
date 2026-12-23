# crear_base.py: arma agrupacion.db de cero en esta carpeta. Si ya existe, la reemplaza.
import sqlite3
from pathlib import Path

Path("agrupacion.db").unlink(missing_ok=True)
con = sqlite3.connect("agrupacion.db")
con.executescript("""
CREATE TABLE socios (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    correo TEXT NOT NULL
) STRICT;
CREATE TABLE equipos (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    disponibles INTEGER NOT NULL CHECK (disponibles >= 0)
) STRICT;
CREATE TABLE prestamos (
    id INTEGER PRIMARY KEY,
    socio_id INTEGER NOT NULL REFERENCES socios (id),
    equipo_id INTEGER NOT NULL REFERENCES equipos (id),
    nota TEXT NOT NULL
) STRICT;
INSERT INTO socios VALUES
    (1, 'Marta', 'Luna', 'marta@example.org'),
    (2, 'Bruno', 'D''Angelo', 'bruno@example.org'),
    (3, 'Celia', 'Luna', 'celia@example.org'),
    (4, 'Omar', 'Acosta', 'omar@example.org');
INSERT INTO equipos VALUES
    (1, 'telescopio', 2),
    (2, 'binoculares', 1),
    (3, 'trípode', 0);
INSERT INTO prestamos VALUES (1, 3, 3, 'pata floja');
""")
con.close()
print("agrupacion.db lista")
