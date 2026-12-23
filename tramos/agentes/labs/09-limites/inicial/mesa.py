"""La mesa de ayuda de una cooperativa ficticia: su base y sus tres herramientas.

No hace falta cambiar este archivo.
"""
import sqlite3
from pathlib import Path

BASE = "mesa.db"
DEMORA = 45  # segundo en el que E-4 termina de actualizarse


def ahora():
    """El segundo de la corrida. laboratorio.py la cambia por el reloj simulado."""
    return 0


def abrir():
    return sqlite3.connect(BASE)


def crear_base():
    """Arma mesa.db de cero: doce equipos, ninguna tarea y ningún aviso."""
    Path(BASE).unlink(missing_ok=True)
    con = abrir()
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, estado TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY, equipo TEXT, accion TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY, area TEXT, texto TEXT);
    """)
    for numero in range(1, 13):
        con.execute("INSERT INTO equipos VALUES (?, 'al día')", (f"E-{numero}",))
    con.commit()
    con.close()


def buscar_equipo(equipo):
    """Lee. No cambia nada."""
    con = abrir()
    fila = con.execute("SELECT estado FROM equipos WHERE id = ?", (equipo,)).fetchone()
    con.close()
    if fila is None:
        return {"error": f"no existe el equipo {equipo}"}
    if equipo == "E-4" and ahora() < DEMORA:
        return {"equipo": equipo, "estado": "actualizando"}
    return {"equipo": equipo, "estado": fila[0]}


def crear_tarea(equipo, accion):
    """Agrega una fila en tareas."""
    con = abrir()
    cursor = con.execute("INSERT INTO tareas (equipo, accion) VALUES (?, ?)", (equipo, accion))
    con.commit()
    con.close()
    return {"tarea": cursor.lastrowid}


def enviar_aviso(area, texto):
    """Simulado: agrega una fila en avisos y no manda nada a nadie."""
    con = abrir()
    cursor = con.execute("INSERT INTO avisos (area, texto) VALUES (?, ?)", (area, texto))
    con.commit()
    con.close()
    return {"aviso": cursor.lastrowid}


def mirar(esperado):
    """Lee la base y dice qué hay hecho y qué falta de lo que se pidió."""
    con = abrir()
    hecho = [f"tarea para {accion} {equipo}" for equipo, accion in
             con.execute("SELECT equipo, accion FROM tareas ORDER BY id")]
    hecho += [f"aviso a {area}" for (area,) in con.execute("SELECT area FROM avisos ORDER BY id")]
    con.close()
    return {"hecho": hecho, "falta": [cosa for cosa in esperado if cosa not in hecho]}


# Lo que se le cuenta al modelo: solo texto.
HERRAMIENTAS = [
    {"nombre": "buscar_equipo", "que_hace": "Dice el estado de un equipo.", "argumentos": ["equipo"]},
    {"nombre": "crear_tarea", "que_hace": "Crea una tarea para un equipo.", "argumentos": ["equipo", "accion"]},
    {"nombre": "enviar_aviso", "que_hace": "Envía un aviso a un área. No se puede deshacer.",
     "argumentos": ["area", "texto"]},
]

# Lo que se queda el programa: qué función corre con cada nombre.
FUNCIONES = {"buscar_equipo": buscar_equipo, "crear_tarea": crear_tarea, "enviar_aviso": enviar_aviso}
