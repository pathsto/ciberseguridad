"""El taller en el navegador, solo en esta máquina. Anota qué trajo cada pedido que cambia datos.

python3 servir.py                 la cookie lleva SameSite=Lax
python3 servir.py --sin-samesite  la cookie no lleva ese atributo
"""
import logging
import secrets
import sys
import time
from pathlib import Path

from flask import request
from werkzeug.security import generate_password_hash

from taller import create_app
from taller.base import CUENTAS, crear

# La configuración local, aparte y a la vista: acá no hay HTTPS, y no todos los navegadores
# aceptan una cookie Secure o con __Host- sin HTTPS. En producción no va ninguna de estas líneas.
LOCAL = {"COOKIE_NOMBRE": "sesion", "COOKIE_SEGURA": False}
if "--sin-samesite" in sys.argv:
    LOCAL["COOKIE_SAMESITE"] = None

ruta = Path("taller.db")
if not ruta.exists():
    claves = {nombre: secrets.token_urlsafe(12) for _, nombre, *_ in CUENTAS}
    crear(ruta, {nombre: generate_password_hash(clave) for nombre, clave in claves.items()})
    print("Base nueva. Las contraseñas se muestran una sola vez:")
    for nombre, clave in claves.items():
        print("  ", nombre, clave)

app = create_app({"BASE": str(ruta), **LOCAL})


@app.after_request
def anotar(respuesta):
    if request.method == "POST" or request.path == "/avisos":
        trajo = "sí" if app.config["COOKIE_NOMBRE"] in request.cookies else "no"
        print(time.strftime("%H:%M:%S"), request.method, request.path, "| cookie:", trajo,
              "| Sec-Fetch-Site:", request.headers.get("Sec-Fetch-Site", "falta"),
              "| Origin:", request.headers.get("Origin", "falta"),
              "| contestó", respuesta.status_code, flush=True)
    return respuesta


logging.getLogger("werkzeug").setLevel(logging.ERROR)  # deja solo los renglones de arriba
print("El taller está en http://127.0.0.1:8018 con la cookie",
      "SameSite=Lax" if app.config["COOKIE_SAMESITE"] else "sin SameSite", "(Ctrl y C para cortar)", flush=True)
app.run(host="127.0.0.1", port=8018, debug=False)
