"""El taller en el navegador, solo en esta máquina. Cada vez empieza con una base nueva."""
import secrets
import tempfile
from pathlib import Path

from werkzeug.security import generate_password_hash

from apoyo import cargar
from taller import create_app
from taller.base import CUENTAS, crear
from variantes import VARIANTES

with tempfile.TemporaryDirectory() as carpeta:
    ruta = str(Path(carpeta) / "taller.db")
    claves = {nombre: secrets.token_urlsafe(9) for _, nombre, _ in CUENTAS}
    crear(ruta, {nombre: generate_password_hash(clave) for nombre, clave in claves.items()})
    print("Claves para esta vez:")
    for nombre in ("carla", "ana"):
        print("  ", nombre, claves[nombre])
    print("Una reparación por lugar:")
    for lugar, texto in VARIANTES.items():
        print("  ", lugar, f"http://127.0.0.1:8018/reparaciones/{cargar(ruta, **{lugar: texto})}")
    print("Se corta con Ctrl y C.", flush=True)

    # Sin HTTPS no todos los navegadores aceptan una cookie Secure: acá, y solo acá, va apagada.
    app = create_app({"BASE": ruta, "COOKIE_SEGURA": False})
    app.run(host="127.0.0.1", port=8018, debug=False)
