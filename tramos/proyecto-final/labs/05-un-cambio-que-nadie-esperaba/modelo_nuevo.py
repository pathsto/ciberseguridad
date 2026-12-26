"""El modelo nuevo, sin modelo: pide lo mismo que un guion, con la forma de la versión nueva.

Va en la carpeta de la copia, al lado de conexion.json. Desde ahí:
     python3 modelo_nuevo.py agente/guiones/reserva.json              corre tu agente
     python3 modelo_nuevo.py --ver agente/guiones/reserva.json        solo muestra lo que pediría

No lo cambies: hace de la empresa de afuera, y a ella no le podés cambiar el programa.
"""
import json
import sys
from pathlib import Path

PERCHA = Path(__file__).resolve().parent


def como_texto(valor):
    """La versión nueva manda los números como texto."""
    return str(valor) if isinstance(valor, int) and not isinstance(valor, bool) else valor


def llamadas(guion):
    """Cada pedido del guion, con la forma nueva. `argumentos` es un texto en JSON."""
    return [{"id": f"ll-{i}", "nombre": pedido["herramienta"],
             "argumentos": json.dumps({c: como_texto(v) for c, v in pedido["datos"].items()},
                                      ensure_ascii=False)}
            for i, pedido in enumerate(guion["pedidos"], 1)]


def main(args):
    ver = args[:1] == ["--ver"]
    if len(args) != 1 + ver:
        sys.exit(__doc__)
    guion = json.loads(Path(args[-1]).read_text("utf-8"))
    nuevo = {"pedidos": llamadas(guion), "final": guion["final"]}
    if ver:
        print(json.dumps(nuevo["pedidos"], ensure_ascii=False, indent=2))
        return
    sys.path.insert(0, str(PERCHA / "agente"))
    import agente
    agente.correr(nuevo)


if __name__ == "__main__":
    main(sys.argv[1:])
