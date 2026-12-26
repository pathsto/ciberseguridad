"""Arma tu copia y revisa tus decisiones y tu cambio.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py revisar propuestas     (desde trabajo/, con el entorno activado)
    python ../laboratorio.py revisar cambio         (igual)

El revisor no compara textos: arma copias en una carpeta temporal, corre tus pruebas y le
hace pedidos a la aplicación. No cambia nada en trabajo/.
"""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

AQUI = Path(__file__).resolve().parent
INICIAL = AQUI / "inicial"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
PROPUESTAS = "abcd"
REVISION = "test_revision.py"
IDIOMA = "es"

IGNORAR = ".venv/\n__pycache__/\n*.db\ncopias/\npropuestas/\ndecisiones.txt\nnotas.txt\n"
TABLA = {
    "es": """\
# idioma: es
# espero: qué va a pasar cuando la pruebes, escrito ANTES de correrla. Después no se cambia.
# decisión: entra o vuelve.
# línea: si vuelve, la línea del parche que decide, copiada tal cual.
#
# propuesta | espero | decisión | línea
""",
    "en": """\
# idioma: en
# expect: what will happen when you try it, written BEFORE running it. Don't change it afterwards.
# decision: goes in or goes back.
# line: if it goes back, the line of the patch that decides, copied as it is.
#
# proposal | expect | decision | line
""",
}
ENTRA, VUELVE = {"entra", "goes in", "in"}, {"vuelve", "goes back", "back"}


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


# --- Preparar

def git(carpeta, *argumentos, falla=True):
    entorno = {**os.environ, "GIT_CEILING_DIRECTORIES": str(Path(carpeta).resolve().parent), "LC_ALL": "C"}
    try:
        p = subprocess.run(["git", *argumentos], cwd=carpeta, env=entorno, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    except FileNotFoundError:
        raise Falla(di("No encuentro Git. Instalalo y probá otra vez.", "I can't find Git. Install it and try again."))
    if falla and p.returncode:
        raise Falla(f"git {' '.join(argumentos)}\n{p.stdout}")
    return p.stdout


def copiar_texto(origen, destino):
    """Igual en todos los sistemas: los parches necesitan los mismos finales de línea que el código."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(origen.read_bytes().replace(b"\r\n", b"\n"))


def copiar_inicial(destino):
    for origen in sorted(INICIAL.rglob("*")):
        if origen.is_file() and "__pycache__" not in origen.parts and origen.suffix != ".db":
            copiar_texto(origen, destino / origen.relative_to(INICIAL))


def preparar(idioma):
    global IDIOMA
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    IDIOMA = idioma
    exigir(not TRABAJO.exists(),
           f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
           f"There's already a folder called {TRABAJO.name}. Rename it and try again.")
    git(AQUI, "--version")
    copiar_inicial(TRABAJO)
    for letra in PROPUESTAS:
        copiar_texto(AQUI / f"propuestas/{letra}.patch", TRABAJO / f"propuestas/{letra}.patch")
    filas = "".join(f"{letra} | | |\n" for letra in PROPUESTAS)
    (TRABAJO / "decisiones.txt").write_bytes((TABLA[idioma] + filas).encode("utf-8"))
    (TRABAJO / ".gitignore").write_bytes(IGNORAR.encode("utf-8"))
    (TRABAJO / ".gitattributes").write_bytes(b"* text eol=lf\n")
    git(TRABAJO, "init", "-q")
    git(TRABAJO, "symbolic-ref", "HEAD", "refs/heads/main")
    # Una identidad inventada, solo en este repositorio: así el primer commit no se frena.
    for clave, valor in [("user.name", "Quien estudia"), ("user.email", "practica@example.org"),
                         ("core.autocrlf", "false"), ("commit.gpgsign", "false"), ("tag.gpgsign", "false")]:
        git(TRABAJO, "config", clave, valor)
    git(TRABAJO, "add", "-A")
    git(TRABAJO, "commit", "-q", "-m", di("La aplicación de los arreglos", "The repairs application"))
    git(TRABAJO, "tag", "inicio")
    print(di("Listo: tu copia está en la carpeta trabajo.", "Done: your copy is in the trabajo folder."))


# --- Correr pruebas en una carpeta

def pruebas_de(suite):
    for parte in suite:
        if isinstance(parte, unittest.TestSuite):
            yield from pruebas_de(parte)
        else:
            yield parte


def correr_aqui(que, sabotaje=""):
    """Corre pruebas en la carpeta actual y deja el resultado en resultado.json.

    `que` es un patrón de archivos, como test*.py, o sondas:Clase, para las del revisor."""
    sys.path.insert(0, os.getcwd())
    if sabotaje:
        import sondas
        sondas.sabotear(sabotaje)
    if que.startswith("sondas:"):
        import sondas
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(sondas.clase(que.split(":")[1]))
    else:
        suite = unittest.defaultTestLoader.discover(".", pattern=que)
    todas = list(pruebas_de(suite))
    r = unittest.TextTestRunner(stream=sys.stderr, verbosity=0).run(unittest.TestSuite(todas))

    def nombre(prueba):  # un subTest se llama «archivo.Clase.test_x (i=1)»
        return prueba.id().split(" ")[0]
    no_cuentan = {nombre(p) for p, _ in r.skipped + r.expectedFailures}
    Path("resultado.json").write_text(json.dumps({
        "bien": r.wasSuccessful(),
        "todas": [nombre(p) for p in todas if nombre(p) not in no_cuentan],
        "fallas": sorted({nombre(p) for p, _ in r.failures}),
        "errores": sorted({nombre(p) for p, _ in r.errors} | {nombre(p) for p in r.unexpectedSuccesses}),
    }), encoding="utf-8")


def python(carpeta, *argumentos):
    entorno = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8", "NO_COLOR": "1"}
    try:
        return subprocess.run([sys.executable, "-B", *map(str, argumentos)], cwd=carpeta, env=entorno,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                              errors="replace", timeout=120)
    except subprocess.TimeoutExpired:
        raise Falla(di("Tu programa lleva dos minutos y no termina.", "Your program has run for two minutes and doesn't finish."))


def correr(carpeta, que="test*.py", sabotaje=""):
    resultado = Path(carpeta) / "resultado.json"
    resultado.unlink(missing_ok=True)
    p = python(carpeta, AQUI / "laboratorio.py", "_correr", que, sabotaje)
    exigir(resultado.is_file(), "Las pruebas no llegaron a correr:\n" + p.stdout[-1500:],
           "The tests didn't get to run:\n" + p.stdout[-1500:])
    datos = json.loads(resultado.read_text(encoding="utf-8"))
    resultado.unlink()
    datos["salida"] = p.stdout
    return datos


def cortos(nombres):
    return ", ".join(n.rsplit(".", 1)[-1] for n in nombres)


# --- Las cuatro propuestas

def armar_propuesta(letra, destino):
    """La versión inicial con ese parche, sin nada tuyo."""
    copiar_inicial(destino)
    copiar_texto(AQUI / f"propuestas/{letra}.patch", destino.parent / f"{letra}.patch")
    git(destino, "apply", str(destino.parent / f"{letra}.patch"))


def lineas_del_parche(letra):
    texto = (AQUI / f"propuestas/{letra}.patch").read_text(encoding="utf-8").splitlines()
    desde = next(i for i, linea in enumerate(texto) if linea.startswith("diff --git"))
    return [apretar(linea[1:]) for linea in texto[desde:]
            if linea[:1] in ("+", "-", " ") and not linea.startswith(("+++ ", "--- "))]


def apretar(texto):
    return " ".join(texto.split())


def leer_decisiones():
    filas = {}
    for renglon in (TRABAJO / "decisiones.txt").read_text(encoding="utf-8-sig").splitlines():
        if renglon.strip() and not renglon.lstrip().startswith("#"):
            # La línea copiada puede tener una barra: se corta en tres y no más.
            partes = [parte.strip() for parte in renglon.split("|", 3)] + [""] * 3
            letra = partes[0].lower()
            exigir(letra not in filas, f"decisiones.txt: la propuesta {letra} está dos veces.",
                   f"decisiones.txt: proposal {letra} is there twice.")
            filas[letra] = partes[1:4]
    return filas


def revisar_propuesta(letra, fila):
    espero, decision, linea = fila
    decision = decision.strip("«»“”\"'`. ").lower()
    exigir(espero and decision, "falta completar «espero» o «decisión».", "“expect” or “decision” isn't complete.")
    exigir(decision in ENTRA | VUELVE, "en «decisión» va entra o vuelve.", "“decision” takes goes in or goes back.")
    with tempfile.TemporaryDirectory() as tmp:
        limpia = Path(tmp) / "propuesta"
        armar_propuesta(letra, limpia)
        # No hay una lista de respuestas: se le hacen pedidos a la propuesta y se compara con lo pedido.
        try:
            cumple = correr(limpia, f"sondas:{letra}")["bien"]
        except Falla:  # ni siquiera arranca con lo que la aplicación ya tiene instalado
            cumple = False
        exigir(cumple == (decision in ENTRA),
               "tu decisión no coincide con lo que pasa al probarla. Volvé a lo que se pidió y a lo que ya estaba prometido.",
               "your decision doesn't match what happens when it's tried. Go back to what was requested and to what was already promised.")
        if cumple:
            return
        exigir(linea, "falta la línea que decide.", "the line that decides is missing.")
        buscada = apretar(linea.strip("`«»“” ").lstrip("+-"))
        exigir(len(buscada) >= 4 and any(buscada in otra for otra in lineas_del_parche(letra)),
               "esa línea no está en el parche. Copiala tal cual, sin cambiarla.",
               "that line isn't in the patch. Copy it as it is, without changing it.")
        corregida = Path(tmp) / "corregida"
        suya = TRABAJO / "copias" / letra
        exigir((suya / "app.py").is_file(), f"no está tu copia corregida, copias/{letra}.",
               f"your corrected copy, copias/{letra}, isn't there.")
        shutil.copytree(suya, corregida, ignore=shutil.ignore_patterns(".venv", ".git", "__pycache__", "*.db"))
        todas = correr(corregida)
        exigir(todas["bien"], f"en tu copia corregida no pasan todas: {cortos(todas['fallas'] + todas['errores'])}\n" + todas["salida"][-1200:],
               f"in your corrected copy not all of them pass: {cortos(todas['fallas'] + todas['errores'])}\n" + todas["salida"][-1200:])
        sonda = correr(corregida, f"sondas:{letra}")
        exigir(sonda["bien"], "tu copia corregida todavía no cumple lo pedido, o no conserva lo que ya estaba: "
               + motivos(sonda["salida"]),
               "your corrected copy still doesn't do what was requested, or doesn't keep what was already there: "
               + motivos(sonda["salida"]))
        if letra == "b":  # el problema no es que ande mal: no hay una prueba que lo muestre
            return
        archivo = corregida / REVISION
        exigir(archivo.is_file(), f"falta tu prueba, en copias/{letra}/{REVISION}.", f"your test, in copias/{letra}/{REVISION}, is missing.")
        shutil.copy(archivo, limpia / REVISION)
        antes, despues = correr(limpia, REVISION), correr(corregida, REVISION)
        exigir(despues["todas"], f"en {REVISION} no corrió ninguna prueba.", f"no test ran in {REVISION}.")
        exigir(set(antes["fallas"]) & set(despues["todas"]),
               f"{REVISION} no falla con la propuesta como llegó. Tiene que fallar una comprobación, no frenarse con un error.",
               f"{REVISION} doesn't fail with the proposal as it arrived. An assertion has to fail, not stop with an error.")


def motivos(salida):
    """El motivo de cada comprobación que falló, en el idioma de la tabla. Si no hay, el final de la salida."""
    encontrados = re.findall(r" : ([^:\n]+) / ([^:\n]+)$", salida, re.M)
    return "; ".join(dict.fromkeys(par[IDIOMA == "en"] for par in encontrados)) or "\n" + salida[-1200:]


def revisar_propuestas():
    filas = leer_decisiones()
    bien = True
    for letra in PROPUESTAS:
        bien &= informar(letra, lambda: revisar_propuesta(letra, filas.get(letra, ["", "", ""])))
    return bien


# --- El cambio propio

def revisar_commits():
    exigir((TRABAJO / ".git").is_dir(), "trabajo no tiene su repositorio de Git.", "trabajo doesn't have its Git repository.")
    sueltos = git(TRABAJO, "status", "--porcelain").strip()
    exigir(not sueltos, f"hay cambios sin guardar en un commit:\n{sueltos}", f"there are changes not saved in a commit:\n{sueltos}")
    de_mas = [n for n in git(TRABAJO, "ls-files").splitlines()
              if n.endswith(".db") or n.split("/")[0] in (".venv", "venv", "copias", "propuestas")]
    exigir(not de_mas, f"esto no va en el repositorio: {', '.join(de_mas[:3])}", f"this doesn't go in the repository: {', '.join(de_mas[:3])}")
    cuantos = int(git(TRABAJO, "rev-list", "--count", "--no-merges", "main..HEAD") or 0)
    if not cuantos:  # ya lo uniste a main, o trabajaste ahí
        cuantos = int(git(TRABAJO, "rev-list", "--count", "--no-merges", "inicio..HEAD") or 0)
    exigir(cuantos >= 3, f"los commits de tu cambio son {cuantos}; hacen falta al menos tres.",
           f"commits in your change: {cuantos}; at least three are needed.")


def columnas(ruta):
    with closing(sqlite3.connect(ruta)) as con:
        return [fila[1] for fila in con.execute("PRAGMA table_info(arreglos)")]


def filas_de(ruta):
    with closing(sqlite3.connect(ruta)) as con:
        con.row_factory = sqlite3.Row
        return [dict(fila) for fila in con.execute("SELECT * FROM arreglos ORDER BY id")], \
            con.execute("PRAGMA user_version").fetchone()[0]


def comando(carpeta, nombre):
    return python(carpeta, "-m", "flask", "--app", "app", nombre)


def revisar_arranque(limpia):
    p = comando(limpia, "crear-base")
    exigir(p.returncode == 0, "en una carpeta limpia, crear-base falla:\n" + p.stdout[-1200:],
           "in a clean folder, crear-base fails:\n" + p.stdout[-1200:])
    exigir("cerrado_en" in columnas(limpia / "arreglos.db"), "la base nueva no tiene la columna cerrado_en.",
           "the new database doesn't have the cerrado_en column.")
    (limpia / "arreglos.db").unlink()


def revisar_migracion(limpia):
    """Una base de antes del cambio, con filas, migrada con tu código."""
    ruta = limpia / "arreglos.db"
    p = python(INICIAL, "-c", "import base, sys; base.crear(sys.argv[1])", ruta)
    if p.returncode:
        raise RuntimeError(p.stdout)
    with closing(sqlite3.connect(ruta)) as con:
        con.execute("INSERT INTO personas (id, usuario, nombre, contacto, rol) VALUES (7, 'ines', 'Ines', 'ines@example.org', 'vive')")
        con.executemany("INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por, creado_en) VALUES (?, '', 'Patio', ?, 7, ?)",
                        [(f"Arreglo {n}", ("nuevo", "en_curso", "cerrado")[n % 3], f"2026-10-{n + 1:02} 07:30:00") for n in range(9)])
        con.commit()
    antes, _ = filas_de(ruta)
    p = comando(limpia, "migrar")
    exigir(p.returncode == 0, "la migración falla sobre una base con datos:\n" + p.stdout[-1200:],
           "the migration fails on a database with data:\n" + p.stdout[-1200:])
    despues, version = filas_de(ruta)
    exigir(version > 1 and despues and "cerrado_en" in despues[0],
           "después de migrar, a la base con datos le falta la columna cerrado_en o el número nuevo.",
           "after migrating, the database with data lacks the cerrado_en column or the new number.")
    exigir([{c: fila[c] for c in antes[0]} for fila in despues] == antes, "la migración cambió o perdió datos que ya estaban.",
           "the migration changed or lost data that was already there.")
    exigir(all(fila["cerrado_en"] is None for fila in despues),
           "la migración puso una fecha de cierre en arreglos de los que no se sabe cuándo se cerraron.",
           "the migration set a closing date on repairs whose closing date isn't known.")
    copias = len(list(limpia.glob("*.db")))
    exigir(copias > 1, "la migración no dejó una copia de la base anterior.", "the migration didn't leave a copy of the previous database.")
    otra = comando(limpia, "migrar")
    exigir(otra.returncode == 0 and filas_de(ruta) == (despues, version) and len(list(limpia.glob("*.db"))) == copias,
           "la segunda corrida de migrar no tendría que hacer nada:\n" + otra.stdout[-600:],
           "the second run of migrar shouldn't do anything:\n" + otra.stdout[-600:])


def revisar_reglas(limpia):
    sonda = correr(limpia, "sondas:cambio")
    exigir(sonda["bien"], motivos(sonda["salida"]), motivos(sonda["salida"]))


def revisar_pruebas(limpia):
    r = correr(limpia)
    exigir(r["bien"], f"no pasan todas: {cortos(r['fallas'] + r['errores'])}\n" + r["salida"][-1200:],
           f"not all of them pass: {cortos(r['fallas'] + r['errores'])}\n" + r["salida"][-1200:])
    faltan = []
    for sabotaje, es, en in [
        ("no-anota", "que al cerrar no se anote la fecha", "the date not being recorded on closing"),
        ("pisa", "que al guardar «cerrado» otra vez cambie una fecha vieja", "an old date changing when “cerrado” is saved again"),
        ("no-borra", "que al reabrir quede la fecha", "the date staying after reopening"),
        ("permite", "que quien vive cierre un arreglo", "someone who lives there closing a repair"),
    ]:
        if correr(limpia, sabotaje=sabotaje)["bien"]:
            faltan.append(di(es, en))
    exigir(not faltan, "ninguna de tus pruebas avisa si pasa esto: " + "; ".join(faltan) + ".",
           "none of your tests warns if this happens: " + "; ".join(faltan) + ".")


def revisar_cambio():
    if not informar(di("tus commits", "your commits"), revisar_commits):
        return False
    with tempfile.TemporaryDirectory() as tmp:
        limpia = Path(tmp) / "limpia"
        # Solo lo que está en tus commits, como lo recibiría otra persona.
        git(tmp, "-c", "core.autocrlf=false", "clone", "-q", str(TRABAJO), str(limpia))
        if not informar(di("arranca en una carpeta limpia", "it starts in a clean folder"), lambda: revisar_arranque(limpia)):
            return False
        partes = [
            informar(di("la migración conserva lo que había", "the migration keeps what was there"), lambda: revisar_migracion(limpia)),
            informar(di("las reglas de la fecha", "the date's rules"), lambda: revisar_reglas(limpia)),
            informar(di("tus pruebas", "your tests"), lambda: revisar_pruebas(limpia)),
        ]
    return all(partes)


# --- Informe

def informar(nombre, parte):
    try:
        parte()
    except Falla as error:
        print(di("falta", "todo") + f"  {nombre}: {error}")
        return False
    print(di("bien", "ok") + f"   {nombre}")
    return True


def revisar(que):
    global IDIOMA
    tabla = TRABAJO / "decisiones.txt"
    if not tabla.is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    if "# idioma: en" in tabla.read_text(encoding="utf-8-sig"):
        IDIOMA = "en"
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    bien = [{"propuestas": revisar_propuestas, "cambio": revisar_cambio}[parte]() for parte in que]
    print(di("Todo coincide.", "Everything matches.") if all(bien) else di("Todavía no.", "Not yet."))
    return 0 if all(bien) else 1


def main(argumentos):
    orden, resto = (argumentos[0], argumentos[1:]) if argumentos else ("", [])
    if orden == "_correr":
        correr_aqui(*resto)
    elif orden == "preparar" and len(resto) <= 1:
        preparar(*(resto or ["es"]))
    elif orden == "revisar" and resto in ([], ["propuestas"], ["cambio"]):
        return revisar(resto or ["propuestas", "cambio"])
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Falla as falla:
        print(falla)
        sys.exit(1)
