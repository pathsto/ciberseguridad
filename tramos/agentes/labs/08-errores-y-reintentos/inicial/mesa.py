"""La mesa de ayuda de una cooperativa ficticia: su base y sus herramientas.

En la parte 4 cambiás dos cosas de este archivo: la columna clave y crear_tarea.
"""
import sqlite3
from pathlib import Path

BASE = "mesa.db"


class Rechazo(Exception):
    """El pedido está mal. No se hizo nada, y el mismo pedido va a dar lo mismo."""


class Ocupada(Exception):
    """La mesa no puede ahora. Avisa antes de empezar: no se hizo nada."""


def crear_base():
    """Arma mesa.db de cero: tres equipos y ninguna tarea."""
    Path(BASE).unlink(missing_ok=True)
    con = sqlite3.connect(BASE)
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT);
        CREATE TABLE tareas (
            id INTEGER PRIMARY KEY,
            equipo TEXT,
            accion TEXT,
            clave TEXT
        );
        INSERT INTO equipos VALUES ('E-1', 'Depósito'),
            ('E-2', 'Administración'), ('E-3', 'Recepción');
    """)
    con.close()


def crear_tarea(equipo, accion, clave=None):
    """Agrega una tarea y devuelve su número."""
    con = sqlite3.connect(BASE)
    try:
        if con.execute("SELECT 1 FROM equipos WHERE id = ?", (equipo,)).fetchone() is None:
            raise Rechazo(f"no existe el equipo {equipo}")
        cursor = con.execute(
            "INSERT INTO tareas (equipo, accion, clave) VALUES (?, ?, ?)",
            (equipo, accion, clave))
        con.commit()
        return {"tarea": cursor.lastrowid}
    finally:
        con.close()


def buscar_por_clave(clave):
    """Pregunta por el estado: la tarea que tiene esa clave, o None. Solo lee."""
    con = sqlite3.connect(BASE)
    fila = con.execute("SELECT id FROM tareas WHERE clave = ?", (clave,)).fetchone()
    con.close()
    return None if fila is None else {"tarea": fila[0]}
