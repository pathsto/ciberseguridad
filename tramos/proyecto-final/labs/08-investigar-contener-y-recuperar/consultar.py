"""Mira una base SQLite sin tocarla: trabaja sobre un duplicado temporal.

Uso: python3 consultar.py ARCHIVO                 comprueba la integridad y cuenta las filas
     python3 consultar.py ARCHIVO "SELECT ..."    muestra lo que contesta la consulta
"""
import shutil
import sqlite3
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def duplicado(archivo):
    """Una conexión a un duplicado de esa base, con su -wal si lo tiene."""
    archivo = Path(archivo)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        destino = Path(tmp) / "base.db"
        shutil.copyfile(archivo, destino)
        wal = archivo.with_name(archivo.name + "-wal")
        if wal.is_file():
            shutil.copyfile(wal, destino.with_name("base.db-wal"))
        base = sqlite3.connect(destino)
        try:
            yield base
        finally:
            base.close()


def comprobar(archivo):
    """Los problemas que encuentra SQLite: una lista vacía si no encuentra ninguno."""
    try:
        with duplicado(archivo) as base:
            hallado = [str(f[0]) for f in base.execute("PRAGMA integrity_check")]
            return [] if hallado == ["ok"] else hallado
    except sqlite3.DatabaseError as error:
        return [str(error)]


def main(args):
    if len(args) not in (1, 2):
        sys.exit(__doc__)
    if not Path(args[0]).is_file():
        sys.exit(f"No existe {args[0]}")
    if len(args) == 2:
        with duplicado(args[0]) as base:
            hallado = base.execute(args[1])
            print(" | ".join(columna[0] for columna in hallado.description or ()))
            for fila in hallado:
                print(" | ".join("" if valor is None else str(valor) for valor in fila))
        return
    problemas = comprobar(args[0])
    if problemas:
        sys.exit("NO SIRVE: SQLite encontró problemas. " + problemas[0].splitlines()[0])
    print("integridad: ok")
    with duplicado(args[0]) as base:
        for tabla, in base.execute("SELECT name FROM sqlite_master WHERE type = 'table' "
                                   "AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall():
            cuantas = base.execute(f'SELECT COUNT(*) FROM "{tabla}"').fetchone()[0]
            print(f"{tabla:<12}{cuantas:>5}")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except sqlite3.Error as error:
        sys.exit(f"La consulta no anduvo: {error}")
