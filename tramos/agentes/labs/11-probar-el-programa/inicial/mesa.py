"""La mesa de ayuda de una cooperativa ficticia: su base y las tres herramientas.

No hace falta cambiar este archivo.
"""
import sqlite3
from pathlib import Path

BASE = "mesa.db"


def crear_base():
    """Arma mesa.db de cero: tres equipos, ninguna tarea y ningún aviso."""
    Path(BASE).unlink(missing_ok=True)
    con = sqlite3.connect(BASE)
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT, estado TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY, equipo TEXT, accion TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY, area TEXT, texto TEXT);
        INSERT INTO equipos VALUES ('E-1', 'Depósito', 'al día'),
            ('E-2', 'Administración', 'faltan actualizaciones'),
            ('E-3', 'Administración', 'no enciende');
    """)
    con.commit()
    con.close()


def leer(sql, valores=()):
    """Consulta la base y devuelve una lista de filas."""
    con = sqlite3.connect(BASE)
    try:
        return con.execute(sql, valores).fetchall()
    finally:
        con.close()


def agregar(sql, valores):
    """Agrega una fila y devuelve su número."""
    con = sqlite3.connect(BASE)
    try:
        cursor = con.execute(sql, valores)
        con.commit()
        return cursor.lastrowid
    finally:
        con.close()


# Para las pruebas: lo que quedó en la base, sin pasar por el agente.

def tareas():
    """Todas las tareas, como [("E-2", "revisar")]. Si no hay ninguna, []."""
    return leer("SELECT equipo, accion FROM tareas ORDER BY id")


def avisos():
    """Todos los avisos, como [("Administración", "Hoy vemos E-2.")]. Si no hay, []."""
    return leer("SELECT area, texto FROM avisos ORDER BY id")


# Las tres herramientas del agente.

def buscar_equipo(equipo):
    """Dice el área y el estado de un equipo. No cambia nada."""
    filas = leer("SELECT area, estado FROM equipos WHERE id = ?", (equipo,))
    if not filas:
        return {"error": f"no existe el equipo {equipo}"}
    return {"equipo": equipo, "area": filas[0][0], "estado": filas[0][1]}


def crear_tarea(equipo, accion):
    """Crea una tarea para un equipo."""
    return {"tarea": agregar("INSERT INTO tareas (equipo, accion) VALUES (?, ?)", (equipo, accion))}


def enviar_aviso(area, texto):
    """Envía un aviso a un área. No se puede deshacer."""
    # Simulado: agrega una fila y no le manda nada a nadie.
    return {"aviso": agregar("INSERT INTO avisos (area, texto) VALUES (?, ?)", (area, texto))}


FUNCIONES = {"buscar_equipo": buscar_equipo, "crear_tarea": crear_tarea, "enviar_aviso": enviar_aviso}
