"""Lo que pasa en los días siguientes a la migración, ya con el código nuevo.
What happens in the days after the migration, already with the new code.

    python3 despues.py arreglos.db
"""
import sqlite3
import sys
from pathlib import Path

# Cinco arreglos cargados después. / Five repairs added afterwards.
CARGADOS = [("Caño roto", "Patio", "alta"), ("Timbre mudo", "Entrada", "normal"), ("Enchufe suelto", "Pasillo", "alta"),
            ("Pintura saltada", "Escalera", "baja"), ("Portón trabado", "Garaje", "alta")]
# Dos de los viejos se cerraron. / Two of the old ones were closed.
CERRADOS = [4, 7]
# A tres de los viejos alguien les puso prioridad. / Someone gave three of the old ones a priority.
URGENTES = [3, 8, 11]

if __name__ == "__main__":
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit("python3 despues.py arreglos.db")
    con = sqlite3.connect(sys.argv[1])
    if con.execute("PRAGMA user_version").fetchone()[0] != 1:
        sys.exit("Esta base no está migrada. / This database hasn't been migrated.")
    if con.execute("SELECT 1 FROM arreglos WHERE titulo = 'Caño roto'").fetchone():
        sys.exit("Esto ya pasó: no lo repito. / This already happened: I'm not repeating it.")
    with con:  # acá sí: son INSERT y UPDATE / here it does work: they're INSERT and UPDATE
        con.executemany("INSERT INTO arreglos (titulo, detalle, sector, prioridad, creado_por, creado_en)"
                        " VALUES (?, 'Cargado después.', ?, ?, 2, '2027-04-06 10:15')", CARGADOS)
        con.executemany("UPDATE arreglos SET estado = 'cerrado' WHERE id = ?", [(n,) for n in CERRADOS])
        con.executemany("UPDATE arreglos SET prioridad = 'alta' WHERE id = ?", [(n,) for n in URGENTES])
    con.close()
    print("Listo. / Done.")
