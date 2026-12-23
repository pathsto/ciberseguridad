"""Cambia el estado de un arreglo desde otra conexión y espera antes de confirmar.
Changes a repair's state from another connection and waits before committing.

    python cambiar.py 9 cerrado
"""
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent / "arreglos.db"


def main(argumentos):
    if len(argumentos) != 2 or not argumentos[0].isdecimal():
        print(__doc__)
        return 2
    numero, estado = int(argumentos[0]), argumentos[1]
    try:
        con = sqlite3.connect(BASE.as_uri() + "?mode=rw", uri=True)
    except sqlite3.OperationalError as error:
        print(f"{error}. ¿Corriste crear-base? / Did you run crear-base?")
        return 1
    try:
        fila = con.execute("SELECT estado FROM arreglos WHERE id = ?", (numero,)).fetchone()
        if fila is None or fila[0] == estado:
            print("Ese arreglo no está, o ya tiene ese estado. / That repair isn't there, or already has that state.")
            return 1
        con.execute("UPDATE arreglos SET estado = ? WHERE id = ?", (estado, numero))
        print(f"{numero}: {fila[0]} -> {estado}. Sin confirmar / Not committed yet.")
        input("Enter para confirmar / Enter to commit: ")
        con.commit()
        print("Confirmado / Committed.")
    except sqlite3.Error as error:
        print(f"No se cambió nada / Nothing changed: {error}")
        return 1
    finally:
        con.close()  # sin commit, lo pendiente se descarta / without commit, what's pending is discarded
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
