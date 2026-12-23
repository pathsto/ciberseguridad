#!/usr/bin/env python3
"""Para quien mantiene la clase: corre las consultas de las lecturas y de las preguntas, y compara lo que dicen."""
import sqlite3

SALINA = """
CREATE TABLE clientes (nombre text PRIMARY KEY NOT NULL);
INSERT INTO clientes VALUES ('Nerea'), ('Bruno'), ('Elvio');
CREATE TABLE ventas (id integer PRIMARY KEY, remito integer, cliente text NOT NULL REFERENCES clientes (nombre),
    bolsas integer NOT NULL, estado text NOT NULL);
INSERT INTO ventas VALUES (1, 801, 'Nerea', 10, 'pagada'), (2, 802, 'Bruno', 4, 'pagada'), (3, 803, 'Nerea', 6, 'pendiente'),
    (4, 804, 'Elvio', 8, 'pagada'), (5, 802, 'Bruno', 4, 'pendiente'), (6, 805, 'Elvio', 5, 'pagada');
CREATE TABLE cobros (venta integer REFERENCES ventas (id), monto integer NOT NULL);
INSERT INTO cobros VALUES (1, 100), (2, 40), (4, 80);
"""
SIN_COBRO = """SELECT v.id, v.cliente FROM ventas AS v
{} JOIN cobros AS c ON c.venta = v.id
WHERE v.estado = 'pagada' AND c.venta IS NULL"""


def igual(que, esperado, dio):
    if esperado != dio:
        raise SystemExit(f"FALLÓ: {que}: se esperaba {esperado} y dio {dio}")


def base(texto=""):
    con = sqlite3.connect(":memory:", isolation_level=None)
    con.executescript(texto)
    return con


def filas(con, sql):
    return con.execute(sql).fetchall()


def entra(con, *sentencias):
    """Dice si entran todas, y las deshace."""
    con.execute("BEGIN")
    try:
        for sentencia in sentencias:
            con.execute(sentencia)
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        con.execute("ROLLBACK")


con = base(SALINA)
igual("remito repetido", [(802, 2)], filas(con, "SELECT remito, COUNT(*) AS veces FROM ventas GROUP BY remito HAVING COUNT(*) > 1"))
igual("pagada sin cobro", [(6, "Elvio")], filas(con, SIN_COBRO.format("LEFT")))
igual("con INNER no encuentra", [], filas(con, SIN_COBRO.format("INNER")))
con.execute("DELETE FROM cobros WHERE venta = 1")
igual("control: aparece la que quedó sola", [(1, "Nerea"), (6, "Elvio")], filas(con, SIN_COBRO.format("LEFT")))
con.execute("INSERT INTO ventas VALUES (7, 807, 'Ulises', 1, 'pendiente')")  # sin PRAGMA, la clave foránea no frena nada
igual("venta sin cliente", [(7,)], filas(con, "SELECT v.id FROM ventas AS v LEFT JOIN clientes AS c ON c.nombre = v.cliente WHERE c.nombre IS NULL"))

con = base(SALINA)
unica = "CREATE UNIQUE INDEX r ON ventas ({})"
igual("la regla antes de limpiar", False, entra(con, unica.format("remito")))
con.execute("DELETE FROM ventas WHERE id = 5")
igual("la regla de más entra", True, entra(con, unica.format("cliente, bolsas")))
igual("y frena una compra normal", False, entra(con, unica.format("cliente, bolsas"), "INSERT INTO ventas VALUES (8, 806, 'Nerea', 10, 'pendiente')"))
con.execute(unica.format("remito"))
igual("804 otra vez", False, entra(con, "INSERT INTO ventas VALUES (8, 804, 'Bruno', 1, 'pendiente')"))
igual("806 a Nerea", True, entra(con, "INSERT INTO ventas VALUES (8, 806, 'Nerea', 10, 'pendiente')"))
igual("dos sin remito", True, entra(con, *(f"INSERT INTO ventas VALUES ({i}, NULL, 'Bruno', 1, 'pendiente')" for i in (8, 9))))

con = base("CREATE TABLE velas (pedido integer)")
con.executemany("INSERT INTO velas VALUES (?)", [(None,)] * 7 + [(1,), (2,)])
igual("NULL agrupado", [(None, 7)], filas(con, "SELECT pedido, COUNT(*) FROM velas GROUP BY pedido HAVING COUNT(*) > 1"))

con = base("CREATE TABLE reservas (id integer, estado text, dia text)")
con.executemany("INSERT INTO reservas VALUES (?, ?, ?)", [(1, "vencida", "2025-05-01"), (2, "vencida", "2026-05-01"),
    (3, "anulada", "2025-05-01"), (4, "anulada", "2026-05-01"), (5, "confirmada", "2025-05-01")])
con.execute("DELETE FROM reservas WHERE estado = 'vencida' OR estado = 'anulada' AND dia < '2026-01-01'")
igual("AND antes que OR", [(4,), (5,)], filas(con, "SELECT id FROM reservas ORDER BY id"))

con = base("CREATE TABLE t (a integer, b integer CHECK (b > 0)); INSERT INTO t VALUES (1, 1); BEGIN; UPDATE t SET a = 2")
try:
    con.execute("UPDATE t SET b = 0")
except sqlite3.IntegrityError:
    pass
con.execute("COMMIT")
igual("SQLite guarda la primera mitad", [(2, 1)], filas(con, "SELECT * FROM t"))
print("Lecturas y preguntas: las consultas dan lo que dice la clase.")
