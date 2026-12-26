"""La aplicación de los arreglos: lista, detalle y formulario. / The repairs application: list, detail and form."""
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, abort, g, redirect, render_template, request, url_for

AQUI = Path(__file__).resolve().parent
PERSONA = 1  # la persona inventada: la pone el servidor / the made-up person: set by the server
SECTORES = ["Escalera", "Garaje", "Lavadero", "Patio", "Terraza"]


def crear_base(ruta):
    """Crea las tablas en ese archivo. / Creates the tables in that file."""
    with closing(sqlite3.connect(ruta)) as base:
        base.executescript((AQUI / "esquema.sql").read_text(encoding="utf-8"))


def buscar_errores(datos):
    errores = {}
    if not datos["titulo"]:
        errores["titulo"] = "Escribí un título."
    elif len(datos["titulo"]) > 80:
        errores["titulo"] = "El título puede tener hasta 80 caracteres."
    if len(datos["detalle"]) > 2000:
        errores["detalle"] = "El detalle puede tener hasta 2000 caracteres."
    if datos["sector"] not in SECTORES:
        errores["sector"] = "Elegí un sector de la lista."
    return errores


def create_app(config=None):
    app = Flask(__name__)
    app.config["BASE"] = AQUI / "arreglos.db"
    app.config.update(config or {})

    def abrir():
        if "base" not in g:
            g.base = sqlite3.connect(app.config["BASE"])
            g.base.row_factory = sqlite3.Row
            g.base.execute("PRAGMA foreign_keys = ON")
        return g.base

    @app.teardown_appcontext
    def cerrar(error=None):
        base = g.pop("base", None)
        if base is not None:
            base.close()

    @app.get("/arreglos")
    def ver_lista():
        arreglos = abrir().execute(
            "SELECT id, titulo, sector, estado FROM arreglos ORDER BY creado_en DESC, id DESC"
        ).fetchall()
        return render_template("lista.html", arreglos=arreglos)

    @app.get("/arreglos/nuevo")
    def ver_formulario():
        return render_template("nuevo.html", datos={}, errores={}, sectores=SECTORES)

    @app.post("/arreglos")
    def cargar_arreglo():
        datos = {campo: request.form.get(campo, "").strip() for campo in ("titulo", "detalle", "sector")}
        errores = buscar_errores(datos)
        if errores:
            return render_template("nuevo.html", datos=datos, errores=errores, sectores=SECTORES), 422
        base = abrir()
        base.execute(
            "INSERT INTO arreglos (titulo, detalle, sector, creado_por) VALUES (?, ?, ?, ?)",
            (datos["titulo"], datos["detalle"], datos["sector"], PERSONA),
        )
        base.commit()
        return redirect(url_for("ver_lista"), code=303)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        arreglo = abrir().execute(
            "SELECT titulo, detalle, sector, estado FROM arreglos WHERE id = ?", (numero,)
        ).fetchone()
        if arreglo is None:
            abort(404)
        return render_template("detalle.html", arreglo=arreglo)

    return app
