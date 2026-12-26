"""Qué pasa cuando el programa se frena. / What happens when the program stops."""
import secrets

from flask import jsonify, render_template, request
from werkzeug.exceptions import InternalServerError

from registro import anotar


def agregar_fallas(app):
    """Parte 2: escribí acá la función que atiende InternalServerError.
    Part 2: write here the function that handles InternalServerError."""
