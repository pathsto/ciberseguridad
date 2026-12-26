"""Las migraciones: cambios de la base, numerados y en orden. / Migrations: numbered, ordered database changes.

El número de la última aplicada queda en la base, en user_version. Una que ya se aplicó no se edita.
The number of the last one applied stays in the database, in user_version. Never edit one already applied.
"""
import sqlite3
from contextlib import closing
from datetime import datetime
from pathlib import Path

MIGRACIONES = {
    1: ["CREATE INDEX arreglos_por_persona ON arreglos (creado_por)"],
}


def migrar(ruta, copiar=True):
    """Aplica las que faltan, todas o ninguna, y cuenta qué hizo. Antes, saca una copia.
    Applies the pending ones, all or none, and says what it did. First, it makes a copy."""
    ruta = Path(ruta)
    with closing(sqlite3.connect(ruta, isolation_level=None)) as con:
        version = con.execute("PRAGMA user_version").fetchone()[0]
        faltan = [numero for numero in sorted(MIGRACIONES) if numero > version]
        if not faltan:
            return f"version {version}: nada que hacer / nothing to do"
        nombre = ""
        if copiar:
            copia = ruta.with_name(f"{ruta.stem}-v{version}-{datetime.now():%Y%m%d-%H%M%S-%f}.db")
            con.execute("VACUUM INTO ?", (str(copia),))
            nombre = f", copia / copy: {copia.name}"
        con.execute("BEGIN IMMEDIATE")
        try:
            for numero in faltan:
                for orden in MIGRACIONES[numero]:
                    con.execute(orden)
                con.execute(f"PRAGMA user_version = {numero:d}")
            con.execute("COMMIT")
        except BaseException:
            if con.in_transaction:
                con.execute("ROLLBACK")
            raise
        return f"version {version} -> {faltan[-1]}{nombre}"
