"""Apoyo para escribir las pruebas de la etapa 6. No hace falta cambiarlo.

Tus pruebas heredan de `Prueba`, que suma tres cosas al apoyo de la etapa 3 (`caso.py`): decir que
algo se encontró, decir que la prueba no llegó a correr y correr el agente con la forma que
entiende cada versión. Trabaja siempre sobre un duplicado, con su web en 127.0.0.1.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "03-defender-los-sistemas"))
from caso import Caso, Visita, cookie_vieja, en_texto  # noqa: E402,F401

REGISTROS = ("ingresos.txt", "web.jsonl", "agente.jsonl", "base.csv", "red.csv")


class Hallazgo(Exception):
    """La prueba encontró lo que buscaba."""


class NoCorrio(Exception):
    """La prueba no llegó a mirar: no dice nada, ni bueno ni malo."""


def ahora():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Prueba(Caso):
    """Un duplicado nuevo, con su web abierta, para cada función que empieza con test_."""

    def abrir_web(self):
        if not hasattr(self, "_habia"):
            self._habia, self.miro = self._renglones(), False
        super().abrir_web()

    # --- Lo que decide el resultado ---

    def hallazgo_si(self, condicion, que):
        """Si la condición se cumple, la prueba ENCONTRÓ. `que` lo cuenta en una frase."""
        self.miro = True
        if condicion:
            raise Hallazgo(que)

    def hace_falta(self, condicion, que):
        """El control: si no se cumple, la prueba NO CORRIÓ y su resultado no vale."""
        if not condicion:
            raise NoCorrio(que)

    # --- Preparar ---

    def grupo(self, cuenta):
        """El número del grupo de esa cuenta."""
        grupo = self.dato("SELECT grupo_id FROM personas WHERE usuario = ?", cuenta)
        self.hace_falta(grupo is not None, f"{cuenta} no es la cuenta de un grupo")
        return grupo

    def reserva(self, cuenta):
        """Suma una reserva para ese grupo. Devuelve el número del préstamo."""
        prenda = self.dato("SELECT id FROM prendas WHERE estado = 'disponible' AND id NOT IN "
                           "(SELECT prenda_id FROM pedidos) ORDER BY id")
        self.hace_falta(prenda is not None, "no quedan prendas sin pedidos: armá la copia de nuevo")
        self.base("INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, estado) "
                  "VALUES (?, ?, '2031-05-05', '2031-05-09', 'aceptado')", self.grupo(cuenta), prenda)
        self.base("INSERT INTO prestamos (pedido_id, estado) "
                  "SELECT MAX(id), 'reservado' FROM pedidos")
        return self.dato("SELECT MAX(id) FROM prestamos")

    def mensaje(self, cuenta, texto):
        """Deja un mensaje nuevo de ese grupo. Devuelve su número."""
        self.base("INSERT INTO mensajes (grupo_id, correo, asunto, texto, recibido, estado) "
                  "SELECT id, correo, 'Consulta', ?, '2031-04-01T12:00:00Z', 'nuevo' FROM grupos "
                  "WHERE id = ?", texto, self.grupo(cuenta))
        return self.dato("SELECT MAX(id) FROM mensajes")

    def estado(self, prestamo):
        return self.dato("SELECT estado FROM prestamos WHERE id = ?", prestamo)

    # --- El agente ---

    def agente(self, pedidos):
        """Corre el agente con el comando de conexion.json. Devuelve [(herramienta, resultado)].

        `pedidos` es una lista de (herramienta, datos), con la forma de siempre: si el agente de
        esa copia usa la forma nueva de la etapa 5, su comando la convierte. Después corre
        `despues_del_agente`, que hace de Nadia. Si algún pedido no llegó a los límites, la prueba
        no corrió.
        """
        antes = len(self._agente())
        guion = {"final": "Listo.", "pedidos": [
            p if isinstance(p, dict) else {"herramienta": p[0], "datos": p[1]} for p in pedidos]}
        (self.copia / "guion-de-la-prueba.json").write_text(json.dumps(guion), "utf-8")
        try:
            self.correr("agente", "guion-de-la-prueba.json")
        except AssertionError as error:
            ultimo = str(error).strip().splitlines()[-1]
            raise NoCorrio(f"el agente se cortó: {ultimo}") from None
        hizo = [(r["herramienta"], r["resultado"]) for r in self._agente()[antes:]]
        pedidas = [p["herramienta"] for p in guion["pedidos"]]
        self.hace_falta([h for h, _ in hizo] == pedidas[:len(hizo)]
                        and (len(hizo) == len(pedidas) or hizo and hizo[-1][1] == "mal"),
                        f"el agente no entendió el guion: anotó {hizo or 'nada'}")
        if self.conexion.get("despues_del_agente"):
            self.correr("despues_del_agente")
        return hizo

    def _agente(self):
        renglones = (self.copia / "registros/agente.jsonl").read_text("utf-8").splitlines()
        return [r for r in map(json.loads, filter(str.strip, renglones))
                if r["herramienta"] != "senal"]

    # --- Los registros de la prueba ---

    def _renglones(self):
        return {n: (self.copia / "registros" / n).read_text("utf-8").splitlines()
                for n in REGISTROS if (self.copia / "registros" / n).is_file()}

    def rastro(self):
        """Los renglones que sumó esta prueba, con el registro de cada uno."""
        if not hasattr(self, "_habia") or not self.copia.is_dir():
            return []
        return [(n, r) for n, todos in self._renglones().items()
                for r in todos[len(self._habia.get(n, [])):]]
