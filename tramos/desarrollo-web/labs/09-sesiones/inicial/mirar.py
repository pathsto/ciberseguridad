"""Muestra las cuentas y las sesiones que hay en tu base. No cambia nada, salvo que pidas «vencer».
Shows the accounts and sessions in your database. It changes nothing, unless you ask for "vencer".

    python mirar.py             las cuentas y las sesiones / the accounts and the sessions
    python mirar.py vencer      pone todas las sesiones en el pasado / puts every session in the past
"""
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent / "arreglos.db"


def main(argumentos):
    if argumentos not in ([], ["vencer"]):
        print(__doc__)
        return 2
    try:
        con = sqlite3.connect(BASE.as_uri() + "?mode=rw", uri=True)
    except sqlite3.OperationalError as error:
        print(f"{error}. ¿Corriste crear-base? / Did you run crear-base?")
        return 1
    try:
        if argumentos:
            with con:
                con.execute("UPDATE sesiones SET vence_en = '2001-01-01 00:00:00'")
        print("personas (usuario | nombre | rol | hash_clave)")
        for usuario, nombre, rol, clave in con.execute("SELECT usuario, nombre, rol, hash_clave FROM personas ORDER BY id"):
            print(f"  {usuario} | {nombre} | {rol} | {clave[:32] + '…' if clave else '-'}")
        print("sesiones (hash_token | usuario | vence_en)")
        filas = con.execute("SELECT s.hash_token, p.usuario, s.vence_en FROM sesiones AS s"
                            " JOIN personas AS p ON p.id = s.persona_id ORDER BY s.vence_en, s.hash_token").fetchall()
        for token, usuario, vence in filas:
            print(f"  {token} | {usuario} | {vence}")
        print(f"  total: {len(filas)}")
    except sqlite3.OperationalError as error:
        print(f"{error}. ¿Corriste crear-base? / Did you run crear-base?")
        return 1
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
