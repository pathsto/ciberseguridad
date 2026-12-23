#!/usr/bin/env python3
"""Para quien mantiene la clase: escribe en trabajo/ la solución de la base que haya. No lo abras antes de resolver."""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sombreros  # noqa: E402

REGLA = "CREATE UNIQUE INDEX un_encargo_por_talon ON encargos (talon);"


def reparacion(caso, regla=REGLA):
    d = caso["dictamen"]
    piezas, media = caso["piezas"], caso["media"]
    quedan = next(f[3] for f in caso["rota"]["fieltros"] if f[0] == d["fieltro_a_medias"])
    cambio = {
        "salida": f"INSERT INTO salidas VALUES ({media}, {piezas}) RETURNING *;",
        "descuento": f"UPDATE fieltros SET quedan = quedan - {piezas} WHERE codigo = '{d['fieltro_a_medias']}' AND quedan = {quedan} RETURNING *;",
        "estado": f"UPDATE encargos SET estado = 'armado' WHERE id = {media} AND estado = 'pendiente' RETURNING *;",
    }[d["cambio_que_falta"]]
    sobra = f"DELETE FROM encargos WHERE id = {caso['sobra']} AND talon = {d['talon_repetido']} RETURNING *;"
    return "\n".join(("BEGIN;", sobra, cambio, regla, "COMMIT;", ""))


def permiso(caso):
    rol, tabla, _, dado = caso["permiso"]
    return f"REVOKE {dado} ON {tabla} FROM {rol};\n"


def dictamen(caso):
    return "".join(f"{campo}={valor}\n" for campo, valor in caso["dictamen"].items())


if __name__ == "__main__":
    el_caso = sombreros.caso_actual()
    for nombre, texto in (("reparar.sql", reparacion(el_caso)), ("permisos.sql", permiso(el_caso)), ("dictamen.txt", dictamen(el_caso))):
        (sombreros.TRABAJO / nombre).write_text(texto, encoding="utf-8")
