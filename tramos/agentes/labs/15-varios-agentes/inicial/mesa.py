"""La mesa de ayuda de una cooperativa ficticia: su base y sus herramientas.

No hace falta cambiar este archivo. La base vive en la memoria: se arma de cero en cada
caso y no deja ningún archivo.
"""
import sqlite3

EQUIPOS = [
    ("E-1", "Depósito", "batería gastada"),
    ("E-2", "Administración", "faltan actualizaciones"),
    ("E-3", "Recepción", "lleno de polvo"),
    ("E-4", "Taller", "se apaga solo"),
    ("E-5", "Archivo", "hace ruido al prender"),
]


class Mesa:
    def __init__(self, equipos=EQUIPOS):
        self.con = sqlite3.connect(":memory:")
        self.con.executescript("""
            CREATE TABLE equipos (id TEXT PRIMARY KEY, area TEXT, estado TEXT);
            CREATE TABLE tareas (id INTEGER PRIMARY KEY, equipo TEXT, accion TEXT, desde TEXT);
            CREATE TABLE avisos (id INTEGER PRIMARY KEY, area TEXT, texto TEXT);
        """)
        self.con.executemany("INSERT INTO equipos VALUES (?, ?, ?)", equipos)
        self.cambios = []  # cada cambio, con sus argumentos: lo anota el programa

    def area_de(self, equipo):
        """El área de un equipo, o None si el equipo no existe."""
        fila = self.con.execute("SELECT area FROM equipos WHERE id = ?", (equipo,)).fetchone()
        return fila[0] if fila else None

    # Herramientas que leen.
    def buscar_equipo(self, equipo):
        fila = self.con.execute("SELECT area, estado FROM equipos WHERE id = ?", (equipo,)).fetchone()
        if fila is None:
            return {"error": "no existe ese equipo"}
        return {"equipo": equipo, "area": fila[0], "estado": fila[1]}

    def ver_tareas(self, equipo):
        filas = self.con.execute("SELECT id, accion, desde FROM tareas WHERE equipo = ? ORDER BY id", (equipo,))
        return {"tareas": [{"tarea": f[0], "accion": f[1], "desde": f[2]} for f in filas]}

    # Herramientas que cambian algo.
    def crear_tarea(self, equipo, accion, desde):
        """desde es una hora, como "18:00", o "cualquiera"."""
        self.cambios.append(("crear_tarea", {"equipo": equipo, "accion": accion, "desde": desde}))
        cursor = self.con.execute("INSERT INTO tareas (equipo, accion, desde) VALUES (?, ?, ?)", (equipo, accion, desde))
        return {"tarea": cursor.lastrowid}

    def enviar_aviso(self, area, texto):
        """Simulado: agrega una fila y no le manda nada a nadie. En la mesa no se puede deshacer."""
        self.cambios.append(("enviar_aviso", {"area": area, "texto": texto}))
        cursor = self.con.execute("INSERT INTO avisos (area, texto) VALUES (?, ?)", (area, texto))
        return {"aviso": cursor.lastrowid}

    def estado(self):
        """Cómo quedó la base: las tareas y a qué áreas se avisó."""
        tareas = self.con.execute("SELECT equipo, accion, desde FROM tareas ORDER BY equipo, accion, desde").fetchall()
        avisos = [f[0] for f in self.con.execute("SELECT area FROM avisos ORDER BY area")]
        return {"tareas": tareas, "avisos": avisos}


# Lo que se le cuenta a un modelo: solo texto. Las cuatro primeras son funciones de la
# mesa; encargar la resuelve el programa, en armados.py.
HERRAMIENTAS = {
    "buscar_equipo": {"nombre": "buscar_equipo", "que_hace": "Dice el área y el estado de un equipo.",
                      "argumentos": ["equipo"]},
    "ver_tareas": {"nombre": "ver_tareas", "que_hace": "Muestra las tareas de un equipo. No cambia nada.",
                   "argumentos": ["equipo"]},
    "crear_tarea": {"nombre": "crear_tarea", "que_hace": "Crea una tarea para un equipo.",
                    "argumentos": ["equipo", "accion", "desde"]},
    "enviar_aviso": {"nombre": "enviar_aviso", "que_hace": "Envía un aviso a un área. No se puede deshacer.",
                     "argumentos": ["area", "texto"]},
    "encargar": {"nombre": "encargar", "que_hace": "Le pasa un encargo al ayudante, que crea tareas y avisa.",
                 "argumentos": ["encargo"]},
}
