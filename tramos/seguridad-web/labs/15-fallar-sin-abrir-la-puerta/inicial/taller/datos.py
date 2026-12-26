"""La base y los datos inventados del principio. No usa Flask."""
import sqlite3
from pathlib import Path

CUENTAS = [(1, "ana", "cliente"), (2, "bruno", "cliente"),
           (3, "tomas", "tecnico"), (4, "carla", "coordinacion")]

# Las reparaciones 1, 3 y 5 son de Ana; la 2 y la 4, de Bruno. Las repara Tomás.
# Bruno autorizó a Ana (la cuenta 1) a ver la 2. En la 4, la lista de autorizadas quedó mal cargada.
REPARACIONES = [
    (1, 1, 3, "pantalla", "Vidrio partido", "Rivas", "2027-03-15", 45000, "en curso", "[]"),
    (2, 2, 3, "revision", "Se apaga sola", "Molina", "2027-03-12", 8000, "en curso", "[1]"),
    (3, 1, 3, "bateria", "No carga", "D'Ávila", "2027-03-11", 30000, "en curso", "[]"),
    (4, 2, 3, "bateria", "No carga de noche", "Molina", "2027-03-14", 30000, "recibida", ""),
    (5, 1, 3, "revision", "Zumba un poco", "Rivas", "2027-03-13", 8000, "recibida", "[]"),
]

REPUESTOS = [("pantalla", 2), ("bateria", 0)]


def conectar(ruta, **opciones):
    con = sqlite3.connect(ruta, **opciones)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def crear(ruta, claves=None):
    """Arma una base nueva. claves lleva el hash de la contraseña de cada cuenta; sin él, no entra."""
    claves = claves or {}
    con = conectar(ruta)
    con.executescript((Path(__file__).parent / "esquema.sql").read_text(encoding="utf-8"))
    con.executemany("INSERT INTO cuentas (id, nombre, rol, clave) VALUES (?, ?, ?, ?)",
                    [(*cuenta, claves.get(cuenta[1])) for cuenta in CUENTAS])
    con.executemany(
        "INSERT INTO reparaciones (id, cliente_id, tecnico_id, tipo, titulo, apellido, fecha, costo,"
        " estado, autorizadas) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", REPARACIONES)
    con.executemany("INSERT INTO repuestos (tipo, cantidad) VALUES (?, ?)", REPUESTOS)
    con.commit()
    con.close()
