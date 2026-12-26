"""Contra los pedidos que armó otra página. Es el archivo que se completa en la práctica."""
import hmac
import secrets

from flask import abort, g, request

NO_CAMBIAN = ("GET", "HEAD", "OPTIONS")


def origen_propio():
    """¿Este pedido salió de una página del taller?"""
    return True


def token_nuevo():
    """El token de una sesión que empieza. Queda guardado en su fila de la tabla sesiones."""
    return ""


def token_correcto():
    """¿El formulario trajo el token de esta sesión? g.sesion es la fila de la sesión."""
    return True


def revisar():
    """Corre antes de cada pedido, cuando ya se sabe de qué sesión es."""
    if request.method in NO_CAMBIAN:
        return
    if not origen_propio():
        abort(403, "El pedido no salió de esta página.")
    # Al ingresar todavía no hay sesión: ese formulario queda a cargo de origen_propio.
    if g.sesion is not None and not token_correcto():
        abort(403, "Volvé a abrir la página y probá de nuevo.")
