"""Una copia chica, a propósito sin el arreglo: busca la reparación y no mira de quién es.

    python enlaces.py numero   la dirección lleva el número: /r/4
    python enlaces.py enlace   la dirección lleva un texto al azar

No es para usar: muestra qué cambia, y qué no, al esconder el número.
"""
import pathlib
import secrets
import sqlite3
import sys
import tempfile

from flask import Flask, abort, session

import datos
from datos import ALMA, BRUNO

if sys.argv[1:] not in (["numero"], ["enlace"]):
    sys.exit("Se usa así: python enlaces.py numero, o python enlaces.py enlace")
columna = sys.argv[1]

with tempfile.TemporaryDirectory() as carpeta:
    ruta = pathlib.Path(carpeta) / "taller.db"
    datos.crear(ruta)
    base = sqlite3.connect(ruta, isolation_level=None)
    base.execute("ALTER TABLE reparaciones ADD COLUMN enlace TEXT")
    for (numero,) in base.execute("SELECT numero FROM reparaciones").fetchall():
        # 16 bytes al azar, escritos con letras, números, «-» y «_».
        base.execute("UPDATE reparaciones SET enlace = ? WHERE numero = ?", (secrets.token_urlsafe(16), numero))

    app = Flask(__name__)
    app.config.update(TESTING=True, SECRET_KEY=secrets.token_hex(32))

    @app.get("/r/<cual>")
    def ver(cual):
        if "cuenta" not in session:
            abort(401)
        fila = base.execute(f"SELECT titulo FROM reparaciones WHERE {columna} = ?", (cual,)).fetchone()
        if fila is None:
            abort(404)
        return fila[0]

    alma = app.test_client()
    with alma.session_transaction() as sesion:
        sesion["cuenta"] = ALMA

    ajenas = {fila[0] for fila in base.execute("SELECT titulo FROM reparaciones WHERE cuenta_id = ?", (BRUNO,))}
    abiertas = sum(alma.get(f"/r/{n}").get_data(as_text=True) in ajenas for n in range(1, 11))
    print(f"Alma prueba las direcciones /r/1 a /r/10: abre {abiertas} reparaciones de Bruno.")

    cual = base.execute(f"SELECT {columna} FROM reparaciones WHERE numero = 4").fetchone()[0]
    respuesta = alma.get(f"/r/{cual}")
    print(f"A Alma le reenvían la dirección de la 4: contesta {respuesta.status_code}, «{respuesta.get_data(as_text=True)}».")
    base.close()
