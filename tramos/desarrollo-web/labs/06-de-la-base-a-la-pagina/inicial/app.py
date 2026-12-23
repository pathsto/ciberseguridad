import os

from flask import Flask, abort, render_template

import base
from datos import ARREGLOS


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.path.join(app.root_path, "arreglos.db")
    app.config.update(config or {})
    base.registrar(app)

    @app.get("/arreglos")
    def ver_lista():
        return render_template("lista.html", arreglos=ARREGLOS)

    @app.get("/arreglos/<int:numero>")
    def ver_arreglo(numero):
        for arreglo in ARREGLOS:
            if arreglo["id"] == numero:
                return render_template("detalle.html", arreglo=arreglo)
        abort(404, description="Ese arreglo no está en la base.")

    return app
