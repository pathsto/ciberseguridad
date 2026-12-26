from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

from base import abrir, cerrar
from reglas import SECTORES, buscar_errores, limpiar

PERSONA = 1  # la persona inventada: la pone el servidor / the made-up person: set by the server


def create_app(config=None):
    app = Flask(__name__)
    app.config["BASE"] = Path(__file__).with_name("arreglos.db")
    app.config.update(config or {})
    app.teardown_appcontext(cerrar)

    @app.get("/arreglos")
    def ver_lista():
        arreglos = abrir().execute(
            "SELECT id, titulo, sector, estado FROM arreglos ORDER BY id DESC"
        ).fetchall()
        return render_template("lista.html", arreglos=arreglos)

    @app.get("/arreglos/nuevo")
    def ver_formulario():
        return render_template("nuevo.html", datos={}, errores={}, sectores=SECTORES)

    @app.post("/arreglos")
    def cargar_arreglo():
        datos = limpiar(request.form)
        errores = buscar_errores(datos)
        if errores:
            pagina = render_template("nuevo.html", datos=datos, errores=errores, sectores=SECTORES)
            return pagina, 422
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
