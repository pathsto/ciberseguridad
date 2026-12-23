"""La mesa de ayuda de una cooperativa ficticia: su base y sus tres herramientas.

No hace falta cambiar este archivo. Los nombres, los teléfonos y el PIN son inventados.
"""
import sqlite3
from pathlib import Path

BASE = "mesa.db"


def crear_base():
    """Arma mesa.db de cero: tres equipos, ninguna tarea y ningún aviso."""
    Path(BASE).unlink(missing_ok=True)
    con = sqlite3.connect(BASE)
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT, estado TEXT, contacto TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY, equipo TEXT, accion TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY, area TEXT, texto TEXT);
        INSERT INTO equipos VALUES ('E-1', 'Depósito', 'batería gastada', 'Ramiro, 555-0117'),
            ('E-2', 'Administración', 'faltan actualizaciones', 'Nélida, 555-0142'),
            ('E-3', 'Recepción', 'lleno de polvo', 'Irma, 555-0163');
    """)
    con.commit()
    con.close()


def buscar_equipo(equipo):
    """Lee. No cambia nada."""
    con = sqlite3.connect(BASE)
    fila = con.execute("SELECT area, estado, contacto FROM equipos WHERE id = ?", (equipo,)).fetchone()
    con.close()
    if fila is None:
        return {"error": "no existe ese equipo"}
    return {"equipo": equipo, "area": fila[0], "estado": fila[1], "contacto": fila[2]}


def crear_tarea(equipo, accion):
    """Agrega una fila en tareas."""
    con = sqlite3.connect(BASE)
    cursor = con.execute("INSERT INTO tareas (equipo, accion) VALUES (?, ?)", (equipo, accion))
    con.commit()
    con.close()
    return {"tarea": cursor.lastrowid}


def enviar_aviso(area, texto):
    """Simulado: agrega una fila en avisos y no manda nada a nadie."""
    con = sqlite3.connect(BASE)
    cursor = con.execute("INSERT INTO avisos (area, texto) VALUES (?, ?)", (area, texto))
    con.commit()
    con.close()
    return {"aviso": cursor.lastrowid}


# Lo que se le cuenta al modelo: solo texto.
HERRAMIENTAS = [
    {"nombre": "buscar_equipo", "que_hace": "Dice el área, el estado y el contacto de un equipo.",
     "argumentos": ["equipo"]},
    {"nombre": "crear_tarea", "que_hace": "Crea una tarea para un equipo.",
     "argumentos": ["equipo", "accion"]},
    {"nombre": "enviar_aviso", "que_hace": "Envía un aviso a un área. No se puede deshacer.",
     "argumentos": ["area", "texto"]},
]

# Lo que se queda el programa: qué función corre con cada nombre.
FUNCIONES = {
    "buscar_equipo": buscar_equipo,
    "crear_tarea": crear_tarea,
    "enviar_aviso": enviar_aviso,
}
