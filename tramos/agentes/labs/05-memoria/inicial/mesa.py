"""La mesa de ayuda de una cooperativa ficticia: su base y sus tres herramientas.

No hace falta cambiar este archivo.
"""
import sqlite3
from pathlib import Path

BASE = "mesa.db"
HOY = "2026-06-15"  # la fecha del caso, fija para que a todos les dé lo mismo


def crear_base():
    """Arma mesa.db de cero: tres equipos, un encargo, ningún paso y seis notas."""
    Path(BASE).unlink(missing_ok=True)
    con = sqlite3.connect(BASE)
    con.executescript("""
        CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT, estado TEXT);
        CREATE TABLE tareas (id INTEGER PRIMARY KEY, equipo TEXT, accion TEXT);
        CREATE TABLE avisos (id INTEGER PRIMARY KEY, area TEXT, texto TEXT);
        INSERT INTO equipos VALUES ('E-1', 'Depósito', 'al día'),
            ('E-2', 'Administración', 'faltan actualizaciones'),
            ('E-3', 'Recepción', 'al día');

        -- El estado de cada encargo: qué se pidió y qué pasos ya se hicieron.
        CREATE TABLE encargos (id INTEGER PRIMARY KEY, persona TEXT, texto TEXT);
        CREATE TABLE pasos (id INTEGER PRIMARY KEY, encargo INTEGER, pedido TEXT, resultado TEXT);
        INSERT INTO encargos VALUES
            (1, 'Nadia', 'Creá una tarea para actualizar E-2 y avisale al área.');

        -- Las notas: lo que se guarda para otros encargos.
        CREATE TABLE notas (id INTEGER PRIMARY KEY, pertenece TEXT, tema TEXT, dato TEXT,
                            origen TEXT, anotada TEXT, vence TEXT);
        INSERT INTO notas VALUES
            (1, 'Nadia', 'horario', 'a la mañana', 'persona', '2026-03-02', '2026-04-01'),
            (2, 'Nadia', 'área de E-2', 'Administración', 'base', '2026-06-08', '2026-07-08'),
            (3, 'Nadia', 'área de E-2', 'Recepción', 'persona', '2026-06-11', '2026-07-11'),
            (4, 'Bruno', 'horario', 'después de las 18', 'persona', '2026-06-10', '2026-07-10'),
            (5, 'Nadia', 'urgencia', 'puede esperar un mes', 'modelo', '2026-06-12', '2026-07-12'),
            (6, 'Nadia', 'forma de avisar', 'por correo', 'persona', '2026-06-09', '2026-07-09');
    """)
    con.commit()
    con.close()


def buscar_equipo(equipo):
    """Lee. No cambia nada."""
    con = sqlite3.connect(BASE)
    fila = con.execute("SELECT area, estado FROM equipos WHERE id = ?", (equipo,)).fetchone()
    con.close()
    if fila is None:
        return {"error": f"no existe el equipo {equipo}"}
    return {"equipo": equipo, "area": fila[0], "estado": fila[1]}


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
    {"nombre": "buscar_equipo", "que_hace": "Dice el área y el estado de un equipo.",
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
