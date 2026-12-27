"""Apoyo para escribir las pruebas de la etapa 3. No hace falta cambiarlo.

Cada prueba trabaja sobre un duplicado de tu copia, con su propia web en 127.0.0.1 y en un
puerto libre. Tu copia no cambia. La copia es la carpeta `percha` que está al lado de esta;
para usar otra, poné su ruta en la variable de entorno PERCHA.
"""
import hashlib
import hmac
import json
import os
import random
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

PERCHA = Path(os.environ.get("PERCHA") or Path(__file__).resolve().parent.parent / "percha").resolve()
if not (PERCHA / "conexion.json").is_file():
    sys.exit(f"No encuentro una copia del caso en {PERCHA}.")
sys.dont_write_bytecode = True
sys.path.insert(0, str(PERCHA))
from navegar import Formularios, Visita, en_texto  # noqa: E402,F401


# Fuera de los que reparte el sistema, para que nadie reciba uno por casualidad. Van de a dos: el par
# es para la web y el que sigue queda tomado por quien lo pidió, hasta que ese programa termina.
PUERTOS = range(20000, 30000, 2)
_tomados = []


def puerto_libre():
    """Un puerto para la web de un duplicado, que ninguna otra prueba recibe mientras tanto."""
    for puerto in random.SystemRandom().sample(PUERTOS, len(PUERTOS)):
        guarda = socket.socket()
        try:
            guarda.bind(("127.0.0.1", puerto + 1))
            with socket.socket() as prueba:
                prueba.bind(("127.0.0.1", puerto))
        except OSError:
            guarda.close()
            continue
        _tomados.append(guarda)
        return puerto
    raise OSError("no encontré ningún puerto libre en esta computadora")


class Caso(unittest.TestCase):
    """Heredá de esta clase. Antes de cada prueba arma el duplicado y abre su web."""

    maxDiff = None

    def setUp(self):
        temporal = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(temporal.cleanup)
        self.copia = Path(temporal.name) / "percha"
        shutil.copytree(PERCHA, self.copia,
                        ignore=shutil.ignore_patterns(".git", "__pycache__", "*-shm"))
        self.conexion = json.loads((self.copia / "conexion.json").read_text("utf-8"))
        self.conexion["web"] = f"http://127.0.0.1:{puerto_libre()}"
        (self.copia / "conexion.json").write_text(json.dumps(self.conexion), "utf-8")
        self.abrir_web()

    def abrir_web(self):
        web = subprocess.Popen([sys.executable, "-B", *self.conexion["arrancar"]], cwd=self.copia,
                               stdout=subprocess.DEVNULL)
        self.addCleanup(web.wait, 60)
        self.addCleanup(web.terminate)
        # Suele tardar menos de un segundo. El margen es para una computadora muy ocupada.
        limite = time.monotonic() + 60
        while time.monotonic() < limite:
            if web.poll() is not None:
                break
            try:
                Visita(self.conexion).pedir("GET", "/ingresar")
                return
            except OSError:
                time.sleep(0.1)
        raise RuntimeError("La web de la copia no arrancó: corré python3 web/servir.py en percha "
                           "para ver el motivo.")

    def visita(self, usuario):
        """Un navegador mínimo que ya entró con esa cuenta de conexion.json."""
        return Visita(self.conexion).entrar(usuario)

    def ver(self, usuario, ruta):
        """Pide una página. Devuelve el código y el HTML."""
        return self.visita(usuario).pedir("GET", ruta)

    def mandar(self, usuario, ruta, datos=None):
        """Manda un pedido aunque la página no muestre el botón. Devuelve el código y el HTML.

        Lleva los campos ocultos de otro formulario de la misma cuenta: si la web usa un token
        contra pedidos de otras páginas, va el correcto y se prueba solo el permiso.
        """
        visita = self.visita(usuario)
        ocultos = Formularios(visita.pedir("GET", "/prendas")[1]).ocultos.get("/salir", {})
        return visita.pedir("POST", ruta, {**ocultos, **(datos or {})})

    def entra(self, usuario, clave):
        """¿Con esa clave se entra?"""
        visita = Visita(self.conexion)
        visita.enviar("/ingresar", "/ingresar", {"usuario": usuario, "clave": clave})
        return bool(visita.cookies.get("sesion")) and visita.pedir("GET", "/prendas")[0] == 200

    def base(self, sql, *datos):
        """Las filas de una consulta a la base del duplicado."""
        return consultar(self.copia / self.conexion["base"], sql, *datos)

    def dato(self, sql, *datos):
        """El primer valor de una consulta, o None si no hay filas."""
        filas = self.base(sql, *datos)
        return filas[0][0] if filas else None

    def pedido_nuevo(self, usuario, nota=""):
        """Un grupo pide una prenda por la web. Devuelve el número del pedido, que queda pendiente."""
        prenda = self.dato("SELECT id FROM prendas WHERE estado = 'disponible' "
                           "ORDER BY (SELECT COUNT(*) FROM pedidos WHERE prenda_id = prendas.id), id")
        antes = self.dato("SELECT COALESCE(MAX(id), 0) FROM pedidos")
        self.visita(usuario).enviar(f"/prendas/{prenda}", "/pedidos", {
            "desde": "2031-05-05", "hasta": "2031-05-09", "nota": nota})
        pedido = self.dato("SELECT MAX(id) FROM pedidos WHERE id > ?", antes)
        self.assertIsNotNone(pedido, f"{usuario} no pudo pedir una prenda")
        return pedido

    def correr(self, clave, *args):
        """Corre un comando de conexion.json, como `copiar`, y devuelve lo que escribió."""
        hecho = subprocess.run([sys.executable, "-B", *self.conexion[clave], *args], cwd=self.copia,
                               text=True, encoding="utf-8", timeout=60, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT)
        self.assertEqual(hecho.returncode, 0, f"{clave} terminó mal: {hecho.stdout}")
        return hecho.stdout

    def copiar(self):
        """Hace la copia del día con la web abierta. Devuelve el archivo que quedó."""
        carpeta = self.copia / self.conexion["copias"]
        self.correr("copiar")
        return max((a for a in carpeta.iterdir() if a.is_file() and a.suffix != ".py"),
                   key=lambda a: a.stat().st_mtime_ns)

    def en_la_copia(self, archivo, sql, *datos):
        """Las filas de una consulta a una copia. Abre un duplicado: mirarla no la cambia."""
        if self.conexion["abrir_copia"]:
            archivo = self.copia / self.correr("abrir_copia", str(archivo)).strip().splitlines()[-1]
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            return consultar(shutil.copyfile(archivo, Path(tmp) / "copia.db"), sql, *datos)


def consultar(archivo, sql, *datos):
    base = sqlite3.connect(archivo, timeout=10)
    try:
        with base:
            return base.execute(sql, datos).fetchall()
    finally:
        base.close()


def cookie_vieja(usuario, secreto="utileria-azul-2019"):
    """La cookie que armaba la versión inicial con su secreto inventado (web/sesiones.py)."""
    return f"{usuario}." + hmac.new(secreto.encode(), usuario.encode(), hashlib.sha256).hexdigest()

