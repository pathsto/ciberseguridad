# Lo que comparten los demás programas. No hace falta cambiarlo.
import json
import os
import posixpath
import sys
from datetime import datetime, timezone

# Lo que la puerta espera. En un caso real sale de su configuración, nunca del permiso.
EMISOR = "https://permisos.example/quintral"
DESTINATARIO = "planillas"

CARPETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "trabajo")


def hora(texto):
    """Pasa «10:05» a los segundos que usa un token. El día del laboratorio es siempre el mismo."""
    horas, minutos = texto.split(":")
    return int(datetime(2026, 12, 18, int(horas), int(minutos), tzinfo=timezone.utc).timestamp())


def en_reloj(segundos):
    return datetime.fromtimestamp(segundos, timezone.utc).strftime("%H:%M")


def permiso_que_pide(accion, archivo):
    """El permiso que hace falta para esa acción: «planillas:leer», por ejemplo.
    Primero resuelve los «..»: lo que importa es a qué carpeta se llega, no cómo está escrita.
    """
    real = posixpath.normpath(archivo)
    return real.split("/")[0] + ":" + accion


def abrir(nombre):
    ruta = os.path.join(CARPETA, nombre)
    if not os.path.exists(ruta):
        sys.exit("Faltan los permisos. Corré primero: python emisor.py")
    with open(ruta, encoding="utf-8") as archivo:
        return archivo.read()


def leer_permisos():
    """Los permisos que entregó el emisor, por nombre."""
    return json.loads(abrir("permisos.json"))
