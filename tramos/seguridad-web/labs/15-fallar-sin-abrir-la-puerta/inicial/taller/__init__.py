"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den."""
from datetime import date

from flask import Flask

from . import base, errores, ingreso, reparaciones


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        REGISTRO="registro.txt",  # el archivo donde se anotan los eventos
        HOY=date.today,  # una función: las pruebas la cambian por una fecha fija
        COOKIE_SEGURA=True,
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)
    errores.preparar(app)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(reparaciones.rutas)
    return app
