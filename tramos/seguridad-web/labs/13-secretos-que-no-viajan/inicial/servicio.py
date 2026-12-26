"""El servicio simulado que emite las claves y decide cuáles acepta. No usa la red.

Uso:
  python3 servicio.py listar
  python3 servicio.py probar            pide la clave sin mostrarla
  python3 servicio.py revocar NOMBRE
  python3 servicio.py emitir NOMBRE     guarda la clave nueva en repo/claves.env, sin mostrarla

De cada clave guarda la huella (SHA-256), no la clave.
"""
import getpass
import hashlib
import json
import secrets
import string
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PERMITE = {
    "avisos": "mandar mensajes a los clientes",
    "respaldo": "bajar la copia completa de la base",
    "turnos": "ver los horarios libres",
    "repuestos": "consultar precios y encargar",
}
PRECIOS = {"pantalla": 21000, "bateria": 14000, "revision": 0}


def huella(clave):
    return hashlib.sha256(clave.encode()).hexdigest()


class Servicio:
    def __init__(self, ruta=AQUI / "servicio.json"):
        self.ruta = Path(ruta)
        self.claves = json.loads(self.ruta.read_text("utf-8")) if self.ruta.exists() else []

    def guardar(self):
        self.ruta.write_text(json.dumps(self.claves, indent=2), encoding="utf-8")

    def emitir(self, para):
        """Crea una clave al azar para eso. La segunda de «avisos» se llama «avisos-2»."""
        if para not in PERMITE:
            raise ValueError(f"No hay claves para «{para}». Hay para: {', '.join(PERMITE)}.")
        clave = "tlr_" + "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))
        cuantas = sum(c["para"] == para for c in self.claves)
        nombre = para if not cuantas else f"{para}-{cuantas + 1}"
        self.claves.append({"nombre": nombre, "para": para, "vale": True, "huella": huella(clave)})
        self.guardar()
        return clave

    def revocar(self, nombre):
        hallada = [c for c in self.claves if c["nombre"] == nombre]
        if not hallada:
            raise ValueError(f"No hay ninguna clave que se llame «{nombre}».")
        hallada[0]["vale"] = False
        self.guardar()

    def cual(self, clave):
        """Los datos de esa clave, o None si el servicio nunca la emitió."""
        return next((c for c in self.claves if c["huella"] == huella(clave)), None)

    def pedir(self, clave, para, dato=""):
        """Lo que hace la aplicación. Con una clave que no vale lanza PermissionError."""
        hallada = self.cual(clave)
        if hallada is None or not hallada["vale"] or hallada["para"] != para:
            raise PermissionError("El servicio rechazó la clave.")
        return {"avisos": "en cola", "turnos": ["9:00", "11:30", "16:00"],
                "respaldo": "copia", "repuestos": PRECIOS.get(dato)}[para]


def anotar(archivo, nombre, clave):
    """Pone NOMBRE=clave en el archivo, en lugar de la anterior si había."""
    renglones = archivo.read_text("utf-8").splitlines() if archivo.exists() else []
    renglones = [r for r in renglones if r.partition("=")[0].strip() != nombre]
    archivo.touch(mode=0o600)
    archivo.write_text("\n".join([*renglones, f"{nombre}={clave}"]) + "\n", encoding="utf-8")


def main(orden="", nombre=""):
    servicio = Servicio()
    if orden == "listar":
        for c in servicio.claves:
            print(f"{c['nombre']:12} {'vale' if c['vale'] else 'revocada':9} permite {PERMITE[c['para']]}")
    elif orden == "probar":
        clave = getpass.getpass("Pegá la clave y Enter (no se ve): ") if sys.stdin.isatty() else input()
        c = servicio.cual(clave.strip())
        if c is None:
            print("Rechazada: el servicio no emitió esa clave.")
        else:
            print(f"{'Aceptada' if c['vale'] else 'Rechazada, está revocada'}: es «{c['nombre']}».")
    elif orden == "revocar" and nombre:
        servicio.revocar(nombre)
        print(f"Revocada: «{nombre}».")
    elif orden == "emitir" and nombre:
        clave = servicio.emitir(nombre)
        anotar(AQUI / "repo" / "claves.env", nombre.upper(), clave)
        print(f"Emitida: «{servicio.claves[-1]['nombre']}». Está en repo/claves.env, como {nombre.upper()}.")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(*sys.argv[1:3]))
    except ValueError as error:
        sys.exit(str(error))
