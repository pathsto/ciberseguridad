"""Optativo: el taller en el navegador, solo en esta máquina."""
import logging
import secrets
import sys
from pathlib import Path

from werkzeug.security import generate_password_hash

from taller import create_app
from taller.base import CUENTAS, crear

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from servicio import Servicio  # noqa: E402

ruta = Path("taller.db")
if not ruta.exists():
    contras = {nombre: secrets.token_urlsafe(9) for _, nombre, _ in CUENTAS}
    crear(ruta, {nombre: generate_password_hash(contra) for nombre, contra in contras.items()})
    print("Base nueva. Las contraseñas se muestran una sola vez:")
    for nombre, contra in contras.items():
        print("  ", nombre, contra)

Path("registro").mkdir(exist_ok=True)
hoja = logging.FileHandler("registro/taller.log", encoding="utf-8")
hoja.setFormatter(logging.Formatter("%(asctime)s %(message)s"))
logging.getLogger("taller").addHandler(hoja)
logging.getLogger("taller").setLevel(logging.INFO)

# Sin HTTPS no todos los navegadores aceptan una cookie Secure: acá, y solo acá, va apagada.
app = create_app({"BASE": str(ruta), "COOKIE_SEGURA": False, "SERVICIO": Servicio()})
app.run(host="127.0.0.1", port=8018, debug=False)
