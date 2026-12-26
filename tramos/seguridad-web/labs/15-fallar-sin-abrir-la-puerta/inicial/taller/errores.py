"""Qué ve una persona cuando algo falla y nadie lo esperaba."""
import traceback

from flask import render_template
from werkzeug.exceptions import HTTPException


def preparar(app):
    @app.errorhandler(Exception)
    def algo_fallo(error):
        if isinstance(error, HTTPException):
            return error  # un 403 o un 404: ya es una respuesta, no una falla
        return render_template("error.html", detalle=traceback.format_exc()), 500
