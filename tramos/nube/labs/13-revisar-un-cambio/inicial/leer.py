"""Funciones para leer un plan. Las usan los otros programas: no hace falta cambiarlas."""
import json
import pathlib

PASA = "pasa"
FRENA = "frena"
NO_SE_SABE = "no se puede saber todavía"


def abrir(ruta):
    """Lee un archivo JSON."""
    return json.loads(pathlib.Path(ruta).read_text(encoding="utf-8"))


def acciones(cambio):
    """Lo que se le va a hacer al recurso. Por ejemplo, ["delete", "create"]."""
    return cambio["change"]["actions"]


def _hay_algo(marca):
    """True si adentro de after_unknown queda algún true."""
    if isinstance(marca, dict):
        return any(_hay_algo(uno) for uno in marca.values())
    if isinstance(marca, list):
        return any(_hay_algo(uno) for uno in marca)
    return marca is True


def valor(cambio, campo):
    """Lo que va a decir ese campo después del cambio, o NO_SE_SABE si recién se conoce al aplicar."""
    if _hay_algo((cambio["change"].get("after_unknown") or {}).get(campo)):
        return NO_SE_SABE
    return (cambio["change"].get("after") or {}).get(campo)


def queda(cambio, tipo):
    """True si el recurso es de ese tipo y va a existir después del cambio."""
    return cambio["type"] == tipo and cambio["change"].get("after") is not None


def deposito_de(ruta):
    """El depósito de una ruta: de "calafate-copias/2027/*", "calafate-copias"."""
    return ruta.split("/")[0]
