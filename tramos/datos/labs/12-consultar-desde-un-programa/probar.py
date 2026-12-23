"""Mantenimiento: corre los programas publicados en la clase y prueba check.sh con ellos.

Las salidas que publican solucion-practica.md y las lecturas tienen que ser las de esta corrida.
"""
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

lab = Path(sys.argv[1])
clase = lab.parent.parent / "clases" / "12-consultar-desde-un-programa"
BLOQUE = re.compile(r"^```python\n(.*?)^```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    return (clase / f"{nombre}{sufijo}.md").read_text("utf-8")


def programas(sufijo):
    hallados = {}
    for cuerpo in BLOQUE.findall(leer("solucion-practica", sufijo)):
        nombre = re.match(r"# (\w+\.py)\n", cuerpo)
        if nombre:
            hallados[nombre[1]] = cuerpo
    return hallados


def funcion(archivo, nombre, sufijo=""):
    """El bloque publicado que define esa función."""
    return next(b for b in BLOQUE.findall(leer(archivo, sufijo)) if f"def {nombre}(" in b)


def completa(plantilla, texto):
    """¿El texto es la plantilla con los huecos llenos?"""
    patron = ".+?".join(re.escape(p) for p in plantilla.rstrip("\n").split("____"))
    return re.search(patron, texto, re.S)


def intentar(f):
    try:
        return f()
    except Exception as error:
        return f"{type(error).__name__}: {error}"


es = programas("")
assert set(es) == {"prestamos.py", "casos.py", "lectura.py"}, set(es)
assert programas(".en") == es, "los programas en inglés no son los mismos"
for archivo, nombre in (("lectura-2", "registrar_prestamo"), ("lectura-3", "abrir_solo_lectura"),
                        ("lectura-3", "equipos_ordenados"), ("practica", "usar_ducha"),
                        ("solucion-practica", "usar_ducha")):
    assert funcion(archivo, nombre) == funcion(archivo, nombre, ".en"), nombre

for nombre in ("prestamos.py", "casos.py"):
    # El import de Path se agrega recién en la parte 4.
    sin_path = es[nombre].replace("from pathlib import Path\n", "")
    assert completa((lab / "inicial" / nombre).read_text("utf-8"), sin_path), f"inicial/{nombre} no lleva a la solución"
hueco = funcion("lectura-2", "registrar_prestamo")
assert hueco.count("____") == 5 and completa(hueco, es["prestamos.py"]), "el ejercicio de la lectura 2 no lleva a la solución"

print(sys.version)
print("SQLite", sqlite3.sqlite_version, flush=True)

with tempfile.TemporaryDirectory() as tmp:
    dir_ = Path(tmp) / "datos12"
    shutil.copytree(lab / "inicial", dir_)
    for nombre, cuerpo in es.items():
        (dir_ / nombre).write_text(cuerpo, "utf-8")

    def correr(*args):
        r = subprocess.run([sys.executable, "-X", "utf8", *args], cwd=dir_, text=True, encoding="utf-8", timeout=60,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return r.stdout

    def mostrar(titulo, salida, *archivos):
        print(f"\n--- {titulo}\n{salida}", end="", flush=True)
        for archivo in archivos or ("solucion-practica",):
            for sufijo in ("", ".en"):
                if f"```text\n{salida}```" not in leer(archivo, sufijo):
                    problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")

    # Parte 2.
    correr("crear_base.py")
    inicial = correr("estado.py")
    print(inicial)
    mostrar("pegado, Luna", correr("pegado.py", "Luna"))
    lineas = correr("pegado.py", "D'Angelo").splitlines(True)
    mostrar("pegado, D'Angelo", lineas[0] + lineas[-1])
    mostrar("pegado, el error", lineas[-1], "lectura-1")
    mostrar("pegado, la consulta", lineas[0].removeprefix("consulta: "), "lectura-1")
    mostrar("pegado, vacío", correr("pegado.py", ""))
    programa = next(b for b in BLOQUE.findall(leer("lectura-1")) if b.startswith("import sqlite3"))
    mostrar("programa de la lectura 1", correr("-c", programa), "lectura-1")
    sin_coma = correr("-c", 'from prestamos import abrir\nabrir("agrupacion.db").execute('
                      '"SELECT * FROM socios WHERE apellido = ?", ("Luna"))')
    mostrar("sin la coma", sin_coma.splitlines(True)[-1])

    # Parte 3.
    mostrar("casos.py", correr("casos.py"))
    mostrar("estado después de casos.py", correr("estado.py"))
    correr("crear_base.py")
    intento = next(b for b in BLOQUE.findall(leer("lectura-2")) if b.startswith("try:"))
    preparar = "import sqlite3\nfrom prestamos import *\ncon = abrir('agrupacion.db')\n"
    mostrar("el try de la lectura 2", correr("-c", preparar + intento), "lectura-2")
    assert correr("estado.py") == inicial
    mostrar("a_medias.py", correr("a_medias.py"))
    mostrar("estado después de a_medias.py", correr("estado.py"))

    # Parte 4.
    correr("crear_base.py")
    mostrar("lectura.py", correr("lectura.py"))
    assert correr("estado.py") == inicial, "la parte 4 cambió la base"
    mostrar("columna.py", correr("columna.py"))

    # Lectura 3: equipos_ordenados.
    por_unidades = correr("-c", preparar + funcion("lectura-3", "equipos_ordenados")
                          + "print(equipos_ordenados(con, 'disponibles'))\n")
    assert por_unidades == "[('trípode', 0), ('binoculares', 1), ('telescopio', 2)]\n", por_unidades

    # Parte 6: las funciones publicadas, con los datos que da la consigna.
    camping = """import sqlite3
con = sqlite3.connect(":memory:")
con.executescript('''PRAGMA foreign_keys = ON;
CREATE TABLE visitantes (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL,
    fichas INTEGER NOT NULL CHECK (fichas >= 0)) STRICT;
CREATE TABLE duchas (id INTEGER PRIMARY KEY) STRICT;
CREATE TABLE usos (id INTEGER PRIMARY KEY, visitante_id INTEGER NOT NULL REFERENCES visitantes (id),
    ducha_id INTEGER NOT NULL REFERENCES duchas (id)) STRICT;
INSERT INTO visitantes VALUES (1, 'Iris', 3), (2, 'Teo', 0);
INSERT INTO duchas VALUES (1), (2);''')
""", """
for v, d in [(1, 1), (1, 9), (2, 1), (7, 1)]:
    try:
        usar_ducha(v, d)
        print(v, d, "-> anotado")
    except sqlite3.IntegrityError as error:
        print(v, d, "-> rechazado:", error)
print(con.execute("SELECT nombre, fichas FROM visitantes ORDER BY id").fetchall())
print(con.execute("SELECT visitante_id, ducha_id FROM usos ORDER BY id").fetchall())
"""
    original = funcion("practica", "usar_ducha")
    mostrar("camping", correr("-c", camping[0] + original + camping[1]))
    corregido = correr("-c", camping[0] + funcion("solucion-practica", "usar_ducha") + camping[1])
    assert corregido.splitlines()[-2:] == ["[('Iris', 2), ('Teo', 0)]", "[(1, 1)]"], corregido
    # Un with con alrededor de los otros dos no alcanza: el de adentro ya guarda.
    anidado = original.replace("    descontar(visitante_id)\n    anotar(", "    with con:\n        descontar(visitante_id)\n        anotar(")
    assert anidado != original
    assert "('Iris', 1)" in correr("-c", camping[0] + anidado + camping[1])

    # Afirmaciones de las lecturas, los chequeos y el error plantado.
    correr("crear_base.py")
    ruta = dir_ / "agrupacion.db"
    alta = "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (?, ?, ?)"
    ro = sqlite3.connect(ruta.resolve().as_uri() + "?mode=ro", uri=True)
    ro.execute("PRAGMA foreign_keys = ON")
    assert "readonly" in intentar(lambda: ro.execute(alta, (99, 1, "x"))), "el modo se revisa antes que la clave foránea"
    ro.rollback()
    ro.execute("ATTACH ? AS otra", (str(ruta),))
    print("\nATTACH desde solo lectura:", intentar(lambda: ro.execute(
        "INSERT INTO otra.prestamos (socio_id, equipo_id, nota) VALUES (1, 1, 'x')").rowcount), "fila")
    ro.commit()
    ro.close()
    # Con una conexión nueva por instrucción, lo que sumó ATTACH ya no está.
    ro = sqlite3.connect(ruta.resolve().as_uri() + "?mode=ro", uri=True)
    assert "no such table" in intentar(lambda: ro.execute(
        "INSERT INTO otra.prestamos (socio_id, equipo_id, nota) VALUES (1, 1, 'x')"))
    ro.close()
    con = sqlite3.connect(ruta)
    assert con.execute("SELECT count(*) FROM prestamos").fetchone() == (2,), "ATTACH no escribió: revisar la lectura 3"
    assert con.execute("PRAGMA foreign_keys").fetchone() == (0,), "las claves foráneas vienen activadas"
    assert con.execute(alta, (99, 1, "x")).rowcount == 1  # sin activarlas, entra
    con.rollback()
    uno = con.execute("UPDATE equipos SET disponibles = disponibles - 1 WHERE id = ?", (99,))
    assert uno.rowcount == 0
    assert con.execute("SELECT id FROM socios WHERE id IN (?)", ("1,2,3",)).fetchall() == []
    assert len(con.execute("SELECT id FROM socios WHERE id IN (?, ?, ?)", (1, 2, 3)).fetchall()) == 3
    assert con.execute("SELECT id FROM socios WHERE apellido = ?", ("luna",)).fetchall() == []
    assert con.execute("SELECT id FROM socios WHERE apellido = ?", ("L")).fetchall() == []
    assert "syntax error" in intentar(lambda: con.execute("SELECT * FROM ?", ("socios",)))
    con.rollback()

    def comprobante():
        with con:
            con.execute(alta, (1, 1, "x"))
            {}["falta"]
    assert intentar(comprobante).startswith("KeyError") and not con.in_transaction
    con.execute(alta, (1, 1, "pendiente"))
    assert con.execute("SELECT count(*) FROM prestamos").fetchone() == (3,)
    con.close()
    con = sqlite3.connect(ruta)
    assert con.execute("SELECT count(*) FROM prestamos").fetchone() == (2,), "cerrar sin COMMIT guardó"
    con.close()
    if sys.version_info >= (3, 12):
        con = sqlite3.connect(ruta, autocommit=False)
        con.execute("PRAGMA foreign_keys = ON")
        assert con.execute("PRAGMA foreign_keys").fetchone() == (0,)
        con.close()
    print("sin uri=True:", correr("-c", "import os, sqlite3\ncon = sqlite3.connect('file:x.db?mode=ro')\n"
                                 "print([n for n in os.listdir() if n.startswith('file')])").splitlines()[-1])

    # check.sh acepta la solución y rechaza versiones que no cumplen.
    def check(cuerpo):
        with tempfile.TemporaryDirectory() as otra:
            (Path(otra) / "prestamos.py").write_text(cuerpo, "utf-8")
            r = subprocess.run(["sh", str(lab / "check.sh"), otra], text=True, capture_output=True, timeout=60)
            return r.returncode, r.stdout + r.stderr

    buena = es["prestamos.py"]
    codigo, salida = check(buena)
    print("\n--- check.sh con la solución\n" + salida)
    assert codigo == 0 and "FALLA" not in salida

    cuerpo = re.search(r"def registrar_prestamo.*?(?=\n\n\n)", buena, re.S)[0]
    insertar, descontar = re.search(r"(        cursor = .*?)(        con\.execute.*?)    return", cuerpo, re.S).groups()

    def sangrar(texto):
        return "".join("    " + x for x in texto.splitlines(True))

    malas = {
        "apellido pegado": buena.replace("apellido = ? ORDER BY id\"", "apellido = '\" + apellido + \"' ORDER BY id\"").replace(
            "con.execute(consulta, (apellido,))", "con.execute(consulta)"),
        "búsqueda con LIKE": buena.replace("WHERE apellido = ?", "WHERE apellido LIKE '%' || ? || '%'"),
        "sin with": buena.replace("    with con:\n", "    if True:\n"),
        "dos transacciones": buena.replace(insertar + descontar, insertar + "    with con:\n" + descontar),
        "try adentro del with": buena.replace(insertar + descontar, "        try:\n" + sangrar(insertar + descontar)
                                              + "        except sqlite3.IntegrityError:\n            return None\n"),
        "sin claves foráneas": buena.replace("foreign_keys = ON", "foreign_keys = OFF"),
        "conexión común para el agente": buena.replace("?mode=ro", "?mode=rwc"),
        "función del agente con conexión común": buena.replace("con = abrir_solo_lectura(ruta)", "con = abrir(ruta)"),
        "función del agente con mode=rw": buena.replace(
            "con = abrir_solo_lectura(ruta)",
            "con = sqlite3.connect(Path(ruta).resolve().as_uri() + '?mode=rw', uri=True)"),
        "mínimo pegado": buena.replace("disponibles >= ? ORDER BY nombre\",\n        (minimo,))",
                                       "disponibles >= \" + str(minimo) + \" ORDER BY nombre\")"),
        "columna como parámetro": buena.replace("con.execute(CONSULTAS_SOCIOS[columna])", "con.execute("
                                                "'SELECT id, nombre, apellido FROM socios ORDER BY ?', (columna,))"),
        "columna sin revisar": buena.replace("    if columna not in CONSULTAS_SOCIOS:\n        raise ValueError(\"columna no permitida\")\n", "").replace(
            "CONSULTAS_SOCIOS[columna]", "'SELECT id, nombre, apellido FROM socios ORDER BY ' + columna"),
    }
    for motivo, mala in malas.items():
        assert mala != buena, motivo
        compile(mala, motivo, "exec")
        codigo, salida = check(mala)
        assert codigo != 0 and "FALLA" in salida, motivo
        print("check.sh rechaza:", motivo, "|", next(x for x in salida.splitlines() if x.startswith("FALLA")))
    # Escribir primero el UPDATE también vale.
    otro_orden = buena.replace(insertar + descontar, descontar + insertar)
    assert otro_orden != buena and check(otro_orden)[0] == 0, "rechaza el otro orden"
    # Validar el mínimo, abrir en solo lectura sin la función propia o importar connect también.
    abre = "con = abrir_solo_lectura(ruta)"
    direccion = "Path(ruta).resolve().as_uri() + '?mode=ro', uri=True)"
    for motivo, vale in {
        "mínimo validado": buena.replace(abre, "minimo = int(minimo)\n    " + abre),
        "solo lectura escrita ahí mismo": buena.replace(abre, "con = sqlite3.connect(" + direccion),
        "from sqlite3 import connect": buena.replace(abre, "from sqlite3 import connect\n    con = connect(" + direccion),
    }.items():
        assert vale != buena and check(vale)[0] == 0, "rechaza: " + motivo
        print("check.sh acepta:", motivo)

if problemas:
    sys.exit("\n".join(problemas))
print("Las salidas publicadas coinciden con esta corrida.")
