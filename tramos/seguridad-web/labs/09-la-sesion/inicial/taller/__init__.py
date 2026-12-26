"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den."""
import secrets
import time

from flask import Flask

from . import base, ingreso, reparaciones


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        AHORA=time.time,  # una función: las pruebas la cambian por un reloj propio
        # Con esta configuración saldría a producción. servir.py la cambia para tu máquina.
        COOKIE_NOMBRE="sesion",
        COOKIE_SEGURA=False,
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    app.config.update(config or {})
    # Lo que usa la sesión propia de Flask, la de sesion_firmada.py.
    app.config["SECRET_KEY"] = app.config["SECRET_KEY"] or secrets.token_hex()
    app.config["SESSION_COOKIE_NAME"] = app.config["COOKIE_NOMBRE"]
    app.teardown_appcontext(base.cerrar)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(reparaciones.rutas)
    return app
