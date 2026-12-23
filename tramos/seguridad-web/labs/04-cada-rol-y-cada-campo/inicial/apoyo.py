"""Arma un taller de prueba con una base nueva. Todo es inventado. No hace falta cambiarlo."""
import functools
import sqlite3
import tempfile
from pathlib import Path

import taller

ALMA, BRUNO, TERE, CORA = 1, 2, 3, 4

# Las columnas de la matriz, y con qué cuenta se prueba cada una. None es alguien que no entró.
QUIENES = {"sin entrar": None, "cliente": ALMA, "tecnico": TERE, "coordinacion": CORA}

TABLAS = """
CREATE TABLE cuentas (
    numero   INTEGER PRIMARY KEY,
    nombre   TEXT NOT NULL,
    telefono TEXT NOT NULL,
    rol      TEXT CHECK (rol IN ('cliente', 'tecnico', 'coordinacion'))
);
CREATE TABLE reparaciones (
    numero     INTEGER PRIMARY KEY,
    cuenta_id  INTEGER NOT NULL REFERENCES cuentas (numero),
    tecnico_id INTEGER REFERENCES cuentas (numero),
    titulo     TEXT NOT NULL,
    detalle    TEXT NOT NULL,
    estado     TEXT NOT NULL DEFAULT 'recibida',
    costo      INTEGER
);
"""
CUENTAS = [
    (ALMA, "Alma", "555-0101", "cliente"),
    (BRUNO, "Bruno", "555-0102", "cliente"),
    (TERE, "Tere", "555-0103", "tecnico"),
    (CORA, "Cora", "555-0104", "coordinacion"),
]
REPARACIONES = [
    (1, ALMA, None, "Radio que no enciende", "Se apagó durante una tormenta", "recibida", 12000),
    (2, BRUNO, TERE, "Velador que titila", "Falla al mover el cable", "en curso", 8000),
]

# Un pedido bien hecho para cada ruta: método, dirección y formulario.
PEDIDOS = {
    "salud": ("GET", "/salud", None),
    "lista": ("GET", "/reparaciones", None),
    "ver": ("GET", "/reparaciones/1", None),
    "nueva": ("POST", "/reparaciones", {"titulo": "Reloj que atrasa", "detalle": "Diez minutos por día"}),
    "editar": ("POST", "/reparaciones/1/editar", None),  # el campo depende del rol: ver codigo()
    "asignar": ("POST", "/reparaciones/1/asignar", {"tecnico": str(TERE)}),
    "costos": ("GET", "/costos", None),
    "perfil": ("GET", "/perfil", None),
    "editar_perfil": ("POST", "/perfil", {"telefono": "555-0199"}),
}

# Un valor correcto para cada campo: tabla y valor.
VALORES = {
    "titulo": ("reparaciones", "Radio muda"),
    "detalle": ("reparaciones", "Hace un zumbido"),
    "estado": ("reparaciones", "terminada"),
    "costo": ("reparaciones", "1"),
    "tecnico_id": ("reparaciones", str(TERE)),
    "cuenta_id": ("reparaciones", str(BRUNO)),
    "nombre": ("cuentas", "Otro nombre"),
    "telefono": ("cuentas", "555-0199"),
    "rol": ("cuentas", None),  # depende de quién lo pide: ver cambia()
}


@functools.lru_cache(maxsize=8)
def base_nueva(cuentas, reparaciones):
    """El contenido del archivo de la base. Se arma una vez y cada taller recibe su copia."""
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "nueva.db"
        con = sqlite3.connect(ruta)
        con.executescript(TABLAS)
        con.executemany("INSERT INTO cuentas VALUES (?, ?, ?, ?)", cuentas)
        con.executemany("INSERT INTO reparaciones VALUES (?, ?, ?, ?, ?, ?, ?)", reparaciones)
        con.commit()
        con.close()
        return ruta.read_bytes()


class Taller:
    """Una aplicación con su propia base, que se borra al cerrar."""

    def __init__(self, cuentas=CUENTAS, reparaciones=REPARACIONES):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = Path(self.carpeta.name) / "taller.db"
        self.ruta.write_bytes(base_nueva(tuple(cuentas), tuple(reparaciones)))
        self.app = taller.create_app({"TESTING": True, "BASE": str(self.ruta)})

    def cerrar(self):
        self.carpeta.cleanup()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.cerrar()

    def escribir(self, hacer):
        con = sqlite3.connect(self.ruta)
        try:
            hacer(con)
            con.commit()
        finally:
            con.close()

    def leer(self, tabla, numero):
        """Una fila, leída de la base sin pasar por la aplicación."""
        con = sqlite3.connect(self.ruta)
        con.row_factory = sqlite3.Row
        try:
            return dict(con.execute(f"SELECT * FROM {tabla} WHERE numero = ?", (numero,)).fetchone())
        finally:
            con.close()

    def cambiar_rol(self, cuenta, rol):
        """Lo que hace el taller cuando alguien cambia de tarea. Con None, la cuenta queda sin rol."""
        self.escribir(lambda con: con.execute("UPDATE cuentas SET rol = ? WHERE numero = ?", (rol, cuenta)))

    def entrar(self, cuenta):
        """Un cliente de prueba con la sesión abierta: guarda la cuenta y el rol que tenía al entrar."""
        cliente = self.app.test_client()
        if cuenta is not None:
            with cliente.session_transaction() as sesion:
                sesion["cuenta"] = cuenta
                sesion["rol"] = self.leer("cuentas", cuenta)["rol"]
        return cliente


def codigo(quien, ruta):
    """El código que recibe esa columna de la matriz en esa ruta, en un taller nuevo."""
    metodo, direccion, formulario = PEDIDOS[ruta]
    if ruta == "editar":
        formulario = {"estado": "terminada"} if quien == "tecnico" else {"titulo": "Radio muda"}
    with Taller() as t:
        return t.entrar(QUIENES[quien]).open(direccion, method=metodo, data=formulario).status_code


def cambia(quien, campo):
    """Manda ese campo por su formulario, en un taller nuevo, y dice si cambió en la base."""
    tabla, valor = VALORES[campo]
    cuenta = QUIENES[quien]
    numero, direccion = (1, "/reparaciones/1/editar") if tabla == "reparaciones" else (cuenta, "/perfil")
    if campo == "rol":
        valor = "tecnico" if quien == "coordinacion" else "coordinacion"
    with Taller() as t:
        antes = t.leer(tabla, numero)[campo]
        t.entrar(cuenta).post(direccion, data={campo: valor})
        return t.leer(tabla, numero)[campo] != antes
