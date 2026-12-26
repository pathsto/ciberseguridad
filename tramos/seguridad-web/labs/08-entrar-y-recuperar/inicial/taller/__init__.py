"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den."""
import time
from datetime import date

from flask import Flask

from . import base, cuenta, ingreso, reparaciones


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        MENSAJES="mensajes.jsonl",  # acá se escriben los mensajes, en lugar de mandar correos
        DIRECCION="http://127.0.0.1:8018",  # la dirección pública de la aplicación
        RELOJ=time.time,  # una función: las pruebas la cambian por un reloj simulado
        HOY=date.today,
        COOKIE_SEGURA=True,
        MAX_CONTENT_LENGTH=16 * 1024,
    )
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(cuenta.rutas)
    app.register_blueprint(reparaciones.rutas)
    return app
