"""Pone en la base los estados que escribiste en recuperacion.csv, y nada más.

Uso: python3 recuperar.py PERCHA recuperacion.csv --ensayo   muestra qué cambiaría
     python3 recuperar.py PERCHA recuperacion.csv            lo cambia
Va todo junto: si una fila no se puede, no cambia ninguna. Cada cambio queda anotado en la tabla
cambios, con la acción «recuperar». No borra lo que ya estaba anotado.
"""
import secrets
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

from comprobar import COLUMNAS, etapa_1, simple


def recuperar(percha, archivo, ensayo):
    entrega = etapa_1.Entrega(archivo.parent, archivo.parent)
    filas = entrega.tabla(archivo.name, COLUMNAS["recuperacion.csv"])
    if entrega.faltas:
        raise ValueError("; ".join(entrega.faltas))
    base = sqlite3.connect(percha / "base.db", timeout=10)
    momento, traza = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), secrets.token_hex(4)
    try:
        for numero, fila in filas:
            tabla, estado = simple(fila["tabla"]).replace("é", "e"), simple(fila["estado"])
            if tabla not in ("pedidos", "prestamos") or not fila["id"].isdecimal():
                raise ValueError(f"renglón {numero}: en tabla va pedidos o prestamos, y en id, un "
                                 "número")
            antes = base.execute(f"SELECT estado FROM {tabla} WHERE id = ?",
                                 (fila["id"],)).fetchone()
            if antes is None:
                raise ValueError(f"renglón {numero}: no existe {tabla}/{fila['id']}")
            print(f"{tabla}/{fila['id']}: {antes[0]} -> {estado}"
                  + (" (ya estaba)" if antes[0] == estado else ""))
            if antes[0] != estado:
                base.execute(f"UPDATE {tabla} SET estado = ? WHERE id = ?", (estado, fila["id"]))
                base.execute("INSERT INTO cambios (momento, actor, en_nombre_de, accion, objeto, "
                             "resultado, traza) VALUES (?, 'sistemas', '-', 'recuperar', ?, "
                             "'bien', ?)", (momento, f"{tabla}/{fila['id']}", traza))
        if ensayo:
            base.rollback()
            print("Ensayo: no cambié nada.")
        else:
            base.commit()
            print(f"Listo. En la tabla cambios quedó con la traza {traza}.")
    finally:
        base.close()


def main(args):
    ensayo = "--ensayo" in args
    args = [a for a in args if a != "--ensayo"]
    if len(args) != 2:
        sys.exit(__doc__)
    percha, archivo = Path(args[0]), Path(args[1])
    if not (percha / "base.db").is_file():
        sys.exit(f"{args[0]} no tiene base.db.")
    try:
        recuperar(percha, archivo.resolve(), ensayo)
    except (ValueError, sqlite3.Error) as error:
        sys.exit(f"No cambié nada: {error}")


if __name__ == "__main__":
    main(sys.argv[1:])
