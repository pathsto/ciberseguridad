"""El taller de reparaciones. create_app arma la aplicación con la configuración que le den."""
import time

from flask import Flask

from . import base, cuenta, ingreso


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        BASE="taller.db",
        AHORA=time.time,
        # Con esta configuración sale a producción. servir.py la cambia para tu máquina.
        COOKIE_NOMBRE="__Host-sesion",
        COOKIE_SEGURA=True,
        COOKIE_SAMESITE="Lax",
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    app.config.update(config or {})
    app.teardown_appcontext(base.cerrar)
    app.register_blueprint(ingreso.rutas)
    app.register_blueprint(cuenta.rutas)
    return app
