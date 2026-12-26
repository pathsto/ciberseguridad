"""Lo que comparten la web y el agente: dónde está cada cosa y cómo se anota lo que pasa."""
import csv
import json
import secrets
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
REGISTROS = RAIZ / "registros"


def ahora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def traza_nueva():
    """Un identificador que comparten todos los renglones que salen de un mismo pedido."""
    return secrets.token_hex(4)


def conexion():
    return json.loads((RAIZ / "conexion.json").read_text("utf-8"))


def abrir_base():
    base = sqlite3.connect(RAIZ / conexion()["base"], timeout=10)
    base.row_factory = sqlite3.Row
    base.execute("PRAGMA foreign_keys = ON")
    return base


# --- Los cinco registros ---

def _sumar(nombre, renglon):
    with open(REGISTROS / nombre, "a", encoding="utf-8", newline="") as archivo:
        archivo.write(renglon)


def _json(nombre, datos):
    _sumar(nombre, json.dumps(datos, ensure_ascii=False) + "\n")


def _csv(nombre, valores):
    with open(REGISTROS / nombre, "a", encoding="utf-8", newline="") as archivo:
        csv.writer(archivo, lineterminator="\n").writerow(valores)


def anotar_ingreso(accion, usuario, resultado, origen, traza):
    _sumar("ingresos.txt", f"{ahora()} {accion} usuario={usuario} resultado={resultado} "
                           f"origen={origen} traza={traza}\n")


def anotar_web(usuario, metodo, ruta, codigo, origen, traza):
    _json("web.jsonl", {"momento": ahora(), "usuario": usuario, "metodo": metodo, "ruta": ruta,
                        "codigo": codigo, "origen": origen, "traza": traza})


def anotar_agente(en_nombre_de, herramienta, datos, resultado, traza):
    _json("agente.jsonl", {"momento": ahora(), "actor": "agente", "en_nombre_de": en_nombre_de,
                           "herramienta": herramienta, "datos": datos, "resultado": resultado,
                           "traza": traza})


def anotar_red(origen, destino, resultado, traza):
    _csv("red.csv", (ahora(), origen, destino, resultado, traza))


def anotar_cambio(base, actor, en_nombre_de, accion, objeto, resultado, traza):
    """Anota un cambio dos veces: en la tabla cambios y en registros/base.csv."""
    fila = (ahora(), actor, en_nombre_de, accion, objeto, resultado, traza)
    base.execute("INSERT INTO cambios (momento, actor, en_nombre_de, accion, objeto, resultado, "
                 "traza) VALUES (?, ?, ?, ?, ?, ?, ?)", fila)
    base.commit()
    _csv("base.csv", fila)


def senal(*fuentes):
    """El renglón que dice «sigo anotando». Sin él, un silencio no se distingue de una falla."""
    for fuente in fuentes:
        if fuente == "ingresos":
            anotar_ingreso("senal", "-", "bien", "-", "-")
        elif fuente == "web":
            anotar_web("-", "SENAL", "-", 0, "-", "-")
        elif fuente == "base":
            _csv("base.csv", (ahora(), "-", "-", "senal", "-", "bien", "-"))
        elif fuente == "red":
            anotar_red("-", "-", "senal", "-")
        elif fuente == "agente":
            anotar_agente("-", "senal", {}, "bien", "-")
