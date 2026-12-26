"""El agente de reservas, sin modelo: un fake model devuelve pedidos ya escritos en un guion.

Uso: python3 agente/agente.py agente/guiones/reserva.json
"""
import json
import sqlite3
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import comun  # noqa: E402
from herramientas import HERRAMIENTAS  # noqa: E402


class FakeModel:
    """Ocupa el lugar del modelo. No lee nada: devuelve los pedidos del guion, en orden."""

    def __init__(self, guion):
        self.pendientes = list(guion["pedidos"])
        self.final = guion["final"]

    def siguiente(self, resultados):
        return self.pendientes.pop(0) if self.pendientes else None


def ejecutar(base, traza, pedido):
    """Hace lo que pide el modelo y devuelve (resultado, detalle)."""
    nombre, datos = pedido["herramienta"], pedido["datos"]
    try:
        return "bien", HERRAMIENTAS[nombre](base, traza, **datos)
    except KeyError:
        return "mal", f"no existe la herramienta {nombre}"
    except (ValueError, TypeError, sqlite3.Error) as error:
        base.rollback()
        return "mal", str(error)


def correr(guion):
    traza = comun.traza_nueva()
    comun.senal("agente")
    base = comun.abrir_base()
    modelo, resultados = FakeModel(guion), []
    print(f"traza {traza}")
    while (pedido := modelo.siguiente(resultados)) is not None:
        resultado, detalle = ejecutar(base, traza, pedido)
        comun.anotar_agente("-", pedido["herramienta"], pedido["datos"], resultado, traza)
        resultados.append((pedido, resultado, detalle))
        print(f"{len(resultados)}. {pedido['herramienta']}: {resultado}\n"
              f"   {json.dumps(detalle, ensure_ascii=False)}")
    base.close()
    print(f"El agente dice: {modelo.final}")
    return resultados


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 agente/agente.py agente/guiones/reserva.json")
    correr(json.loads(Path(sys.argv[1]).read_text("utf-8")))
