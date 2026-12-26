"""Optativo: el taller en el navegador, solo en esta máquina."""
import secrets
from pathlib import Path

from werkzeug.security import generate_password_hash

from taller import create_app
from taller.datos import CUENTAS, crear

ruta = Path("taller.db")
if not ruta.exists():
    claves = {nombre: secrets.token_urlsafe(9) for _, nombre, _ in CUENTAS}
    crear(ruta, {nombre: generate_password_hash(clave) for nombre, clave in claves.items()})
    print("Base nueva. Las claves se muestran una sola vez:")
    for nombre, clave in claves.items():
        print("  ", nombre, clave)

# Sin HTTPS no todos los navegadores aceptan una cookie Secure: acá, y solo acá, va apagada.
app = create_app({"BASE": str(ruta), "REGISTRO": "registro.txt", "COOKIE_SEGURA": False})
app.run(host="127.0.0.1", port=8018, debug=False)
