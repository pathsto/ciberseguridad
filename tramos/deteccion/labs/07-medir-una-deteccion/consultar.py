"""Corre una consulta sobre los registros de tu ronda. Solo lee.

python3 consultar.py regla.sql
python3 consultar.py "SELECT COUNT(*) FROM eventos"
python3 consultar.py regla.sql ensayo
"""
import os
import sqlite3
import sys
from pathlib import Path


def main(args):
    if not 1 <= len(args) <= 2 or args[1:] not in ([], ["ensayo"]):
        sys.exit("Uso: python3 consultar.py ARCHIVO.sql [ensayo], o la consulta entre comillas")
    trabajo = Path(os.environ.get("TRABAJO", "trabajo"))
    base = trabajo / ("ensayo.db" if args[1:] else "registros.db")
    if not base.exists():
        sys.exit(f"No encuentro {base}. Empezá con: bash preparar.sh")
    texto = args[0]
    if texto.endswith(".sql"):
        try:
            texto = Path(texto).read_text(encoding="utf-8")
        except OSError as e:
            sys.exit(f"No puedo abrir {args[0]}: {e.strerror}")
    con = sqlite3.connect(f"{base.resolve().as_uri()}?mode=ro", uri=True)
    try:
        cursor = con.execute(texto)
        filas = [[d[0] for d in cursor.description or []]]
        filas += [["NULL" if v is None else str(v) for v in f] for f in cursor]
    except (sqlite3.Error, sqlite3.Warning) as e:
        sys.exit(f"SQLite no aceptó la consulta: {e}")
    anchos = [max(map(len, col)) for col in zip(*filas)]
    for fila in filas:
        print("  ".join(v.ljust(a) for v, a in zip(fila, anchos)).rstrip())
    cuantas = len(filas) - 1
    print(f"({cuantas} {'fila' if cuantas == 1 else 'filas'})")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except BrokenPipeError:
        sys.stderr.close()
