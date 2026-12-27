"""El sistema de una hilandería. Tiene fallas a propósito: usalo solo en tu computadora."""
import html
import json
import secrets
import sqlite3
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROTULO = Path(__file__).with_name("rotulo.py")
NONCE = secrets.token_urlsafe(16)
RUTAS = {}

PAGINA = """<!doctype html>
<html lang="es">
<title>{nombre}</title>
<h1>{nombre}</h1>
<p>{nota}</p>
<img src="/muestras/{id}.png" alt={color}>
{taller}
<button id="avisar" onclick="alert('Avisamos a la tintorera')">Avisar</button>
<script nonce="{nonce}">const partida = {datos};</script>
</html>"""


def ruta(metodo, camino):
    def anotar(funcion):
        RUTAS[metodo, camino] = funcion
        return funcion
    return anotar


def nueva():
    """Una base recién hecha, en memoria, con datos inventados."""
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript("""
        CREATE TABLE partidas (id INTEGER PRIMARY KEY, nombre TEXT, color TEXT, kilos INTEGER,
                               nota TEXT, taller TEXT, publica INTEGER);
        CREATE TABLE filtro (color TEXT);
        INSERT INTO partidas VALUES
            (1, 'Musgo', 'verde', 12, 'Lavar a menos de 30 grados', 'https://tinas.example/', 1),
            (2, 'Cielo d''Ámbar', 'amarillo', 7, 'Teñida dos veces', 'https://tinas.example/', 1),
            (3, 'Noche', 'azul', 40, 'Destiñe en el primer lavado', 'https://pozoazul.example/', 1),
            (4, 'Receta nueva', 'violeta', 3, 'No mostrar hasta marzo', 'https://pozoazul.example/', 0);
        INSERT INTO filtro VALUES ('azul');
    """)
    return con


def pedir(con, metodo, camino, **datos):
    """Hace un pedido desde la oficina. Devuelve el código, la respuesta y las cabeceras."""
    if (metodo, camino) not in RUTAS:
        return 404, "No existe", {}
    try:
        with con:
            return RUTAS[metodo, camino](con, datos)
    except Exception:
        return 500, "Algo falló", {}


def escapar(texto):
    """Lo que Jinja hace por su cuenta con {{ texto }}: cambia & < > " y '."""
    return html.escape(str(texto))


def para_script(dato):
    """Lo mismo que el filtro tojson: un dato para adentro de un <script>."""
    escrito = json.dumps(dato)
    for signo in "<>&'":
        escrito = escrito.replace(signo, f"\\u{ord(signo):04x}")
    return escrito


def nombres(consulta):
    return [fila["nombre"] for fila in consulta]


@ruta("POST", "/partida")
def cargar(con, datos):
    """La usan las tintoreras. Vale cualquier texto en nombre, color, nota y taller."""
    nueva = con.execute(
        "INSERT INTO partidas (nombre, color, kilos, nota, taller, publica) VALUES (?, ?, ?, ?, ?, 1)",
        (datos["nombre"], datos["color"], datos["kilos"], datos["nota"], datos["taller"]))
    return 200, nueva.lastrowid, {}


@ruta("GET", "/buscar")
def buscar(con, datos):
    return 200, nombres(con.execute(
        f"SELECT * FROM partidas WHERE publica = 1 AND nombre LIKE '%{datos['texto']}%'")), {}


@ruta("GET", "/lista")
def lista(con, datos):
    return 200, nombres(con.execute(f"SELECT * FROM partidas WHERE publica = 1 ORDER BY {datos['orden']}")), {}


@ruta("POST", "/filtro")
def guardar_filtro(con, datos):
    con.execute("UPDATE filtro SET color = ?", (datos["color"],))
    return 200, "Filtro guardado", {}


@ruta("GET", "/mi-filtro")
def mi_filtro(con, datos):
    color = con.execute("SELECT color FROM filtro").fetchone()["color"]  # sale de nuestra base
    return 200, nombres(con.execute(f"SELECT * FROM partidas WHERE publica = 1 AND color = '{color}'")), {}


@ruta("GET", "/rotulo")
def rotulo(con, datos):
    fila = con.execute("SELECT * FROM partidas WHERE id = ?", (datos["id"],)).fetchone()
    orden = f'"{sys.executable}" "{ROTULO}" {fila["nombre"]}'
    hecho = subprocess.run(orden, shell=True, capture_output=True, encoding="utf-8")
    if hecho.returncode != 0:
        return 500, "No se pudo hacer el rótulo", {}
    return 200, hecho.stdout, {}


@ruta("GET", "/partida")
def partida(con, datos):
    fila = con.execute("SELECT * FROM partidas WHERE id = ? AND publica = 1", (datos["id"],)).fetchone()
    if fila is None:
        return 404, "No existe", {}
    pagina = PAGINA.format(
        id=fila["id"],
        nombre=escapar(fila["nombre"]),
        nota=fila["nota"],
        color=escapar(fila["color"]),
        taller=f'<a href="{escapar(fila["taller"])}">El taller</a>',
        datos=json.dumps({"nombre": fila["nombre"], "kilos": fila["kilos"]}),
        nonce=NONCE)
    politica = f"script-src 'nonce-{NONCE}'; object-src 'none'; base-uri 'none'"
    return 200, pagina, {"Content-Security-Policy-Report-Only": politica}
