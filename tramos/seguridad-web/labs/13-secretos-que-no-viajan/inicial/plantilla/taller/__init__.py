"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den."""
from datetime import date

from flask import Flask, render_template

from . import base, cabeceras, claves, ingreso, reparaciones, servicios


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        CLAVES="claves.env",  # el archivo con las claves del servicio
        SERVICIO=None,  # el servicio simulado: lo ponen servir.py y las pruebas
        HOY=date.today,
        COOKIE_SEGURA=True,
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    app.config.update(config or {})
    app.extensions["claves"] = claves.leer(app.config["CLAVES"])

    def rechazo(_error):
        return render_template("error.html"), 502

    app.register_error_handler(PermissionError, rechazo)  # lo que lanza el servicio con una clave que no vale
    app.teardown_appcontext(base.cerrar)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(reparaciones.rutas)
    app.register_blueprint(servicios.rutas)
    cabeceras.instalar(app)
    return app
