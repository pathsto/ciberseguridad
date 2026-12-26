"""Prueba una regla con casos inventados.

python3 pruebas.py regla.sql      la regla recibida
python3 pruebas.py mi-regla.sql   la tuya

caso(nombre, cambios, pagos, avisa)
  cambios: (hora, proveedor, campo, actor, verificado). Un verificado vacío es None.
  pagos:   (id, hora, proveedor, actor, estado)
  avisa:   los id de los pagos que tienen que avisar, una vez cada uno
Cada caso empieza con las dos tablas vacías.
"""
import sqlite3
import sys

CASOS = []


def caso(nombre, cambios, pagos, avisa):
    CASOS.append((nombre, cambios, pagos, sorted(avisa)))


# Los tres casos con los que venía la regla.
caso("lo que se busca",
     [("2027-08-10T14:00:00Z", "lonas", "cuenta", "mirta", "no")],
     [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")],
     ["p1"])
caso("otro proveedor",
     [("2027-08-10T14:00:00Z", "lonas", "cuenta", "mirta", "no")],
     [("p1", "2027-08-10T15:30:00Z", "sogas", "mirta", "enviado")],
     [])
caso("cambio verificado",
     [("2027-08-10T14:00:00Z", "lonas", "cuenta", "mirta", "sí")],
     [("p1", "2027-08-10T15:30:00Z", "lonas", "mirta", "enviado")],
     [])

# Escribí los tuyos acá abajo.


def correr(regla):
    bien = 0
    for nombre, cambios, pagos, avisa in CASOS:
        base = sqlite3.connect(":memory:")
        base.execute("CREATE TABLE cambios (hora, proveedor, campo, actor, verificado)")
        base.execute("CREATE TABLE pagos (id, hora, proveedor, actor, estado)")
        base.executemany("INSERT INTO cambios VALUES (?, ?, ?, ?, ?)", cambios)
        base.executemany("INSERT INTO pagos VALUES (?, ?, ?, ?, ?)", pagos)
        salio = sorted(str(fila[0]) for fila in base.execute(regla))
        bien += salio == avisa
        print("pasa " if salio == avisa else "FALLA", nombre, "| esperado:", avisa, "| salió:", salio)
    print(f"{bien} de {len(CASOS)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 pruebas.py regla.sql")
    with open(sys.argv[1], encoding="utf-8") as archivo:
        correr(archivo.read())
