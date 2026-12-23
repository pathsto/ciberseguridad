"""Comprueba prestamos.py con bases propias, en una carpeta temporal.

Las líneas sueltas de prestamos.py, fuera de las funciones, también se ejecutan.
"""
import importlib.util
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # no deja __pycache__ en tu carpeta
ESQUEMA = """
CREATE TABLE socios (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL, apellido TEXT NOT NULL,
    correo TEXT NOT NULL) STRICT;
CREATE TABLE equipos (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL,
    disponibles INTEGER NOT NULL CHECK (disponibles >= 0)) STRICT;
CREATE TABLE prestamos (id INTEGER PRIMARY KEY, socio_id INTEGER NOT NULL REFERENCES socios (id),
    equipo_id INTEGER NOT NULL REFERENCES equipos (id), nota TEXT NOT NULL) STRICT;
INSERT INTO socios VALUES (11, 'Zoe', 'Ferro', 'z@example.org'), (12, 'Ana', 'N''Diaye', 'a@example.org'),
    (13, 'Luz', 'Ferro', 'l@example.org');
INSERT INTO equipos VALUES (21, 'filtro', 3), (22, 'ocular', 0), (23, 'cúpula', 1);
"""
ALTA = "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (11, 21, 'prueba')"
INICIAL = ([(21, 3), (22, 0), (23, 1)], [])
fallas = 0


def informar(bien, texto):
    global fallas
    fallas += not bien
    print("bien " if bien else "FALLA", texto, flush=True)


def intentar(funcion, *args):
    """Devuelve (resultado, None) o (None, excepción)."""
    try:
        return funcion(*args), None
    except Exception as error:
        return None, error


def contar(error):
    return f" [{type(error).__name__}: {error}]" if error else ""


def guardado(ruta):
    """Lo que ve otra conexión: solo lo que quedó guardado."""
    con = sqlite3.connect(ruta)
    equipos = con.execute("SELECT id, disponibles FROM equipos ORDER BY id").fetchall()
    prestamos = con.execute("SELECT socio_id, equipo_id, nota FROM prestamos ORDER BY id").fetchall()
    con.close()
    return equipos, prestamos


def conexiones_de(funcion, *args):
    """Corre la función y devuelve con qué argumentos abrió cada conexión."""
    abiertas = []
    original = sqlite3.connect

    def espia(*a, **k):
        abiertas.append((a, k))
        return original(*a, **k)

    sqlite3.connect = espia
    try:
        intentar(funcion, *args)
    finally:
        sqlite3.connect = original
    return abiertas


def puede_escribir(args, opciones):
    """Abre otra conexión igual e intenta un alta que después deshace."""
    con = sqlite3.connect(*args, **opciones)
    _, error = intentar(con.execute, ALTA)
    con.rollback()
    con.close()
    return "readonly" not in str(error)


def cargar(archivo):
    # Al importar corre lo que esté suelto en el archivo, desde la carpeta donde se llamó al verificador.
    especificacion = importlib.util.spec_from_file_location("prestamos", archivo)
    modulo = importlib.util.module_from_spec(especificacion)
    especificacion.loader.exec_module(modulo)
    return modulo


def comprobar(p, carpeta):
    numero = 0

    def nueva():
        nonlocal numero
        numero += 1
        # Un espacio y un # en la ruta: una dirección armada sin cuidado se rompe acá.
        ruta = carpeta / f"base #{numero}.db"
        con = sqlite3.connect(ruta)
        con.executescript(ESQUEMA)
        con.close()
        return ruta

    ruta = nueva()
    con = p.abrir(str(ruta))

    r, e = intentar(p.buscar_socio, con, "Ferro")
    informar(r == [(11, "Zoe", "Ferro"), (13, "Luz", "Ferro")], "buscar_socio trae a las dos personas con el mismo apellido" + contar(e))
    r, e = intentar(p.buscar_socio, con, "N'Diaye")
    informar(r == [(12, "Ana", "N'Diaye")], "buscar_socio encuentra un apellido con apóstrofo" + contar(e))
    r, e = intentar(p.buscar_socio, con, "")
    informar(r == [], "buscar_socio con un texto vacío devuelve una lista vacía" + contar(e))
    r, e = intentar(p.buscar_socio, con, "Nadie")
    informar(r == [], "buscar_socio con un apellido que no está devuelve una lista vacía" + contar(e))

    nota = "falta la tapa, dice 'frágil'"
    r, e = intentar(p.registrar_prestamo, con, 12, 21, nota)
    informar(guardado(ruta) == ([(21, 2), (22, 0), (23, 1)], [(12, 21, nota)]),
             "un préstamo válido queda guardado y descuenta uno" + contar(e))
    informar(r == 1, "registrar_prestamo devuelve el número del préstamo" + contar(e))
    con.close()

    casos = (
        ("un equipo sin unidades", (11, 22, "x")),
        ("un socio que no existe", (99, 21, "x")),
        ("un equipo que no existe", (11, 99, "x")),
    )
    for nombre, args in casos:
        ruta = nueva()
        con = p.abrir(str(ruta))
        _, e = intentar(p.registrar_prestamo, con, *args)
        informar(isinstance(e, sqlite3.IntegrityError), f"{nombre}: sale IntegrityError" + contar(e))
        informar(guardado(ruta) == INICIAL, f"{nombre}: no queda nada guardado")
        # Si algo quedó pendiente, el próximo préstamo válido lo guardaría junto con lo suyo.
        intentar(p.registrar_prestamo, con, 13, 23, "y")
        informar(guardado(ruta) == ([(21, 3), (22, 0), (23, 0)], [(13, 23, "y")]),
                 f"{nombre}: el préstamo válido que sigue se guarda solo")
        con.close()

    for nombre in ("abrir_solo_lectura", "equipos_disponibles", "socios_ordenados"):
        if not hasattr(p, nombre):
            informar(False, f"falta la función {nombre}")
    if hasattr(p, "abrir_solo_lectura"):
        ruta = nueva()
        # Control: la misma instrucción funciona con una conexión común.
        control = sqlite3.connect(ruta)
        control.execute(ALTA)
        control.rollback()
        control.close()
        con, e = intentar(p.abrir_solo_lectura, str(ruta))
        r = None
        if con:
            r, e = intentar(lambda: con.execute("SELECT count(*) FROM equipos").fetchone())
        informar(r == (3,), "abrir_solo_lectura deja leer" + contar(e))
        e = None
        if con:
            _, e = intentar(con.execute, ALTA)
            con.close()
        informar(isinstance(e, sqlite3.OperationalError) and "readonly" in str(e),
                 "abrir_solo_lectura no deja escribir" + contar(e))
        falta = carpeta / "no-existe.db"
        con, e = intentar(p.abrir_solo_lectura, str(falta))
        if con:
            con.close()
        informar(not falta.exists(), "abrir_solo_lectura no crea una base si la ruta está mal")
    if hasattr(p, "equipos_disponibles"):
        ruta = nueva()
        r, e = intentar(p.equipos_disponibles, str(ruta), 1)
        informar(r == [("cúpula", 1), ("filtro", 3)], "equipos_disponibles con mínimo 1" + contar(e))
        r, e = intentar(p.equipos_disponibles, str(ruta), 2)
        informar(r == [("filtro", 3)], "equipos_disponibles con mínimo 2" + contar(e))
        # Como valor no coincide con nada; pegado en la consulta, sería el nombre de la columna.
        r, e = intentar(p.equipos_disponibles, str(ruta), "disponibles")
        informar(r == [] or isinstance(e, (ValueError, TypeError)),
                 "equipos_disponibles recibe el mínimo como un valor" + contar(e))
        falta = carpeta / "tampoco-existe.db"
        intentar(p.equipos_disponibles, str(falta), 1)
        abiertas = conexiones_de(p.equipos_disponibles, str(ruta), 1)
        informar(not falta.exists() and not any(puede_escribir(a, k) for a, k in abiertas),
                 "equipos_disponibles abre la base en modo de solo lectura")
    if hasattr(p, "socios_ordenados"):
        con = p.abrir(str(nueva()))
        for columna, esperado in (("nombre", [12, 13, 11]), ("apellido", [11, 13, 12])):
            r, e = intentar(p.socios_ordenados, con, columna)
            informar(bool(r) and [f[0] for f in r] == esperado, f"socios_ordenados por {columna}" + contar(e))
        for columna in ("correo", "", "apellido, nombre"):
            r, e = intentar(p.socios_ordenados, con, columna)
            informar(isinstance(e, ValueError), f"socios_ordenados rechaza {columna!r} con ValueError" + contar(e))
        con.close()


def main():
    archivo = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve() / "prestamos.py"
    if not archivo.is_file():
        sys.exit(f"No encuentro {archivo}. Pasá la carpeta donde está tu prestamos.py.")
    print("Python", sys.version.split()[0], "| SQLite", sqlite3.sqlite_version)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        try:
            p = cargar(archivo)
            comprobar(p, Path(tmp).resolve())
        except Exception as error:
            informar(False, f"la prueba se cortó{contar(error)}")
    if fallas:
        sys.exit(f"Faltan {fallas}. Mirá los renglones que dicen FALLA.")
    print("Todo bien.")


main()
