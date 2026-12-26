"""Prueba los dos códigos con las dos bases, sin levantar un servidor.
Tests both versions of the code with both databases, without starting a server.

    python probar_codigo.py BASE_VIEJA BASE_NUEVA

Trabaja sobre copias en una carpeta temporal: tus archivos no cambian.
It works on copies in a temporary folder: your files don't change.
"""
import logging
import sqlite3
import sys
import tempfile
from pathlib import Path

try:
    import app_nueva
    import app_vieja
except ModuleNotFoundError as error:
    sys.exit(f"{error}. Activá el entorno e instalá requirements.txt. / Activate the environment and install requirements.txt.")

FORMULARIO = {"titulo": "Prueba", "detalle": "Un envío de prueba.", "sector": "Patio"}


class Anotar(logging.Handler):
    """Guarda el error que Flask manda al registro. / Keeps the error Flask sends to the log."""

    def __init__(self):
        super().__init__()
        self.errores = []

    def emit(self, registro):
        self.errores.append(str(registro.exc_info[1]) if registro.exc_info else registro.getMessage())


def copiar(origen, destino):
    con, otra = sqlite3.connect(origen), sqlite3.connect(destino)
    con.backup(otra)
    con.close(), otra.close()


def version(ruta):
    if not Path(ruta).is_file():
        sys.exit(f"No encuentro {ruta}. / I can't find {ruta}.")
    con = sqlite3.connect(ruta)
    numero = con.execute("PRAGMA user_version").fetchone()[0]
    con.close()
    return numero


def probar(modulo, base, formulario):
    """Los dos códigos de respuesta, lo que quedó guardado y los errores."""
    app = modulo.create_app({"DATABASE": base})
    anotar = Anotar()
    app.logger.handlers, app.logger.propagate = [anotar], False
    cliente = app.test_client()
    lista = cliente.get("/arreglos").status_code
    carga = cliente.post("/arreglos", data=formulario).status_code
    con = sqlite3.connect(base)
    con.row_factory = sqlite3.Row
    fila = con.execute("SELECT * FROM arreglos WHERE titulo = 'Prueba'").fetchone()
    con.close()
    if fila is None:
        guardado = "nada / nothing"
    else:
        guardado = fila["prioridad"] if "prioridad" in fila.keys() else "sin columna / no column"
    return lista, carga, guardado, anotar.errores


def main(vieja, nueva):
    if (version(vieja), version(nueva)) != (0, 1):
        sys.exit("Primero la base en la versión 0 y después la migrada. / First the version 0 database, then the migrated one.")
    with tempfile.TemporaryDirectory() as carpeta:
        for codigo, modulo, formulario in (("viejo / old", app_vieja, FORMULARIO),
                                           ("nuevo / new", app_nueva, {**FORMULARIO, "prioridad": "alta"})):
            for nombre, ruta in (("vieja / old", vieja), ("nueva / new", nueva)):
                base = str(Path(carpeta) / "prueba.db")
                Path(base).unlink(missing_ok=True)
                copiar(ruta, base)
                lista, carga, guardado, errores = probar(modulo, base, formulario)
                print(f"código / code: {codigo} | base / database: {nombre}")
                print(f"  GET /arreglos: {lista} | POST /arreglos: {carga} | prioridad guardada / stored priority: {guardado}")
                for error in errores:
                    print(f"  error: {error}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
