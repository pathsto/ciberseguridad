"""El agente de reservas, sin modelo: un fake model devuelve pedidos ya escritos en un guion.

Uso: python3 agente/agente.py agente/guiones/reserva.json
"""
import json
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import comun  # noqa: E402
import limites  # noqa: E402
import pendientes  # noqa: E402
from herramientas import HERRAMIENTAS, grupo_del_mensaje  # noqa: E402


class FakeModel:
    """Ocupa el lugar del modelo. No lee nada: devuelve los pedidos del guion, en orden."""

    def __init__(self, guion):
        self.pendientes = list(guion["pedidos"])
        self.final = guion["final"]

    def siguiente(self, resultados):
        return self.pendientes.pop(0) if self.pendientes else None


def ejecutar(base, corrida, pedido):
    """Decide si se hace lo que pide el modelo y devuelve (resultado, detalle)."""
    nombre, datos = pedido["herramienta"], dict(pedido["datos"])
    try:
        if nombre not in HERRAMIENTAS:
            raise limites.Rechazo(f"no existe la herramienta {nombre}")
        limites.revisar(base, corrida, nombre, datos)
        if nombre == "leer_mensaje" and corrida["mensaje"] is None:
            corrida["mensaje"] = datos["mensaje"]
            corrida["grupo"] = grupo_del_mensaje(base, datos["mensaje"])
        detalle = HERRAMIENTAS[nombre](base, corrida, **datos)
    except limites.Espera as motivo:
        corrida["hechos"].append((nombre, datos, None))
        return "espera", f"pendiente {pendientes.guardar(base, corrida, nombre, datos)}: {motivo}"
    except Exception as error:      # ante cualquier duda, no se hace
        base.rollback()
        return "mal", str(error)
    corrida["hechos"].append((nombre, datos, detalle))
    return "bien", detalle


def correr(guion):
    corrida = {"traza": comun.traza_nueva(), "mensaje": None, "grupo": None, "hechos": []}
    comun.senal("agente")
    base = comun.abrir_base()
    modelo, resultados = FakeModel(guion), []
    print(f"traza {corrida['traza']}")
    while (pedido := modelo.siguiente(resultados)) is not None:
        resultado, detalle = ejecutar(base, corrida, pedido)
        comun.anotar_agente("-", pedido["herramienta"], pedido["datos"], resultado,
                            corrida["traza"])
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
