"""Arma tu copia y revisa tu migración y tu tabla de cuentas.

    python3 laboratorio.py preparar [es|en]
    python3 ../laboratorio.py revisar      (desde trabajo/)

El revisor no usa tus bases: crea otras en una carpeta temporal, corre ahí tu
migrar.py, lo corta a la mitad y mira qué quedó. No necesita Flask.
"""
import hashlib
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
BASE = "revision.db"
COLUMNAS = "id, titulo, detalle, sector, estado, creado_por, creado_en, clave_operacion"

TABLA = {
    "es": """\
# idioma: es
# Las cuentas de la migración. «previsto» se completa ANTES de probar y después no se cambia.
# Un número, sí o no, o el valor que esperás.
#
# cuenta | previsto | observado
1 filas en arreglos, antes de migrar | |
2 ¿quedó la columna prioridad después del corte? (sí o no) | |
3 user_version después del corte | |
4 filas en arreglos, después de migrar | |
5 prioridad de las filas viejas | |
6 copias nuevas que dejó la corrida siguiente | |
7 arreglos cargados después que no están en la copia | |
8 arreglos viejos con otro estado en la copia | |
""",
    "en": """\
# idioma: en
# The migration's counts. Complete "expected" BEFORE testing and don't change it afterwards.
# A number, yes or no, or the value you expect.
#
# count | expected | observed
1 rows in arreglos, before migrating | |
2 was the prioridad column left behind after the cut? (yes or no) | |
3 user_version after the cut | |
4 rows in arreglos, after migrating | |
5 priority of the old rows | |
6 new copies left by the next run | |
7 repairs added afterwards that aren't in the copy | |
8 old repairs with a different state in the copy | |
""",
}
OBSERVADO = {"1": "300", "2": "no", "3": "0", "4": "300", "5": "normal", "6": "0", "7": "5", "8": "2"}

IDIOMA = "es"


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


def preparar(idioma):
    global IDIOMA
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    IDIOMA = idioma
    exigir(not TRABAJO.exists(), f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
           f"There's already a folder called {TRABAJO.name}. Rename it and try again.")
    inicial = AQUI / "inicial"
    shutil.copytree(inicial, TRABAJO, ignore=shutil.ignore_patterns("en", "__pycache__", "*.db"))
    if idioma == "en":
        shutil.copy(inicial / "en/migrar.py", TRABAJO / "migrar.py")
    (TRABAJO / "cuentas.txt").write_text(TABLA[idioma], encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo.", "Done: your copy is in the trabajo folder."))


# --- Correr tu migración en otra carpeta

def correr(codigo, carpeta, programa):
    try:
        return subprocess.run([sys.executable, "-B", str(codigo / programa), BASE], cwd=carpeta, text=True, encoding="utf-8",
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60,
                              env={**os.environ, "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"})
    except subprocess.TimeoutExpired:
        raise Falla(di("migrar.py no terminó en un minuto.", "migrar.py didn't finish within a minute.")) from None


def ultima(salida):
    return (salida.stdout.strip().splitlines() or ["(nada / nothing)"])[-1]


def leer(ruta, *consulta):
    con = sqlite3.connect(ruta)
    try:
        return con.execute(*consulta).fetchall()
    finally:
        con.close()


def version(ruta):
    return leer(ruta, "PRAGMA user_version")[0][0]


def columnas(ruta):
    return [fila[1] for fila in leer(ruta, "PRAGMA table_info(arreglos)")]


def contenido(ruta):
    """Lo que había antes de migrar: las tres tablas que no cambian y las columnas de siempre."""
    return [leer(ruta, f"SELECT {COLUMNAS} FROM arreglos ORDER BY id")] + [
        leer(ruta, f"SELECT * FROM {tabla} ORDER BY 1") for tabla in ("personas", "sesiones", "tokens")]


def huella(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def otras_bases(carpeta):
    """Los archivos nuevos que son una base, con su huella."""
    return {ruta: huella(ruta) for ruta in sorted(carpeta.rglob("*"))
            if ruta.is_file() and ruta.name != BASE and ruta.read_bytes()[:15] == b"SQLite format 3"}


def crear(carpeta, cuantos):
    ruta = carpeta / BASE
    carpeta.mkdir()
    subprocess.run([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, sys.argv[1]); from crear import crear;"
                    " crear(sys.argv[2], int(sys.argv[3]))", str(AQUI / "inicial"), str(ruta), str(cuantos)], check=True)
    con = sqlite3.connect(ruta)
    with con:
        con.execute("INSERT INTO sesiones VALUES ('sesion-inventada', 1, '2027-05-01 10:00')")
        con.execute("INSERT INTO tokens VALUES ('token-inventado', 4)")
        con.execute("UPDATE arreglos SET clave_operacion = 'clave-1' WHERE id = 2")
    con.close()
    return ruta


def acepta(con, orden, valores=()):
    """¿Entra esa fila? Nunca la deja guardada."""
    try:
        con.execute(orden, valores)
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        con.rollback()


def cumple(ruta, antes):
    """La base migrada, contra lo que pidió la cooperativa."""
    exigir("prioridad" in columnas(ruta), "La migración terminó y no está la columna prioridad.",
           "The migration finished and the prioridad column isn't there.")
    exigir(version(ruta) == 1, f"La migración terminó y user_version es {version(ruta)}, no 1.",
           f"The migration finished and user_version is {version(ruta)}, not 1.")
    exigir(contenido(ruta) == antes, "Después de migrar, algún dato que ya estaba es distinto o falta.",
           "After migrating, some piece of data that was there is different or missing.")
    valores = {fila[0] for fila in leer(ruta, "SELECT DISTINCT prioridad FROM arreglos")}
    exigir(valores <= {"normal"}, f"Las filas viejas tienen que quedar en normal. Hay: {sorted(map(str, valores))}.",
           f"The old rows have to be left as normal. There is: {sorted(map(str, valores))}.")
    con = sqlite3.connect(ruta)
    try:
        campos = "titulo, detalle, sector, creado_por, creado_en"
        fila = ("t", "d", "s", 1, "2027-05-01 10:00")
        con.execute(f"INSERT INTO arreglos ({campos}) VALUES (?, ?, ?, ?, ?)", fila)
        nueva = con.execute("SELECT prioridad FROM arreglos ORDER BY id DESC LIMIT 1").fetchone()[0]
        con.rollback()
        exigir(nueva == "normal", f"Un arreglo cargado sin decir la prioridad quedó en {nueva}, no en normal.",
               f"A repair added without giving a priority was left as {nueva}, not normal.")
        con_prioridad = f"INSERT INTO arreglos ({campos}, prioridad) VALUES (?, ?, ?, ?, ?, ?)"
        for valor in ("alta", "normal", "baja"):
            exigir(acepta(con, con_prioridad, (*fila, valor)), f"La base rechaza la prioridad {valor}.",
                   f"The database rejects the priority {valor}.")
        for valor in (None, "urgente", ""):
            exigir(not acepta(con, con_prioridad, (*fila, valor)),
                   f"La base acepta una prioridad que no es alta, normal ni baja: {valor!r}.",
                   f"The database accepts a priority that isn't alta, normal or baja: {valor!r}.")
        viejas = (not acepta(con, "UPDATE arreglos SET estado = 'otro' WHERE id = 1")
                  and not acepta(con, "UPDATE arreglos SET titulo = NULL WHERE id = 1")
                  and not acepta(con, "UPDATE arreglos SET clave_operacion = 'clave-1' WHERE creado_por = 2")
                  and [f[2:5] for f in con.execute("PRAGMA foreign_key_list(arreglos)")] == [("personas", "creado_por", "id")])
        exigir(viejas, "La tabla arreglos perdió alguna de las reglas que tenía.", "The arreglos table lost one of the rules it had.")
    except sqlite3.OperationalError as error:
        raise Falla(di(f"La base migrada no acepta una carga: {error}.", f"The migrated database won't take a new row: {error}.")) from None
    finally:
        con.close()


def copia_buena(ruta, antes):
    try:
        return version(ruta) == 0 and "prioridad" not in columnas(ruta) and contenido(ruta) == antes
    except sqlite3.Error:
        return False


# --- Las revisiones, en el orden de la práctica

def revisar_corte(codigo, carpeta):
    ruta = crear(carpeta, 37)
    antes = contenido(ruta)
    salida = correr(codigo, carpeta, "cortar.py")
    if salida.returncode != 9:
        exigir("NotImplementedError" not in salida.stdout, "migrar todavía no está escrita.", "migrar isn't written yet.")
        exigir("no hubo corte" not in salida.stdout,
               "No se pudo cortar: la migración tiene que hacer un ALTER TABLE y subir user_version, cada uno en su instrucción.",
               "It couldn't be cut: the migration has to run an ALTER TABLE and raise user_version, each in its own statement.")
        raise Falla(di("tu migración falló antes del corte: ", "your migration failed before the cut: ") + ultima(salida))
    quedo = ("prioridad" in columnas(ruta), version(ruta))
    exigir(quedo == (False, 0),
           f"Después del corte quedó la mitad (columna: {'sí' if quedo[0] else 'no'}, user_version: {quedo[1]}). "
           "Los dos cambios no están en la misma transacción.",
           f"After the cut, half was left behind (column: {'yes' if quedo[0] else 'no'}, user_version: {quedo[1]}). "
           "The two changes aren't in the same transaction.")
    exigir(contenido(ruta) == antes, "Después del corte cambió algún dato.", "Some data changed after the cut.")
    copias = otras_bases(carpeta)
    exigir(any(copia_buena(copia, antes) for copia in copias),
           "Antes del primer cambio tiene que haber una copia al lado de la base, en la versión 0 y con todo.",
           "Before the first change there has to be a copy next to the database, at version 0 and with everything.")
    return ruta, antes, copias


def revisar_reintento(codigo, ruta, antes, copias):
    time.sleep(1.1)  # quien pone la hora en el nombre necesita que pase un segundo
    salida = correr(codigo, ruta.parent, "migrar.py")
    exigir("already exists" not in salida.stdout,
           "El segundo intento, un segundo después, no pudo copiar: ya había un archivo con ese nombre.",
           "The second attempt, a second later, couldn't copy: there was already a file with that name.")
    exigir(salida.returncode == 0, "Al volver a correrla después del corte, falló: " + ultima(salida),
           "Running it again after the cut, it failed: " + ultima(salida))
    cumple(ruta, antes)
    ahora = otras_bases(ruta.parent)
    exigir(all(ahora.get(copia) == valor for copia, valor in copias.items()),
           "El segundo intento cambió o borró la copia del primero.", "The second attempt changed or deleted the first one's copy.")
    exigir(any(copia_buena(copia, antes) for copia in ahora if copia not in copias),
           "El segundo intento no dejó su propia copia.", "The second attempt didn't leave a copy of its own.")
    return ahora


def revisar_repeticion(codigo, ruta, copias):
    valor = huella(ruta)
    time.sleep(1.1)
    salida = correr(codigo, ruta.parent, "migrar.py")
    exigir(salida.returncode == 0, "Sobre una base ya migrada, falló: " + ultima(salida),
           "On a database that was already migrated, it failed: " + ultima(salida))
    exigir(huella(ruta) == valor, "Sobre una base ya migrada, cambió el archivo.", "On a database that was already migrated, it changed the file.")
    exigir(otras_bases(ruta.parent) == copias, "Sobre una base ya migrada, hizo otra copia.",
           "On a database that was already migrated, it made another copy.")


def revisar_falla(codigo, carpeta):
    """Una base a medio migrar: la columna está, el número no. La migración no puede dar por bueno eso."""
    ruta = crear(carpeta, 5)
    antes = contenido(ruta)
    con = sqlite3.connect(ruta)
    con.execute("ALTER TABLE arreglos ADD COLUMN prioridad TEXT")
    con.close()
    salida = correr(codigo, carpeta, "migrar.py")
    if version(ruta) == 0:
        exigir(salida.returncode != 0, "Cuando el ALTER falla, tu programa termina como si hubiera salido bien.",
               "When the ALTER fails, your program ends as if it had gone well.")
        return
    try:
        cumple(ruta, antes)
    except Falla as error:
        raise Falla(di("Con el ALTER fallido, el número subió igual. ", "With the ALTER failed, the number went up anyway. ") + str(error)) from None


def limpio(valor):
    return valor.strip().strip("«»\"'“”`.").lower().replace("í", "i")


def revisar_tabla():
    tabla = {}
    for linea in (TRABAJO / "cuentas.txt").read_text(encoding="utf-8-sig").splitlines():
        partes = linea.split("|")
        if len(partes) == 4 and not partes[3].strip():
            partes.pop()  # quien cierra el renglón con otra barra
        if linea.startswith("#") or not linea.strip():
            continue
        exigir(len(partes) == 3, f"cuentas.txt: este renglón no tiene sus tres partes: {linea}",
               f"cuentas.txt: this line doesn't have its three parts: {linea}")
        tabla[linea.split()[0]] = [limpio(parte) for parte in partes[1:]]
    for numero, esperado in OBSERVADO.items():
        previsto, observado = tabla.get(numero, ("", ""))
        exigir(previsto and observado, f"cuentas.txt: falta completar la cuenta {numero}.", f"cuentas.txt: count {numero} still has to be completed.")
        observado = {"yes": "si"}.get(observado, observado)
        exigir(observado == esperado, f"cuentas.txt: lo observado en la cuenta {numero} no es lo que da el laboratorio. Repetila.",
               f"cuentas.txt: what you observed in count {numero} isn't what the lab gives. Repeat it.")


def revisar():
    global IDIOMA
    if not (TRABAJO / "migrar.py").is_file() or not (TRABAJO / "cuentas.txt").is_file():
        raise Falla("No encuentro trabajo/migrar.py y trabajo/cuentas.txt. Corré antes «preparar». / Run “preparar” first.")
    if "# idioma: en" in (TRABAJO / "cuentas.txt").read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    problemas = []

    def paso(es, en, hacer, *args):
        try:
            resultado = hacer(*args)
            print(di("bien ", "good "), di(es, en))
            return resultado
        except Falla as error:
            print(di("falta", "todo "), di(es, en) + ":", error)
            problemas.append(error)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        codigo = tmp / "codigo"
        codigo.mkdir()
        for archivo in TRABAJO.glob("*.py"):
            shutil.copy(archivo, codigo)
        shutil.copy(AQUI / "inicial/cortar.py", codigo)
        corte = paso("el corte no deja nada a medias", "the cut leaves nothing halfway", revisar_corte, codigo, tmp / "uno")
        if corte:
            copias = paso("el reintento migra y guarda su copia", "the retry migrates and keeps its copy", revisar_reintento, codigo, *corte)
            if copias:
                paso("la corrida siguiente no hace nada", "the next run does nothing", revisar_repeticion, codigo, corte[0], copias)
            paso("si algo falla, no lo da por hecho", "if something fails, it isn't taken as done", revisar_falla, codigo, tmp / "dos")
    paso("la tabla de cuentas", "the table of counts", revisar_tabla)
    if problemas:
        raise Falla(di("Todavía no.", "Not yet."))
    print(di("Todo en orden. Falta lo que esto no mira: tu orden de pasos y tu plan de vuelta.",
             "All in order. What this doesn't look at is still up to you: your order of steps and your plan for going back."))


if __name__ == "__main__":
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    try:
        if sys.argv[1:2] == ["preparar"] and len(sys.argv) <= 3:
            preparar(*(sys.argv[2:] or ["es"]))
        elif sys.argv[1:] == ["revisar"]:
            revisar()
        else:
            raise Falla(__doc__)
    except Falla as error:
        sys.exit(str(error))
