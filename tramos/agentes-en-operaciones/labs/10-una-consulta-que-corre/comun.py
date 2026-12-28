"""Arma la base, dice qué períodos están completos y lee tus archivos. No hace falta cambiarlo."""
import json
import re
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
FINALES = ("con_filas", "sin_filas_completa", "sin_filas_con_huecos", "error")
TABLAS = """
CREATE TABLE ingresos (id INTEGER PRIMARY KEY, hora TEXT NOT NULL, equipo TEXT NOT NULL, cuenta TEXT NOT NULL,
                       origen TEXT, resultado TEXT NOT NULL);
CREATE TABLE equipos (equipo TEXT NOT NULL, sector TEXT NOT NULL, responsable TEXT NOT NULL);
CREATE TABLE huespedes (habitacion INTEGER, nombre TEXT);
"""

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # en Windows, para que salgan los acentos


def leer_datos():
    """Las filas de cada tabla. La tanda de «camaras» se guarda en un renglón y acá se abre en 137."""
    datos = json.loads((CARPETA / "datos.json").read_text(encoding="utf-8"))
    ingresos = []
    for fila in datos["ingresos"]:
        fila = dict(fila)
        veces = fila.pop("repite_cada_minuto", 1)
        primera = datetime.strptime(fila["hora"], "%Y-%m-%dT%H:%M:%SZ")
        for n in range(veces):
            hora = (primera + timedelta(minutes=n)).strftime("%Y-%m-%dT%H:%M:%SZ")
            ingresos.append({**fila, "id": fila["id"] + n, "hora": hora})
    return {**datos, "ingresos": ingresos}


def crear_base(ruta, datos):
    """Escribe la base desde cero. Es el único lugar que la abre para escribir."""
    ruta = Path(ruta)
    if ruta.exists():
        ruta.unlink()
    conexion = sqlite3.connect(ruta)
    conexion.executescript(TABLAS)
    for tabla in ("ingresos", "equipos", "huespedes"):
        for fila in datos[tabla]:
            signos = ", ".join("?" for _ in fila)
            conexion.execute(f"INSERT INTO {tabla} ({', '.join(fila)}) VALUES ({signos})", tuple(fila.values()))
    conexion.commit()
    conexion.close()


def direccion(ruta):
    """La ruta de un archivo escrita como dirección, para poder agregarle opciones: file:///.../registros.db"""
    return Path(ruta).resolve().as_uri()


def leer_fuentes():
    return json.loads((CARPETA / "fuentes.json").read_text(encoding="utf-8"))


def completa(pedido, fuentes=None):
    """¿Llegaron todos los registros de esos equipos en todo ese período?"""
    tramos = (fuentes or leer_fuentes()).get(pedido["fuente"], {}).get("completa", {})
    return bool(pedido["equipos"]) and all(
        any(desde <= pedido["desde"] and pedido["hasta"] <= hasta for desde, hasta in tramos.get(equipo, []))
        for equipo in pedido["equipos"])


def leer_renglones(archivo, valores):
    """Lee «C-1: valor». `valores` pasa el texto a lo que hace falta, o a None si no se entiende."""
    leidos = {}
    for renglon in (CARPETA / archivo).read_text(encoding="utf-8-sig").splitlines():
        clave, dos_puntos, valor = renglon.partition(":")
        if dos_puntos and not renglon.lstrip().startswith("#"):
            leido = valores(valor.strip().strip(".").lower())
            if leido is not None:
                leidos[clave.strip().upper()] = leido
    return leidos


def leer_cuentas():
    return leer_renglones("cuentas.txt", lambda v: int(v) if re.fullmatch(r"[0-9]+", v) else None)


def leer_prediccion():
    bien, mal = ("bien", "sí", "si", "right", "yes"), ("mal", "no", "otra", "wrong")
    return leer_renglones("prediccion.txt", lambda v: "bien" if v in bien else "mal" if v in mal else None)
