"""La ropería de un teatro. Tiene fallas a propósito: usala solo en tu computadora."""
import sqlite3

RUTAS = {}


def ruta(metodo, camino):
    def anotar(funcion):
        RUTAS[metodo, camino] = funcion
        return funcion
    return anotar


def nueva():
    """Una base recién hecha, en memoria, con datos inventados."""
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.executescript("""
        CREATE TABLE cuentas (id INTEGER PRIMARY KEY, nombre TEXT, rol TEXT, telefono TEXT);
        CREATE TABLE prendas (id INTEGER PRIMARY KEY, nombre TEXT, sena INTEGER);
        CREATE TABLE prestamos (id INTEGER PRIMARY KEY, compania INTEGER, obra TEXT, prenda INTEGER,
                                dias INTEGER, sena INTEGER, medidas TEXT, estado TEXT);
        INSERT INTO cuentas VALUES
            (1, 'Telón de Barro', 'compania', '555-0101'), (2, 'La Otra Pata', 'compania', '555-0102'),
            (3, 'Costura', 'costurera', '555-0103'), (4, 'Encargo', 'encargada', '555-0104');
        INSERT INTO prendas VALUES (1, 'capa de terciopelo', 4000), (2, 'miriñaque', 6500), (3, 'casaca', 3000);
        INSERT INTO prestamos VALUES
            (1, 1, 'El molino sordo', 1, 10, 4000, 'Ruth: espalda 38, largo 120', 'afuera'),
            (2, 1, 'El molino sordo', 3, 10, 3000, 'Iván: pecho 104, manga 61', 'afuera'),
            (3, 2, 'Nadie riega el jardín', 2, 21, 6500, 'Olga: cintura 92, usa faja médica', 'afuera'),
            (4, 2, 'Nadie riega el jardín', 1, 21, 4000, 'Noé: espalda 44, hombro operado', 'devuelto');
    """)
    return con


def pedir(con, cuenta, metodo, camino, **datos):
    """Hace un pedido como la cuenta que ya entró. Devuelve el código y la respuesta."""
    quien = con.execute("SELECT * FROM cuentas WHERE id = ?", (cuenta,)).fetchone()
    if quien is None:
        return 401, "Primero hay que entrar"
    if (metodo, camino) not in RUTAS:
        return 404, "No existe"
    with con:
        return RUTAS[metodo, camino](con, quien, datos)


def filas(consulta):
    return [dict(fila) for fila in consulta]


@ruta("GET", "/prestamos")
def lista(con, quien, datos):
    if quien["rol"] == "compania":
        return 200, filas(con.execute("SELECT * FROM prestamos WHERE compania = ?", (quien["id"],)))
    return 200, filas(con.execute("SELECT * FROM prestamos"))


@ruta("GET", "/prestamo")
def uno(con, quien, datos):
    fila = con.execute("SELECT * FROM prestamos WHERE id = ?", (datos["id"],)).fetchone()
    return (200, dict(fila)) if fila else (404, "No existe")


@ruta("GET", "/buscar")
def buscar(con, quien, datos):
    texto = "%" + datos["texto"] + "%"
    if quien["rol"] == "compania":
        return 200, filas(con.execute(
            "SELECT * FROM prestamos WHERE compania = ? AND obra LIKE ? OR medidas LIKE ?",
            (quien["id"], texto, texto)))
    return 200, filas(con.execute("SELECT * FROM prestamos WHERE obra LIKE ? OR medidas LIKE ?", (texto, texto)))


@ruta("GET", "/planilla")
def planilla(con, quien, datos):
    compania = datos.get("compania", quien["id"])
    return 200, filas(con.execute("SELECT * FROM prestamos WHERE compania = ?", (compania,)))


@ruta("GET", "/resumen")
def resumen(con, quien, datos):
    afuera = con.execute("SELECT count(*) FROM prestamos WHERE estado = 'afuera'").fetchone()[0]
    return 200, {"afuera": afuera}


@ruta("POST", "/medidas")
def medidas(con, quien, datos):
    con.execute("UPDATE prestamos SET medidas = ? WHERE id = ?", (datos["medidas"], datos["id"]))
    return 200, "Medidas guardadas"


@ruta("POST", "/pedido")
def pedido(con, quien, datos):
    nuevo = con.execute(
        "INSERT INTO prestamos (compania, obra, prenda, dias, sena, medidas, estado) VALUES (?, ?, ?, ?, ?, '', 'afuera')",
        (quien["id"], datos["obra"], datos["prenda"], datos["dias"], datos["sena"]))
    return 200, {"id": nuevo.lastrowid}


@ruta("POST", "/devolucion")
def devolucion(con, quien, datos):
    # El botón solo se le muestra a la encargada.
    con.execute("UPDATE prestamos SET estado = 'devuelto' WHERE id = ?", (datos["id"],))
    return 200, "Devolución anotada"


@ruta("GET", "/telefonos")
def telefonos(con, quien, datos):
    return 200, filas(con.execute("SELECT nombre, telefono FROM cuentas"))


@ruta("POST", "/mi-cuenta")
def mi_cuenta(con, quien, datos):
    for campo, valor in datos.items():
        con.execute(f"UPDATE cuentas SET {campo} = ? WHERE id = ?", (valor, quien["id"]))
    return 200, "Cuenta guardada"
