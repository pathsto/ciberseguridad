ESQUEMA = """
CREATE TABLE prestamos (
    id INTEGER PRIMARY KEY,
    libro TEXT NOT NULL,
    socio TEXT NOT NULL,
    dias INTEGER NOT NULL,
    devuelto INTEGER NOT NULL DEFAULT 0
);
"""


def prestar(base, libro, socio, dias):
    if dias < 1 or dias > 21:
        raise ValueError("Entre 1 y 21 días.")
    base.execute("INSERT INTO prestamos (libro, socio, dias) VALUES (?, ?, ?)", (libro, socio, dias))
    base.commit()


def devolver(base, libro):
    base.execute("UPDATE prestamos SET devuelto = 1 WHERE libro = ?", (libro,))
    base.commit()


def prestados(base, socio):
    filas = base.execute("SELECT libro FROM prestamos WHERE socio = ? AND devuelto = 0 ORDER BY id", (socio,))
    return [fila[0] for fila in filas]
