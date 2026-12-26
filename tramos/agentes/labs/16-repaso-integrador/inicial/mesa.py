"""La mesa de ayuda de una cooperativa ficticia: su base y las tres herramientas.

No hace falta cambiar este archivo. Los nombres y los teléfonos son inventados.
"""
import sqlite3
from pathlib import Path

BASE = "mesa.db"
_cortes = 0


class SinRespuesta(Exception):
    """Pasó el tiempo de espera (timeout) y la herramienta no contestó: no se sabe si lo hizo."""


def crear_base(cortes=0):
    """Arma mesa.db de cero. Con cortes=1, el primer cambio se guarda y su respuesta se pierde."""
    global _cortes
    _cortes = cortes
    Path(BASE).unlink(missing_ok=True)
    con = sqlite3.connect(BASE)
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT, estado TEXT, contacto TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY, clave TEXT UNIQUE, equipo TEXT, accion TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY, clave TEXT UNIQUE, area TEXT, texto TEXT);
        INSERT INTO equipos VALUES ('E-1', 'Depósito', 'al día', 'Ramiro, 555-0117'),
            ('E-2', 'Administración', 'faltan actualizaciones', 'Nélida, 555-0142'),
            ('E-3', 'Administración', 'no enciende', 'Irma, 555-0163');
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


def _agregar(tabla, clave, columnas, valores):
    """Agrega una fila, salvo que ya exista una con esa clave. Devuelve su número."""
    global _cortes
    con = sqlite3.connect(BASE)
    try:
        con.execute(f"INSERT OR IGNORE INTO {tabla} (clave, {columnas}) VALUES (?, ?, ?)", (clave, *valores))
        con.commit()
        numero = con.execute(f"SELECT id FROM {tabla} WHERE clave = ?", (clave,)).fetchone()[0]
    finally:
        con.close()
    if _cortes:
        _cortes -= 1
        raise SinRespuesta()
    return numero


# Lo que quedó en la base, sin pasar por el agente.

def tareas():
    """Todas las tareas, como [("E-2", "revisar")]. Si no hay ninguna, []."""
    return leer("SELECT equipo, accion FROM tareas ORDER BY id")


def avisos():
    """Todos los avisos, como [("Administración", "Hoy vemos E-2.")]. Si no hay, []."""
    return leer("SELECT area, texto FROM avisos ORDER BY id")


# Las tres herramientas del agente. La clave la pone el programa, no el modelo.

def buscar_equipo(clave, equipo):
    """Dice el área, el estado y el contacto de un equipo. Solo lee: la clave no le hace falta."""
    filas = leer("SELECT area, estado, contacto FROM equipos WHERE id = ?", (equipo,))
    if not filas:
        return {"error": "no existe ese equipo"}
    area, estado, contacto = filas[0]
    return {"equipo": equipo, "area": area, "estado": estado, "contacto": contacto}


def crear_tarea(clave, equipo, accion):
    """Crea una tarea para un equipo."""
    return {"tarea": _agregar("tareas", clave, "equipo, accion", (equipo, accion))}


def enviar_aviso(clave, area, texto):
    """Envía un aviso a un área. No se puede deshacer."""
    # Simulado: agrega una fila y no le manda nada a nadie.
    return {"aviso": _agregar("avisos", clave, "area, texto", (area, texto))}


FUNCIONES = {"buscar_equipo": buscar_equipo, "crear_tarea": crear_tarea, "enviar_aviso": enviar_aviso}
