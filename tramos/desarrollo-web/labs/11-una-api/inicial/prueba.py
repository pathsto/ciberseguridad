"""Lo que comparten las pruebas: una base nueva para cada una y un pedido por renglón.
What the tests share: a new database for each one and one request per line."""
import sqlite3
import tempfile
import time
import unittest
from contextlib import closing
from pathlib import Path

from app import create_app
from base import crear_tablas
from cuentas import COOKIE, huella

# Inventadas. El arreglo 1 es de la persona 1; el 2, de la 2.
# Made up. Repair 1 belongs to person 1; repair 2, to person 2.
PERSONAS = [(1, "vera", "Vera", "vera@example.org", "vive"), (2, "omar", "Omar", "omar@example.org", "vive"),
            (3, "taller", "Taller", "taller@example.org", "mantenimiento"),
            (4, "agente", "Agente simulado", "agente@example.org", "agente")]
ARREGLOS = [(1, "Luz quemada", "La del primer piso", "Escalera", 1), (2, "Canilla que gotea", "", "Patio", 2)]
SESIONES = {"vive": 1, "mantenimiento": 3}  # rol: persona / role: person


class Prueba(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.base = Path(carpeta.name) / "prueba.db"
        crear_tablas(self.base)
        with closing(sqlite3.connect(self.base)) as base:
            base.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol) VALUES (?, ?, ?, ?, ?)",
                             PERSONAS)
            base.executemany("INSERT INTO arreglos (id, titulo, detalle, sector, creado_por) VALUES (?, ?, ?, ?, ?)",
                             ARREGLOS)
            base.executemany("INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, ?, ?)",
                             [(huella("sesion-" + rol), persona, int(time.time()) + 600)
                              for rol, persona in SESIONES.items()])
            base.execute("INSERT INTO tokens (hash_token, persona_id) VALUES (?, 4)", (huella("token-agente"),))
            base.commit()
        self.app = create_app({"DATABASE": self.base})

    def pedir(self, quien, pedido, tipo="", cuerpo=""):
        """Hace un pedido y devuelve la respuesta. / Makes a request and returns the response.

        quien/who: vive, mantenimiento, agente, nadie, token-falso.
        pedido/request: "GET /api/arreglos". tipo/type: json, texto. cuerpo/body: str.
        """
        cliente = self.app.test_client()
        cabeceras = {}
        if quien in SESIONES:
            cliente.set_cookie(COOKIE, "sesion-" + quien)
        elif quien in ("agente", "token-falso"):
            cabeceras["Authorization"] = "Bearer " + ("token-agente" if quien == "agente" else "otro")
        elif quien != "nadie":
            self.fail(f"quién / who: {quien}")
        if tipo:
            cabeceras["Content-Type"] = {"json": "application/json", "texto": "text/plain"}[tipo]
        metodo, ruta = pedido.split()
        return cliente.open(ruta, method=metodo, headers=cabeceras, data=cuerpo.encode("utf-8"))
