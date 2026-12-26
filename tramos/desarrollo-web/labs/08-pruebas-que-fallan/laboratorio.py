"""Arma tu copia, aplica los cambios y revisa tus pruebas y tu tabla.

    python3 laboratorio.py preparar [es|en]
    python ../laboratorio.py huella        (desde trabajo/, igual que los que siguen)
    python ../laboratorio.py cambio 1      (del 1 al 6)
    python ../laboratorio.py revisar       (con el entorno activado)

El revisor no guarda las respuestas: corre tus pruebas sobre cada cambio y compara
tu tabla con lo que pasó. Cada corrida usa una copia de la aplicación inicial.
"""
import difflib
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from cambios import CAMBIOS

AQUI = Path(__file__).resolve().parent
INICIAL = AQUI / "inicial"
TRABAJO = Path(os.environ.get("TRABAJO") or AQUI / "trabajo").resolve()
APLICACION = ["app.py", "base.py", "reglas.py", "esquema.sql", "templates"]
IDIOMA = "es"

ARREGLOS = [
    ("Baldosa floja en la entrada", "Se mueve al pisarla.", "Escalera", "cerrado"),
    ("Luz quemada en el pasillo", "La segunda desde el ascensor.", "Escalera", "en_curso"),
    ("Canilla que gotea", "Gotea también cerrada.", "Lavadero", "nuevo"),
    ("Portón que no cierra", "Queda abierto unos centímetros.", "Garaje", "nuevo"),
]

TABLA = {
    "es": """\
# idioma: es
# previsto: la prueba que esperás que falle, escrito ANTES de correrla. Después no se cambia.
# primera vez: la que falló con tus tres primeras pruebas.
# al final: la que falla con todas tus pruebas terminadas.
# Escribí el nombre de cada prueba. Si son varias, separalas con comas. Si no falla nada: ninguna.
#
# cambio | previsto | primera vez | al final
""",
    "en": """\
# idioma: en
# expected: the test you expect to fail, written BEFORE running it. Don't change it afterwards.
# first time: the one that failed with your first three tests.
# at the end: the one that fails with all your tests finished.
# Write the name of each test. If there are several, separate them with commas. If nothing fails: none.
#
# change | expected | first time | at the end
""",
}

# Dos controles más: que cada prueba de envío mire también lo que contestó la aplicación.
RESPUESTAS = {
    "valido": [("app.py", 'return redirect(url_for("ver_lista"), code=303)', "return ver_lista()")],
    "rechazado": [("app.py", "return pagina, 422", "return pagina, 200")],
}


def di(es, en):
    return en if IDIOMA == "en" else es


class Falla(Exception):
    """Algo que hay que corregir, dicho para quien estudia."""


def exigir(condicion, es, en):
    if not condicion:
        raise Falla(di(es, en))


def leer_idioma():
    global IDIOMA
    tabla = TRABAJO / "cambios.txt"
    if not tabla.is_file():
        raise Falla("Falta tu copia. Corré: python3 laboratorio.py preparar")
    if "# idioma: en" in tabla.read_text(encoding="utf-8-sig"):
        IDIOMA = "en"


def preparar(idioma):
    global IDIOMA
    if idioma not in TABLA:
        raise Falla("Uso: python3 laboratorio.py preparar [es|en]")
    IDIOMA = idioma
    exigir(not TRABAJO.exists(),
           f"Ya hay una carpeta {TRABAJO.name}. Cambiale el nombre y probá otra vez.",
           f"There's already a folder called {TRABAJO.name}. Rename it and try again.")
    shutil.copytree(INICIAL, TRABAJO, ignore=shutil.ignore_patterns("test_*.py", "__pycache__"))
    shutil.copy(INICIAL / ("test_arreglos.en.py" if idioma == "en" else "test_arreglos.py"),
                TRABAJO / "test_arreglos.py")
    filas = "".join(f"{numero} | | |\n" for numero in CAMBIOS)
    (TRABAJO / "cambios.txt").write_text(TABLA[idioma] + filas, encoding="utf-8")
    with closing(sqlite3.connect(TRABAJO / "arreglos.db")) as base:
        base.executescript((INICIAL / "esquema.sql").read_text(encoding="utf-8"))
        base.executemany("INSERT INTO arreglos (titulo, detalle, sector, estado, creado_por) VALUES (?, ?, ?, ?, 1)",
                         ARREGLOS)
        base.commit()
    (TRABAJO / ".huella").write_text(calcular_huella(), encoding="utf-8")
    print(di("Listo: tu copia está en la carpeta trabajo.", "Done: your copy is in the trabajo folder."))


def calcular_huella():
    archivo = TRABAJO / "arreglos.db"
    exigir(archivo.is_file(), "No está arreglos.db, la base de trabajo.", "arreglos.db, the working database, is missing.")
    return hashlib.sha256(archivo.read_bytes()).hexdigest()


def huella():
    texto = calcular_huella()
    with closing(sqlite3.connect(TRABAJO / "arreglos.db")) as base:
        cuantos = base.execute("SELECT count(*) FROM arreglos").fetchone()[0]
    print(di(f"arreglos.db: {cuantos} arreglos, huella {texto[:16]}",
             f"arreglos.db: {cuantos} repairs, fingerprint {texto[:16]}"))


def copiar(destino, cambio=()):
    """La aplicación inicial con ese cambio, más todo lo tuyo salvo la base y el entorno."""
    fuera = {".venv", "venv", "copias", "arreglos.db", ".huella", "__pycache__", *APLICACION}
    shutil.copytree(TRABAJO, destino, ignore=lambda carpeta, nombres: [
        n for n in nombres if n == "__pycache__" or (Path(carpeta) == TRABAJO and n in fuera)])
    for nombre in APLICACION:
        origen = INICIAL / nombre
        (shutil.copytree if origen.is_dir() else shutil.copy)(origen, destino / nombre)
    for archivo, antes, despues in cambio:
        ruta = destino / archivo
        texto = ruta.read_text(encoding="utf-8")
        if texto.count(antes) != 1:
            raise RuntimeError(f"{archivo}: el texto a cambiar aparece {texto.count(antes)} veces")
        ruta.write_text(texto.replace(antes, despues), encoding="utf-8")


def diferencia(cambio):
    partes = []
    for archivo in dict.fromkeys(paso[0] for paso in cambio):
        antes = despues = (INICIAL / archivo).read_text(encoding="utf-8")
        for otro, sale, entra in cambio:
            if otro == archivo:
                despues = despues.replace(sale, entra)
        partes += difflib.unified_diff(antes.splitlines(), despues.splitlines(), f"a/{archivo}", f"b/{archivo}", lineterm="")
    return "\n".join(partes)


def aplicar(numero):
    exigir(numero in [str(n) for n in CAMBIOS], "Los cambios van del 1 al 6.", "The changes go from 1 to 6.")
    cambio = CAMBIOS[int(numero)]
    destino = TRABAJO / "copias" / f"cambio-{numero}"
    if destino.exists():
        shutil.rmtree(destino)
    copiar(destino, cambio)
    print(diferencia(cambio))
    print()
    print(di(f"Aplicado en copias/cambio-{numero}, con tus pruebas de ahora. Anotá qué prevés y después corré:",
             f"Applied in copias/cambio-{numero}, with your current tests. Write down what you expect and then run:"))
    print(f"python -m unittest discover -s copias/cambio-{numero}")


def pruebas_de(suite):
    for parte in suite:
        if isinstance(parte, unittest.TestSuite):
            yield from pruebas_de(parte)
        else:
            yield parte


def correr_aqui(solo):
    """Corre las pruebas de la carpeta actual y deja el resultado en resultado.json."""
    # Un subTest se llama «archivo.Clase.test_x (i=1)»: alcanza con lo de antes del espacio.
    def nombre(prueba):
        return prueba.id().split(" ")[0]
    todas = list(pruebas_de(unittest.defaultTestLoader.discover(".")))
    elegidas = [p for p in todas if not solo or nombre(p) == solo]
    r = unittest.TextTestRunner(stream=sys.stderr, verbosity=0).run(unittest.TestSuite(elegidas))
    no_cuentan = {nombre(p) for p, _ in r.skipped + r.expectedFailures}
    mal = {nombre(p) for p, _ in r.failures + r.errors} | {nombre(p) for p in r.unexpectedSuccesses}
    # Si falla setUpClass o la importación, lo que falla no figura entre las pruebas.
    Path("resultado.json").write_text(json.dumps({
        "todas": [nombre(p) for p in elegidas if nombre(p) not in no_cuentan], "mal": sorted(mal)}), encoding="utf-8")


def correr(carpeta, solo=""):
    entorno = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
    try:
        p = subprocess.run([sys.executable, "-B", AQUI / "laboratorio.py", "_correr", solo], cwd=carpeta, env=entorno,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                           errors="replace", timeout=120)
    except subprocess.TimeoutExpired:
        raise Falla(di("Tus pruebas llevan dos minutos y no terminan.", "Your tests have run for two minutes and don't finish."))
    resultado = carpeta / "resultado.json"
    exigir(resultado.is_file(), "Tus pruebas no llegaron a correr:\n" + p.stdout[-1500:],
           "Your tests didn't get to run:\n" + p.stdout[-1500:])
    datos = json.loads(resultado.read_text(encoding="utf-8"))
    resultado.unlink()
    return datos["todas"], datos["mal"], p.stdout


def corto(nombre):
    return nombre.rsplit(".", 1)[-1]


def con_cambio(cambio=(), solo=""):
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "copia"
        copiar(carpeta, cambio)
        todas, mal, salida = correr(carpeta, solo)
        exigir(not (carpeta / "arreglos.db").exists(),
               "Tus pruebas abren arreglos.db, la base de trabajo. Mirá en setUp qué base recibe create_app.",
               "Your tests open arreglos.db, the working database. Look in setUp at which database create_app gets.")
    return todas, mal, salida


def revisar_original():
    todas, mal, salida = con_cambio()
    exigir(not mal, f"Sin ningún cambio, todas tienen que pasar. No pasa: {', '.join(map(corto, mal))}\n" + salida[-1500:],
           f"With no change, they all have to pass. This doesn't: {', '.join(map(corto, mal))}\n" + salida[-1500:])
    exigir(len(todas) >= 3, f"Hacen falta al menos tres pruebas que corran, y hay {len(todas)}.",
           f"At least three tests have to run, and there are {len(todas)}.")
    for prueba in todas:
        _, mal, _ = con_cambio(solo=prueba)
        exigir(not mal, f"{corto(prueba)} pasa con las demás y falla sola: depende de lo que deja otra.",
               f"{corto(prueba)} passes with the others and fails alone: it depends on what another one leaves.")


def revisar_cambios(observado):
    faltan = []
    for numero, cambio in CAMBIOS.items():
        _, mal, _ = con_cambio(cambio)
        observado[numero] = {corto(n) for n in mal}
        if numero == 4 and mal:
            faltan.append(di(
                f"el cambio {numero} no rompe nada para quien usa la aplicación, y falla {', '.join(map(corto, mal))}",
                f"change {numero} breaks nothing for whoever uses the application, and {', '.join(map(corto, mal))} fails"))
        if numero != 4 and not mal:
            faltan.append(di(f"el cambio {numero} rompe algo y ninguna prueba avisa",
                             f"change {numero} breaks something and no test warns"))
    exigir(not faltan, "; ".join(faltan) + ".", "; ".join(faltan) + ".")


def revisar_respuestas():
    _, mal, _ = con_cambio(RESPUESTAS["valido"])
    exigir(mal, "si un envío válido contestara 200 en lugar de 303, ninguna prueba avisaría.",
           "if a valid submission answered 200 instead of 303, no test would warn.")
    _, mal, _ = con_cambio(RESPUESTAS["rechazado"])
    exigir(mal, "si un envío rechazado contestara 200 en lugar de 422, ninguna prueba avisaría.",
           "if a rejected submission answered 200 instead of 422, no test would warn.")


def leer_nombres(texto):
    nombres = {corto(n.strip("«»\"'`")) for n in texto.replace(",", " ").split()}
    return set() if {n.lower().rstrip(".") for n in nombres} <= {"ninguna", "none"} else nombres


def revisar_tabla(observado):
    filas = {}
    for linea in (TRABAJO / "cambios.txt").read_text(encoding="utf-8-sig").splitlines():
        if linea.strip() and not linea.lstrip().startswith("#"):
            numero, *resto = [parte.strip() for parte in linea.split("|")]
            exigir(numero not in filas, f"cambios.txt: el cambio {numero} está dos veces.",
                   f"cambios.txt: change {numero} is there twice.")
            filas[numero] = resto
    for numero in CAMBIOS:
        fila = filas.get(str(numero), [])
        exigir(len(fila) >= 3 and all(fila[:3]), f"cambios.txt: falta completar el cambio {numero}.",
               f"cambios.txt: change {numero} isn't complete.")
        if numero in observado:
            exigir(leer_nombres(fila[2]) == observado[numero],
                   f"cambios.txt: en el cambio {numero}, «al final» no es lo que pasa ahora. Volvé a aplicarlo y corré tus pruebas.",
                   f"cambios.txt: in change {numero}, “at the end” isn't what happens now. Apply it again and run your tests.")


def revisar_base():
    antes = (TRABAJO / ".huella").read_text(encoding="utf-8")
    exigir(calcular_huella() == antes,
           "arreglos.db no es igual a la que dejó «preparar». Si no la cambiaste vos, la cambió una prueba.",
           "arreglos.db isn't the same as the one “preparar” left. If you didn't change it, a test did.")


def revisar():
    try:
        import flask  # noqa: F401
    except ImportError:
        raise Falla(di("Este Python no tiene Flask. Activá el entorno virtual y probá otra vez.",
                       "This Python doesn't have Flask. Activate the virtual environment and try again."))
    bien, observado = True, {}
    for nombre, parte in [
        (di("sin cambios, tus pruebas pasan, juntas y de a una", "with no change, your tests pass, together and one by one"), revisar_original),
        (di("avisan con lo que rompe y no con lo que no", "they warn about what breaks and not about what doesn't"), lambda: revisar_cambios(observado)),
        (di("miran también lo que contestó la aplicación", "they also look at what the application answered"), revisar_respuestas),
        (di("tu tabla", "your table"), lambda: revisar_tabla(observado)),
        (di("la base de trabajo no cambió", "the working database didn't change"), revisar_base),
    ]:
        try:
            parte()
            print(di("bien", "ok") + f"   {nombre}")
        except Falla as error:
            bien = False
            print(di("falta", "todo") + f"  {nombre}: {error}")
            if parte is revisar_original:
                break
    print(di("Todo coincide.", "Everything matches.") if bien else di("Todavía no.", "Not yet."))
    return 0 if bien else 1


def main(argumentos):
    orden, resto = (argumentos[0], argumentos[1:]) if argumentos else ("", [])
    if orden == "_correr":
        correr_aqui(*resto)
    elif orden == "preparar" and len(resto) <= 1:
        preparar(*(resto or ["es"]))
    elif orden == "huella" and not resto:
        leer_idioma()
        huella()
    elif orden == "cambio" and len(resto) == 1:
        leer_idioma()
        aplicar(*resto)
    elif orden == "revisar" and not resto:
        leer_idioma()
        return revisar()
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
