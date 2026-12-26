"""Para quien mantiene la clase: resuelve la práctica. No lo abras antes de terminar.

Corre el código que publican los textos de clases/15-cambiar-la-base, sin copiarlo
acá, y compara las salidas publicadas con las de esta corrida.
Uso: mantenimiento.py <orden> [argumentos]. Lo llama probar.sh. Solo «salidas» necesita Flask.
"""
import json
import os
import platform
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CLASE = AQUI.parents[1] / "clases/15-cambiar-la-base"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
CUENTAS = {"1": "300", "2": "no", "3": "0", "4": "300", "5": "normal", "6": "0", "7": "5", "8": "2"}


def falla(texto):
    sys.exit(f"FALLA: {texto}")


def exigir(condicion, texto):
    if not condicion:
        falla(texto)
    print("bien", texto)


def bloques(archivo, lenguaje):
    texto = (CLASE / archivo).read_text(encoding="utf-8")
    encontrados = re.findall(rf"^( *)```{lenguaje}\n(.*?)^ *```", texto, re.S | re.M)
    return [re.sub(rf"^{margen}", "", bloque, flags=re.M) for margen, bloque in encontrados]


def resolver(carpeta, archivo="solucion-practica.md"):
    """Pone en `carpeta` la solución publicada."""
    (carpeta / "migrar.py").write_text(bloques(archivo, "python")[0], encoding="utf-8")
    cuentas = carpeta / "cuentas.txt"
    renglones = [f"{linea.split('|')[0]}| {CUENTAS[linea.split()[0]]} | {CUENTAS[linea.split()[0]]}"
                 if linea.split()[0] in CUENTAS else linea for linea in cuentas.read_text(encoding="utf-8").splitlines()]
    cuentas.write_text("\n".join(renglones) + "\n", encoding="utf-8")


def correr(carpeta, *argumentos):
    return subprocess.run([sys.executable, "-B", *map(str, argumentos)], cwd=carpeta, text=True, encoding="utf-8",
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          env={**os.environ, "TRABAJO": str(carpeta), "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"})


def pedir(ruta, *ordenes):
    """Corre SQL y devuelve lo que contestó la última instrucción, o el error."""
    con = sqlite3.connect(ruta, isolation_level=None)
    try:
        for orden in ordenes:
            filas = con.execute(*(orden if isinstance(orden, tuple) else (orden,))).fetchall()
        return filas
    except sqlite3.Error as error:
        return str(error)
    finally:
        con.close()


def columnas(ruta, tabla):
    return [fila[1] for fila in pedir(ruta, f"PRAGMA table_info({tabla})")]


# --- Versiones válidas e inválidas para el revisor

migrar, cuentas = "migrar.py", "cuentas.txt"
ALTER = '''            con.execute(
                "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL DEFAULT 'normal'"
                " CHECK (prioridad IN ('alta', 'normal', 'baja'))"
            )
'''
NUMERO = '            con.execute(f"PRAGMA user_version = {NUEVA}")\n'
BEGIN = '        con.execute("BEGIN")\n'
COMMIT = '            con.execute("COMMIT")\n'
COPIA = '        print("Copia:", copiar(con, ruta))\n'
ERROR = '        except Exception:\n            con.execute("ROLLBACK")\n            raise\n'
MOMENTO = '    momento = datetime.now().strftime("%Y%m%d-%H%M%S")\n'
NOMBRE = 'with_name(f"antes-de-1-{momento}.db")'
VACUUM = '    con.execute("VACUUM INTO ?", (str(destino),))\n'
MIRAR = ('        if leer_version(con) >= NUEVA:\n'
         '            print("Nada que hacer: la base ya está en la versión", leer_version(con))\n            return\n')
CHECK = " CHECK (prioridad IN ('alta', 'normal', 'baja'))"
REARMAR = '''            sql = con.execute("SELECT sql FROM sqlite_master WHERE name = 'arreglos'").fetchone()[0]
            sql = sql.replace("CREATE TABLE arreglos", "CREATE TABLE nueva").replace(
                "clave_operacion TEXT,", "clave_operacion TEXT, prioridad TEXT NOT NULL DEFAULT 'normal'"
                " CHECK (prioridad IN ('alta', 'normal', 'baja')),")
            con.execute(sql)
            con.execute("INSERT INTO nueva SELECT *, 'normal' FROM arreglos")
            con.execute("DROP TABLE arreglos")
            con.execute("ALTER TABLE nueva RENAME TO arreglos")
'''
SIN_REGLAS = '''            con.execute("CREATE TABLE nueva AS SELECT *, 'normal' AS prioridad FROM arreglos")
            con.execute("DROP TABLE arreglos")
            con.execute("ALTER TABLE nueva RENAME TO arreglos")
'''

VALIDAS = {
    "el número antes que la columna": [(migrar, NUMERO, ""), (migrar, ALTER, NUMERO + ALTER)],
    "copias numeradas": [(migrar, MOMENTO, '    momento = 1\n    while Path(ruta).with_name(f"antes-de-1-{momento}.db").exists():\n        momento += 1\n')],
    "copias en una carpeta": [(migrar, NOMBRE, 'with_name("copias") / f"{momento}.db"'),
                              (migrar, VACUUM, "    destino.parent.mkdir(exist_ok=True)\n" + VACUUM)],
    "BEGIN IMMEDIATE": [(migrar, '"BEGIN"', '"BEGIN IMMEDIATE"')],
    "modo de siempre, con BEGIN": [(migrar, ", isolation_level=None", "")],
    "with, con BEGIN": [(migrar, ", isolation_level=None", ""),
                        (migrar, BEGIN + "        try:\n", "        with con:\n            con.execute('BEGIN')\n"),
                        (migrar, COMMIT + ERROR, "")],
    "sin except: cerrar deshace": [(migrar, ERROR, "        finally:\n            pass\n")],
    "executescript con su propio BEGIN": [
        (migrar, BEGIN, ""), (migrar, ALTER + NUMERO + COMMIT,
         '            con.executescript("BEGIN; ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL DEFAULT \'normal\''
         ' CHECK (prioridad IN (\'alta\', \'normal\', \'baja\')); PRAGMA user_version = 1; COMMIT;")\n')],
    "la tabla rehecha, con sus reglas": [(migrar, ALTER, REARMAR)],
    "mira si es distinta de 0": [(migrar, ">= NUEVA:", "!= 0:")],
    "la API de copias de Python": [(migrar, VACUUM, "    otra = sqlite3.connect(destino)\n    con.backup(otra)\n    otra.close()\n")],
    "avisa y sale con error": [(migrar, "            raise\n", '            sys.exit("No se pudo migrar.")\n')],
    "previsión equivocada": [(cuentas, "| 0 | 0", "| 1 | 0")],
    "tabla escrita de otra manera": [(cuentas, "| no | no", "|Sí|  «No» |"), (cuentas, "| normal | normal", "|NULL| `normal`")],
}
INVALIDAS = {
    "sin transacción": [(migrar, BEGIN, ""), (migrar, COMMIT, ""), (migrar, '            con.execute("ROLLBACK")\n', "")],
    "with, sin BEGIN": [(migrar, ", isolation_level=None", ""), (migrar, BEGIN + "        try:\n", "        with con:\n"), (migrar, COMMIT + ERROR, "")],
    "COMMIT entre los dos cambios": [(migrar, NUMERO, '            con.execute("COMMIT")\n            con.execute("BEGIN")\n' + NUMERO)],
    "nombre de copia fijo": [(migrar, NOMBRE, 'with_name("antes-de-1.db")')],
    "copia con la fecha sola": [(migrar, "%Y%m%d-%H%M%S", "%Y%m%d")],
    "pisa la copia anterior": [(migrar, NOMBRE, 'with_name("antes-de-1.db")'), (migrar, VACUUM, "    destino.unlink(missing_ok=True)\n" + VACUUM)],
    "sin copia": [(migrar, COPIA, "")],
    "la copia después de migrar": [(migrar, COPIA, ""), (migrar, '        print("Migrada', COPIA + '        print("Migrada')],
    "copia antes de mirar el número": [(migrar, COPIA, ""), (migrar, MIRAR, COPIA + MIRAR)],
    "no mira el número": [(migrar, MIRAR, "")],
    "no sube el número": [(migrar, NUMERO, "")],
    "sube otro número": [(migrar, "NUEVA = 1", "NUEVA = 2")],
    "sin NOT NULL": [(migrar, "TEXT NOT NULL DEFAULT", "TEXT DEFAULT")],
    "sin valor por defecto": [(migrar, "NOT NULL DEFAULT 'normal'", "")],
    "NOT NULL sin valor por defecto": [(migrar, " DEFAULT 'normal'", "")],
    "otro valor por defecto": [(migrar, "DEFAULT 'normal'", "DEFAULT 'baja'")],
    "sin CHECK": [(migrar, CHECK, "")],
    "un CHECK de más": [(migrar, "('alta', 'normal', 'baja')", "('alta', 'normal', 'baja', 'urgente')")],
    "otro nombre de columna": [(migrar, "COLUMN prioridad", "COLUMN urgencia"), (migrar, "CHECK (prioridad", "CHECK (urgencia")],
    "la tabla rehecha, sin sus reglas": [(migrar, ALTER, SIN_REGLAS)],
    "borra los cerrados": [(migrar, NUMERO, '            con.execute("DELETE FROM arreglos WHERE estado = \'cerrado\'")\n' + NUMERO)],
    "vacía las sesiones": [(migrar, NUMERO, '            con.execute("DELETE FROM sesiones")\n' + NUMERO)],
    "calla el error": [(migrar, "            raise\n", '            print("Hubo un problema.")\n')],
    "si falla, sube el número igual": [(migrar, '            con.execute("ROLLBACK")\n            raise\n', "    " * 3 + NUMERO.strip() + "\n" + COMMIT)],
    "error de sintaxis": [(migrar, "def migrar(ruta):", "def migrar(ruta)")],
    "observado que no llegó": [(cuentas, "| no | no", "| no | sí")],
    "previsto vacío": [(cuentas, "| 5 | 5", "| | 5")],
    "falta una cuenta": [(cuentas, "| 2 | 2", "| | ")],
}


def probar_variante(nombre, cambios, sale):
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "trabajo"
        shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "*.db*"))
        for archivo, antes, despues in cambios:
            ruta = carpeta / archivo
            texto = ruta.read_text(encoding="utf-8")
            if antes not in texto:
                return None, f"«{nombre}» no cambia nada en {archivo}: {antes!r}"
            ruta.write_text(texto.replace(antes, despues, 1), encoding="utf-8")
        salida = correr(carpeta, AQUI / "laboratorio.py", "revisar")
        if list(carpeta.rglob("*.db*")):
            return None, f"«{nombre}»: la revisión dejó una base en trabajo/"
    if salida.returncode != sale or "Traceback" in salida.stdout:
        return None, f"«{nombre}»: salió con {salida.returncode}\n{salida.stdout}"
    motivo = [renglon for renglon in salida.stdout.splitlines() if renglon.startswith("falta")]
    return " | ".join(["rechaza" if sale else "acepta ", nombre, *motivo[:1]]), None


def variantes():
    todas = [(*caso, 0) for caso in VALIDAS.items()] + [(*caso, 1) for caso in INVALIDAS.items()]
    with ThreadPoolExecutor(os.cpu_count() or 2) as varias:
        resultados = list(varias.map(lambda caso: probar_variante(*caso), todas))
    for linea, _ in resultados:
        if linea:
            print(linea)
    problemas = [problema for _, problema in resultados if problema]
    if problemas:
        falla("\n".join(problemas))
    print(f"{len(VALIDAS)} válidas y {len(INVALIDAS)} inválidas")


# --- La práctica, paso a paso

def parejo(texto):
    """Sin espacios al final y con la hora de la copia tapada: cambia en cada corrida."""
    texto = "\n".join(renglon.rstrip() for renglon in texto.strip().splitlines())
    return re.sub(r"\d{8}-\d{6}", "AAAAMMDD-HHMMSS", texto)


def contrastar(archivo, salidas):
    publicado = parejo((CLASE / archivo).read_text(encoding="utf-8"))
    mal = False
    for nombre, salida in salidas.items():
        print(f"--- {nombre}\n{salida.strip()}")
        if parejo(salida) not in publicado:
            mal = True
            print(f"^^^ NO COINCIDE con {archivo}")
    if mal:
        falla("hay salidas publicadas que no son las de esta corrida")


def salidas(final, con_flask="si"):
    """El recorrido de la práctica, con los comandos publicados. `final` es .md o .en.md."""
    practica = "practica" + final
    comandos = [re.sub(r"^python3? ", "", linea) for bloque in bloques(practica, "sh") for linea in bloque.splitlines()]
    consultas = [linea for linea in comandos if linea.startswith("consultar.py")]
    exigir(len(consultas) == 7, "la práctica publica siete consultas")

    def consulta(numero, carpeta, copia=""):
        partes = re.findall(r'"([^"]*)"|(\S+)', consultas[numero])
        return correr(carpeta, *[(a or b).replace(re.search(r"\S+-(?:COPIA|COPY)\.db|$", b)[0] or "\0", copia) for a, b in partes]).stdout

    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "trabajo"
        shutil.copytree(TRABAJO, carpeta, ignore=shutil.ignore_patterns(".venv", "*.db*"))
        resuelta = (carpeta / "migrar.py").read_text(encoding="utf-8")
        fija = resuelta.replace(MOMENTO, "").replace(NOMBRE, 'with_name("antes-de-1.db")')
        (carpeta / "migrar.py").write_text(fija, encoding="utf-8")
        todo = {"crear": correr(carpeta, "crear.py", "arreglos.db").stdout, "mirar": consulta(0, carpeta)}
        for numero, nombre in ((1, "nullable"), (2, "not null"), (3, "not null, vacía")):
            todo[nombre] = consulta(numero, carpeta)
        agregar = "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL DEFAULT 'normal'"
        exigir(agregar in resuelta and CHECK in resuelta, "la solución publica esa instrucción")
        urgente = re.search(r"`(UPDATE [^`]*)`", (CLASE / ("solucion-practica" + final)).read_text(encoding="utf-8"))[1]
        con_regla, sin_regla = (correr(carpeta, "consultar.py", "arreglos.db", orden, urgente) for orden in (agregar + CHECK, agregar))
        exigir(con_regla.returncode != 0 and "CHECK constraint failed" in con_regla.stdout, "con el CHECK, la base rechaza 'urgente'")
        exigir(sin_regla.returncode == 0, "sin el CHECK, lo acepta")
        corte = correr(carpeta, "cortar.py", "arreglos.db")
        exigir(corte.returncode == 9, "el corte mata el proceso")
        todo["corte"], todo["después del corte"] = corte.stdout, consulta(4, carpeta)
        frenada = correr(carpeta, "migrar.py", "arreglos.db")
        exigir(frenada.returncode != 0 and consulta(4, carpeta) == todo["después del corte"], "con el mismo nombre se frena y la base sigue igual")
        todo["frenada"] = frenada.stdout.strip().splitlines()[-1]
        (carpeta / "migrar.py").write_text(resuelta, encoding="utf-8")
        todo["migrada"] = correr(carpeta, "migrar.py", "arreglos.db").stdout
        todo["después de migrar"] = consulta(5, carpeta)
        antes = sorted(r.name for r in carpeta.glob("*.db"))
        todo["otra vez"] = correr(carpeta, "migrar.py", "arreglos.db").stdout
        exigir(len(antes) == 3 and antes == sorted(r.name for r in carpeta.glob("*.db")), "hay tres .db, antes y después de repetirla")
        if con_flask == "si":
            codigos = correr(carpeta, "probar_codigo.py", "antes-de-1.db", "arreglos.db")
            exigir(codigos.returncode == 0, "probar_codigo.py termina bien")
            todo["códigos"] = codigos.stdout
        todo["después"] = correr(carpeta, "despues.py", "arreglos.db").stdout
        exigir(correr(carpeta, "despues.py", "arreglos.db").returncode != 0, "despues.py no se repite")
        copia = [nombre for nombre in antes if nombre.startswith("antes-de-1-")][0]
        todo["no están en la copia"] = consulta(6, carpeta, copia)
        segunda = [linea for bloque in bloques("solucion-practica" + final, "sh") for linea in bloque.splitlines()][0]
        consultas.append(re.sub(r"^python3 ", "", segunda))
        cambiados = consulta(7, carpeta, copia)
        exigir(re.findall(r"^(\d+) \|", cambiados, re.M) == ["4", "7"], "dos cambiaron de estado: el 4 y el 7")
        prioridades = correr(carpeta, "consultar.py", "arreglos.db", "SELECT id FROM arreglos WHERE id <= 300 AND prioridad <> 'normal'").stdout
        exigir(prioridades.split("\n")[2:-1] == ["3", "8", "11"], "tres viejos tienen prioridad alta")
        shutil.copy(carpeta / copia, carpeta / "vuelta.db")
        vuelta = correr(carpeta, "consultar.py", "vuelta.db", "PRAGMA integrity_check", "PRAGMA user_version", "SELECT count(*) FROM arreglos").stdout
        exigir(vuelta.split("\n")[2::3] == ["ok", "0", "300"], "la vuelta: ok, versión 0 y 300 filas")
        # La prueba mínima del error plantado.
        sin_numero = correr(carpeta, "consultar.py", "antes-de-1.db", "ALTER TABLE arreglos ADD COLUMN prioridad TEXT", "PRAGMA user_version").stdout
        exigir(sin_numero.strip().endswith("\n0"), "agregar la columna no sube user_version")
    contrastar(practica, todo)
    versiones = f"Python {platform.python_version()}, Flask 3.1.3 y SQLite {sqlite3.sqlite_version}"
    contrastar("solucion-practica" + final, {"versiones": versiones if final == ".md" else versiones.replace(" y ", " and "),
                                             "otro estado": "".join(f"  {r}\n" for r in cambiados.splitlines()[1:]).strip()})


# --- Lo que afirman los textos

def lecturas():
    """Los sobres: la tabla de formas, la de cortes, el código con `with`, el programa con huecos y los cruces."""
    crear = ["CREATE TABLE sobres (id INTEGER PRIMARY KEY, especie TEXT NOT NULL, cantidad INTEGER NOT NULL)",
             "INSERT INTO sobres (especie, cantidad) VALUES ('Albahaca', 40), ('Zapallo', 12), ('Acelga', 75)"]
    alter = "ALTER TABLE sobres ADD COLUMN origen TEXT"
    cargar = "INSERT INTO sobres (especie, cantidad) VALUES ('Ruda', 5)"
    todas = "SELECT DISTINCT origen FROM sobres"
    no_nula = "Cannot add a NOT NULL column with default value NULL"
    for final in (".md", ".en.md"):
        dato = "sin dato"
        with tempfile.TemporaryDirectory() as tmp:
            def nueva(nombre, *mas):
                ruta = Path(tmp) / nombre
                exigir(pedir(ruta, *crear, *mas) == [], f"{nombre}: {len(mas)} instrucciones más")
                return ruta
            r = nueva("sola.db", bloques("lectura-1" + final, "sql")[0], cargar)
            exigir(pedir(r, todas) == [(None,)] and columnas(r, "sobres")[-1] == "origen", "sin DEFAULT, NULL; y va al final")
            r = nueva("defecto.db", f"{alter} NOT NULL DEFAULT '{dato}'", cargar)
            exigir(pedir(r, todas) == [(dato,)], "con DEFAULT, las viejas y la que no la nombra")
            exigir("NOT NULL constraint failed" in pedir(r, "UPDATE sobres SET origen = NULL"), "y rechaza NULL")
            exigir(pedir(r, "INSERT INTO sobres VALUES (NULL, 'Menta', 3)") == "table sobres has 4 columns but 3 values were supplied", "la carga sin nombres falla")
            exigir(len(pedir(r, bloques("lectura-3" + final, "sql")[0].split(";")[0])) == 4, "el SELECT viejo anda con la base nueva")
            r = nueva("nula.db")
            exigir(pedir(r, alter + " NOT NULL") == no_nula and len(columnas(r, "sobres")) == 3, "NOT NULL sin valor por defecto: falla y no cambia")
            exigir(pedir(r, "DELETE FROM sobres", alter + " NOT NULL") == [], "la misma instrucción pasa con la tabla vacía")
            r = nueva("numero.db")
            leer, cambiar = bloques("lectura-1" + final, "sql")[1].strip().splitlines()
            exigir(pedir(r, leer) == [(0,)] and pedir(r, cambiar, leer) == [(1,)] and len(columnas(r, "sobres")) == 3, "user_version: 0, 1 y la columna no está")
            exigir(pedir(r, "SELECT origen FROM sobres") == "no such column: origen", "el código nuevo con la base vieja")
            exigir(pedir(r, alter + " UNIQUE") == "Cannot add a UNIQUE column", "UNIQUE no se agrega")
            exigir(pedir(r, "ALTER TABLE sobres ADD COLUMN visto TEXT DEFAULT CURRENT_TIMESTAMP") == "Cannot add a column with non-constant default",
                   "CURRENT_TIMESTAMP no se agrega con filas")
            exigir(pedir(r, "PRAGMA user_version = ?") == 'near "?": syntax error', "el número no va con ?")
            # Los cortes: el proceso muere después de cada paso.
            pasos = [f"{alter} NOT NULL DEFAULT '{dato}'", "PRAGMA user_version = 1"]
            for transaccion, esperado in ((False, [(False, 0), (True, 0), (True, 1)]), (True, [(False, 0), (False, 0), (False, 0), (True, 1)])):
                hechas = ["BEGIN", *pasos, "COMMIT"] if transaccion else pasos
                vistos = []
                for cuantas in range(1 if transaccion else 0, len(hechas) + 1):
                    r = nueva(f"corte-{transaccion}-{cuantas}.db")
                    subprocess.run([sys.executable, "-c", "import os, sqlite3, sys\ncon = sqlite3.connect(sys.argv[1], isolation_level=None)\n"
                                    "for orden in sys.argv[2:]: con.execute(orden)\nos._exit(9)", str(r), *hechas[:cuantas]])
                    vistos.append(("origen" in columnas(r, "sobres"), pedir(r, "PRAGMA user_version")[0][0]))
                exigir(vistos == esperado, f"los cortes, con transacción = {transaccion}: {vistos}")
            exigir(pedir(Path(tmp) / "corte-False-1.db", pasos[0]) == "duplicate column name: origen", "reintentar a medias falla")
            # `with` sin BEGIN, tal como se publica, frenado por un error y por un corte.
            codigo = bloques("lectura-2" + final, "python")[0]
            for nombre, freno in (("error", "    raise SystemExit\n"), ("corte", "    import os; os._exit(9)\n")):
                r = nueva(f"with-{nombre}.db")
                lineas = codigo.replace('"semillas.db"', repr(str(r))).splitlines(True)
                exigir(len(lineas) == 4, "el ejemplo tiene cuatro líneas")
                subprocess.run([sys.executable, "-c", "import sqlite3\n" + "".join(lineas[:3]) + freno])
                exigir("origen" in columnas(r, "sobres") and pedir(r, "PRAGMA user_version") == [(0,)], f"with sin BEGIN, {nombre}: queda la columna y no el número")
            # executescript confirma lo pendiente.
            r = nueva("script.db")
            con = sqlite3.connect(r, isolation_level=None)
            con.execute("BEGIN")
            con.execute(pasos[0])
            con.executescript("SELECT 1;")
            con.close()
            exigir("origen" in columnas(r, "sobres"), "executescript confirma lo pendiente")
            # El programa con huecos, completo.
            programa = bloques("lectura-2" + final, "python")[1]
            for hueco in ("1", "BEGIN", "ROLLBACK"):
                programa = programa.replace("…", hueco, 1)
            nombres = iter(str(Path(tmp) / f"copia-{final}-{n}.db") for n in range(9))
            espacio = {"sqlite3": sqlite3, "nombre_nuevo": lambda ruta: next(nombres)}
            exec(programa, espacio)
            r = nueva("programa.db")
            espacio["migrar"](str(r)), espacio["migrar"](str(r))
            exigir((pedir(r, todas), pedir(r, "PRAGMA user_version")) == ([(dato,)], [(1,)]), "el programa con huecos migra")
            exigir(next(nombres).endswith("-1.db"), "y la segunda vez no copia")
            # VACUUM INTO.
            copia = str(Path(tmp) / "otra.db")
            exigir(pedir(r, "BEGIN", ("VACUUM INTO ?", (copia,))) == "cannot VACUUM from within a transaction", "VACUUM no corre en una transacción")
            exigir(pedir(r, ("VACUUM INTO ?", (copia,)), ("VACUUM INTO ?", (copia,))) == "output file already exists", "ni escribe sobre un archivo con datos")
            exigir(pedir(copia, "PRAGMA user_version") == [(1,)], "la copia conserva user_version")
        for texto in ("sin dato", "duplicate column name: origen", no_nula, "table sobres has 4 columns but 3 values were supplied"):
            exigir(any(texto in (CLASE / f"lectura-{n}{final}").read_text(encoding="utf-8") for n in (1, 2, 3)), f"se publica «{texto}»")


def caso():
    """La encuadernación, como está y corregida, en los dos idiomas."""
    for final in (".md", ".en.md"):
        esquema = [b for b in bloques("practica" + final, "sql") if "trabajos" in b][0]
        dada, vieja = [b for b in bloques("practica" + final, "python") if "trabajos" in b]
        corregida, insert = [b for b in bloques("solucion-practica" + final, "python") if "trabajos" in b]
        con_begin = dada.replace("    with con:\n", '    with con:\n        con.execute("BEGIN")\n')
        for nombre, codigo, bien in (("dada", dada, False), ("corregida", corregida, True), ("with y BEGIN", con_begin, True)):
            with tempfile.TemporaryDirectory() as tmp:
                ruta = Path(tmp) / "taller.db"
                pedir(ruta, esquema, "PRAGMA user_version = 3", "WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 120)"
                      " INSERT INTO trabajos SELECT i, 'T' || i, 100, '2027-05-01' FROM n")
                programa = "import os, sqlite3, sys\nfrom datetime import datetime\nfrom pathlib import Path\n" + codigo + "\nmigrar(sys.argv[1])\n"
                numero = re.search(r"^ *con\.execute\(\"PRAGMA user_version = 4\"\)$", programa, re.M)[0]
                margen = re.match(" *", numero)[0]
                subprocess.run([sys.executable, "-c", programa.replace(numero, f"{margen}os._exit(9)"), str(ruta)])
                quedo = ("tapa" in columnas(ruta, "trabajos"), pedir(ruta, "PRAGMA user_version")[0][0])
                exigir(quedo == (not bien, 3), f"{nombre}: después del corte, {quedo}")
                time.sleep(1.1)
                otra = subprocess.run([sys.executable, "-c", programa, str(ruta)], stderr=subprocess.PIPE, text=True)
                exigir((otra.returncode == 0) is bien and (bien or "duplicate column name: tapa" in otra.stderr), f"{nombre}: el reintento")
                if not bien:
                    pedir(ruta, "PRAGMA user_version = 4")
                copias = len(list(Path(tmp).glob("antes-*.db")))
                time.sleep(1.1)
                subprocess.run([sys.executable, "-c", programa, str(ruta)], check=True)
                exigir(copias == 2 == len(list(Path(tmp).glob("antes-*.db"))), "correrla otra vez no deja otra copia")
                exigir(pedir(ruta, "SELECT count(*), count(tapa), count(DISTINCT tapa) FROM trabajos") == [(120, 120, 1)], "las 120 con el valor por defecto")
                con = sqlite3.connect(ruta)
                valores = {"con": con, "titulo": "Atlas", "paginas": 90, "entregar_el": "2027-06-01"}
                mostrar, cargar = vieja.strip().splitlines()
                exec(mostrar, valores)
                try:
                    exec(cargar, valores)
                    falla("el INSERT viejo entró")
                except sqlite3.OperationalError as error:
                    exigir(str(error) == "table trabajos has 5 columns but 4 values were supplied", str(error))
                exec(insert, valores)
                con.close()
                sin_migrar = Path(tmp) / "vieja.db"
                pedir(sin_migrar, esquema)
                con = valores["con"] = sqlite3.connect(sin_migrar)
                exec(insert, valores)
                con.close()
                print("bien el INSERT corregido anda con las dos bases")


def preguntas():
    """Lo que afirman los chequeos y la autoevaluación."""
    with tempfile.TemporaryDirectory() as tmp:
        museo = Path(tmp) / "museo.db"
        pedir(museo, "CREATE TABLE piezas (id INTEGER PRIMARY KEY, nombre TEXT, anio INTEGER)", "ALTER TABLE piezas ADD COLUMN sala TEXT NOT NULL DEFAULT 'deposito'")
        exigir(pedir(museo, "INSERT INTO piezas (nombre, anio) VALUES ('Mate', 1950)", "SELECT * FROM piezas") == [(1, "Mate", 1950, "deposito")],
               "el museo: carga sin nombrar la sala, y los tres primeros valores siguen en su lugar")
        for archivo in ("autoevaluacion.json", "autoevaluacion.en.json"):
            datos = json.loads((CLASE / archivo).read_text(encoding="utf-8"))["preguntas"]
            abierta = datos["final-5"] if archivo.endswith(".en.json") else datos[-1]
            codigo = re.search(r"```python\n(.*?)```", abierta["enunciado"], re.S)[1]
            for corte in (False, True):
                ruta = Path(tmp) / f"cancha-{corte}-{archivo}.db"
                pedir(ruta, "CREATE TABLE reservas (id INTEGER PRIMARY KEY, persona TEXT, dia TEXT)", "PRAGMA user_version = 1",
                      "INSERT INTO reservas (persona, dia) VALUES ('Ana', 'lunes')")
                roto = codigo.replace('    con.execute("PRAGMA user_version = 2")', "    os._exit(9)") if corte else codigo
                programa = "import os, sqlite3, sys\n" + roto + "\nmigrar(sys.argv[1])\n" + ("" if corte else "migrar(sys.argv[1])\n")
                salida = subprocess.run([sys.executable, "-c", programa, str(ruta)]).returncode
                quedo = (salida, "pagada" in columnas(ruta, "reservas"), pedir(ruta, "PRAGMA user_version")[0][0])
                exigir(quedo == ((9, False, 1) if corte else (0, True, 2)), f"la cancha, corte = {corte}: {quedo}")
            # En una base que ya pasó por la migración 3: con el PRAGMA fuera del if, repetirla baja el número; adentro, no.
            fuera = '    con.execute("PRAGMA user_version = 2")'
            exigir(codigo.count(fuera) == 1, "la cancha publica el PRAGMA fuera del if")
            for version, texto in ((2, codigo), (3, codigo.replace(fuera, "    " + fuera))):
                ruta = Path(tmp) / f"cancha-3-{version}-{archivo}.db"
                pedir(ruta, "CREATE TABLE reservas (id INTEGER PRIMARY KEY, pagada TEXT, cancha TEXT)", "PRAGMA user_version = 3")
                subprocess.run([sys.executable, "-c", "import sqlite3, sys\n" + texto + "\nmigrar(sys.argv[1])\n", str(ruta)], check=True)
                exigir(pedir(ruta, "PRAGMA user_version") == [(version,)], f"la cancha, repetida en la versión 3: queda en {version}")


if __name__ == "__main__":
    orden, *resto = sys.argv[1:]
    if orden == "resolver":
        resolver(TRABAJO, *resto)
    else:
        {"variantes": variantes, "salidas": salidas, "lecturas": lecturas, "caso": caso, "preguntas": preguntas}[orden](*resto)
