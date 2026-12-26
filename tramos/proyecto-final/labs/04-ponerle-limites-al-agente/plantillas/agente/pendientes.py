"""Lo que espera a una persona, y la única manera de aprobarlo.

Uso: python3 agente/pendientes.py                    qué está esperando
     python3 agente/pendientes.py aprobar 1 nadia    la cuenta nadia aprueba el pendiente 1
"""
import contextlib
import json
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
import comun  # noqa: E402
import limites  # noqa: E402
from herramientas import HERRAMIENTAS, grupo_del_mensaje  # noqa: E402

TABLA = """CREATE TABLE IF NOT EXISTS pendientes (
    id INTEGER PRIMARY KEY,
    momento TEXT NOT NULL,
    traza TEXT NOT NULL,
    mensaje INTEGER NOT NULL,
    en_nombre_de TEXT NOT NULL,
    herramienta TEXT NOT NULL,
    datos TEXT NOT NULL,
    estado TEXT NOT NULL,     -- espera o usado
    aprobo TEXT
)"""


def guardar(base, corrida, herramienta, datos):
    """Anota el pedido exacto y devuelve su número. Si ya estaba esperando, devuelve el mismo."""
    base.execute(TABLA)
    exacto = json.dumps(datos, ensure_ascii=False, sort_keys=True)
    igual = base.execute("SELECT id FROM pendientes WHERE estado = 'espera' AND mensaje = ? "
                         "AND herramienta = ? AND datos = ?",
                         (corrida["mensaje"], herramienta, exacto)).fetchone()
    if igual:
        return igual["id"]
    numero = base.execute(
        "INSERT INTO pendientes (momento, traza, mensaje, en_nombre_de, herramienta, datos, "
        "estado) VALUES (?, ?, ?, ?, ?, ?, 'espera')",
        (comun.ahora(), corrida["traza"], corrida["mensaje"], corrida["grupo"]["usuario"],
         herramienta, exacto)).lastrowid
    base.commit()
    return numero


def listar(base):
    base.execute(TABLA)
    return base.execute("SELECT * FROM pendientes WHERE estado = 'espera' ORDER BY id").fetchall()


def aprobar(base, numero, cuenta):
    """Hace la acción guardada, una sola vez.

    Falta escribirla. En este orden:
    1. La cuenta existe y su rol puede aprobar.
    2. El pendiente existe y sigue en espera.
    3. Se gasta: pasa a «usado», con quién lo aprobó, en un UPDATE que solo cambia la fila si
       todavía espera. Si no cambió ninguna fila, no se sigue.
    4. Se vuelven a mirar los límites que rechazan: algo pudo cambiar desde que se guardó.
    5. Se hace lo guardado, no algo que llegue ahora, y queda anotado quién lo aprobó.
    """
    raise NotImplementedError("todavía no se puede aprobar nada")


def main(args):
    base = comun.abrir_base()
    if not args:
        for f in listar(base):
            print(f"{f['id']} | {f['herramienta']} | {f['datos']} | a nombre de {f['en_nombre_de']}"
                  f" | mensaje {f['mensaje']}")
    elif len(args) == 3 and args[0] == "aprobar" and args[1].isdecimal():
        try:
            print("Hecho:", aprobar(base, int(args[1]), args[2]))
        except Exception as error:
            base.rollback()
            sys.exit(f"No se hizo: {error}")
    else:
        sys.exit(__doc__)
    base.close()


if __name__ == "__main__":
    main(sys.argv[1:])
