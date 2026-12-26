"""Lo que comparten las pruebas: una base nueva para cada una y dos ayudas.
What the tests share: a new database for each one and two helpers."""
import sqlite3
import tempfile
import time
import unittest
from contextlib import closing
from pathlib import Path

from app import create_app
from base import crear_tablas
from cuentas import COOKIE, huella

PERSONAS = [(1, "vera", "Vera", "vera@example.org", "vive"),
            (3, "agente", "Agente simulado", "agente@example.org", "agente")]


class Prueba(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.base = Path(carpeta.name) / "prueba.db"
        crear_tablas(self.base)
        with closing(sqlite3.connect(self.base)) as base:
            base.executemany("INSERT INTO personas (id, usuario, nombre, contacto, rol) VALUES (?, ?, ?, ?, ?)",
                             PERSONAS)
            base.execute("INSERT INTO sesiones (hash_token, persona_id, vence_en) VALUES (?, 1, ?)",
                         (huella("sesion-vera"), int(time.time()) + 600))
            base.execute("INSERT INTO tokens (hash_token, persona_id) VALUES (?, 3)", (huella("token-agente"),))
            base.commit()
        self.app = create_app({"BASE": self.base, "REGISTRO": Path(carpeta.name) / "registro.jsonl"})

    def cargar(self, quien="agente", clave=None, titulo="Persiana trabada"):
        """Carga un arreglo por la API y devuelve la respuesta. / Adds a repair through the API.

        quien/who: agente (token), vera (cookie). clave/key: Idempotency-Key.
        """
        cliente = self.app.test_client()
        cabeceras = {}
        if quien == "vera":
            cliente.set_cookie(COOKIE, "sesion-vera")
        else:
            cabeceras["Authorization"] = "Bearer token-agente"
        if clave is not None:
            cabeceras["Idempotency-Key"] = clave
        return cliente.post("/api/arreglos", json={"titulo": titulo, "sector": "Lavadero"}, headers=cabeceras)

    def cuantos(self):
        """Cuántos arreglos hay en la base. / How many repairs the database holds."""
        with closing(sqlite3.connect(self.base)) as base:
            return base.execute("SELECT count(*) FROM arreglos").fetchone()[0]
