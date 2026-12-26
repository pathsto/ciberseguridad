"""Optativo: el taller en el navegador, solo en esta máquina."""
import secrets
from pathlib import Path

from werkzeug.security import generate_password_hash

from taller import create_app
from taller.base import CUENTAS, crear

# La configuración local, aparte y a la vista. Acá no hay HTTPS, y no todos los navegadores
# aceptan una cookie Secure o con __Host- sin HTTPS. En producción no va ninguna de las dos líneas.
LOCAL = {
    "COOKIE_NOMBRE": "sesion",
    "COOKIE_SEGURA": False,
}

ruta = Path("taller.db")
if not ruta.exists():
    claves = {nombre: secrets.token_urlsafe(12) for _, nombre, _ in CUENTAS}
    crear(ruta, {nombre: generate_password_hash(clave) for nombre, clave in claves.items()})
    print("Base nueva. Las contraseñas se muestran una sola vez:")
    for nombre, clave in claves.items():
        print("  ", nombre, clave)

app = create_app({"BASE": str(ruta), **LOCAL})
app.run(host="127.0.0.1", port=8018, debug=False)
