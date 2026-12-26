"""La sesión de Flask: todo lo que recuerda viaja en una cookie firmada con SECRET_KEY."""
from flask import session


def leer():
    """Lo que recuerda la sesión de este pedido: la cuenta y la página pedida antes de entrar."""
    return {"cuenta_id": session.get("cuenta_id"), "destino": session.get("destino")}


def anotar_destino(ruta):
    session["destino"] = ruta


def entrar(cuenta_id):
    session.clear()
    session["cuenta_id"] = cuenta_id


def salir():
    session.clear()


def cambio_de_clave(cuenta_id):
    entrar(cuenta_id)


def escribir_cookie(respuesta):
    """Nada que hacer: la cookie la escribe Flask."""
