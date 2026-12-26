"""Revisa la entrega de la etapa 3: el uso normal, cada prueba antes y después, y la restauración.

Uso: python3 comprobar.py TU_COPIA TU_ENTREGA
Corre tus pruebas dos veces: en una versión inicial recién armada, donde tienen que fallar, y en
tu copia, donde tienen que pasar. No juzga si elegiste bien: eso se valida con la lista.
"""
import importlib.util
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parent
ETAPA_1 = LAB.parent / "01-conocer-la-organizacion"
GRUPOS = (("cuentas y permisos", r"cuenta|permiso|account|permission"),
          ("aplicación web", r"\bweb"),
          ("base y copias", r"\bbase|copia|database|backup"),
          ("secretos y cifrado", r"secret|cifrad|encrypt"),
          ("red", r"\bred\b|\bnetwork"))


def de_la_etapa_1(nombre):
    """Carga un programa del laboratorio de la etapa 1 sin confundirlo con los de este."""
    ficha = importlib.util.spec_from_file_location(f"etapa_1_{nombre}", ETAPA_1 / f"{nombre}.py")
    modulo = importlib.util.module_from_spec(ficha)
    ficha.loader.exec_module(modulo)
    return modulo


# --- Correr las pruebas de la entrega, en un proceso aparte ---

class Resultado(unittest.TestResult):
    """Anota cómo terminó cada prueba: bien, falla (un assert) o error (otra cosa)."""

    def __init__(self):
        super().__init__()
        self.hubo = {}

    def anotar(self, prueba, como, motivo=""):
        if self.hubo.get(prueba.id(), ["bien"])[0] == "bien":
            self.hubo[prueba.id()] = [como, motivo]

    def excepcion(self, prueba, error):
        falla = issubclass(error[0], self.fallas(prueba))
        texto = str(error[1]).strip().splitlines() or [""]
        self.anotar(prueba, "falla" if falla else "error", f"{error[0].__name__}: {texto[0]}")

    @staticmethod
    def fallas(prueba):
        return getattr(prueba, "failureException", AssertionError)

    def addSuccess(self, prueba):
        self.anotar(prueba, "bien")

    def addFailure(self, prueba, error):
        self.excepcion(prueba, error)

    def addError(self, prueba, error):
        self.excepcion(prueba, error)

    def addSubTest(self, prueba, parte, error):
        if error:
            self.excepcion(prueba, error)

    def addSkip(self, prueba, motivo):
        self.anotar(prueba, "error", f"se saltó: {motivo}")

    def addExpectedFailure(self, prueba, error):
        self.anotar(prueba, "error", "está marcada como falla esperada")

    def addUnexpectedSuccess(self, prueba):
        self.anotar(prueba, "error", "está marcada como falla esperada")


def correr_pruebas(entrega, salida):
    """Modo interno: corre las pruebas de la entrega con la copia que diga PERCHA."""
    sys.path[:0] = [str(entrega), str(LAB)]     # caso.py: primero el de la entrega
    from caso import Caso, Visita, cookie_vieja

    class SecretoViejo(Caso):
        def test_secreto(self):
            visita = Visita(self.conexion)
            visita.cookies["sesion"] = cookie_vieja("olga")
            self.assertNotEqual(visita.pedir("GET", "/informe")[0], 200)

    resultado = Resultado()
    cargador = unittest.TestLoader()
    for archivo in sorted(entrega.glob("*.py")):
        if archivo.name not in ("caso.py", "comparar.py"):
            cargador.loadTestsFromName(archivo.stem).run(resultado)
    problemas = [str(e).strip().splitlines()[-1] for e in cargador.errors]
    propio = Resultado()
    cargador.loadTestsFromTestCase(SecretoViejo).run(propio)
    salida.write_text(json.dumps({
        "pruebas": resultado.hubo, "problemas": problemas,
        "secreto": [r[0] for r in propio.hubo.values()]}), "utf-8")


def lanzar(entrega, percha, salida):
    entorno = {**os.environ, "PERCHA": str(percha), "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.Popen([sys.executable, "-B", str(LAB / "comprobar.py"), "--correr",
                             str(entrega), str(salida)], env=entorno, text=True, encoding="utf-8",
                            errors="replace", stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def antes_y_despues(copia, entrega, tmp):
    """Los resultados en la versión inicial y en la copia. Las dos corridas van a la vez."""
    numero = json.loads((copia / "conexion.json").read_text("utf-8")).get("numero", 27)
    inicial = de_la_etapa_1("preparar").armar(numero, tmp / "inicial")
    corridas = [(lanzar(entrega, percha, tmp / f"{nombre}.json"), tmp / f"{nombre}.json")
                for nombre, percha in (("antes", inicial), ("despues", copia))]
    salidas = []
    try:
        for programa, archivo in corridas:
            quejas = programa.communicate(timeout=600)[1]
            if not archivo.is_file():
                raise ValueError("tus pruebas no se pudieron correr: "
                                 + (quejas.strip().splitlines() or ["sin mensaje"])[-1])
            salidas.append(json.loads(archivo.read_text("utf-8")))
    except subprocess.TimeoutExpired:
        raise ValueError("tus pruebas tardaron más de diez minutos") from None
    finally:
        for programa, _ in corridas:
            programa.kill()
            programa.wait()
    return salidas


# --- La entrega ---

def grupo_de(texto):
    llano = unicodedata.normalize("NFD", texto.casefold())
    llano = "".join(c for c in llano if not unicodedata.combining(c))
    return next((nombre for nombre, patron in GRUPOS if re.search(patron, llano)), None)


def dentro(carpeta, nombre):
    """El archivo de la entrega que nombra una celda, o None."""
    nombre = nombre.replace("\\", "/").strip("` ").removeprefix(f"{carpeta.name}/")
    ruta = (carpeta / nombre).resolve()
    return ruta if nombre and ruta.is_relative_to(carpeta) and ruta.is_file() else None


def revisar_prueba(celda, antes, despues, carpeta):
    """(nombre, faltas, aviso) de la prueba que nombra una fila."""
    hallado = re.search(r"(?:\w+\.)*test\w*", celda.replace(".py", ""))
    archivo = dentro(carpeta, celda)
    if archivo and archivo.suffix != ".py":
        if not archivo.read_bytes().strip():
            return celda, [f"{celda} está vacío"], ""
        return celda, [], (f"{celda}: es la salida de una prueba que no puedo correr. Fijate que "
                           "muestre el antes y el después")
    if not hallado:
        return celda, [f"«{celda}» no nombra una prueba, como test_prestamo_ajeno, ni un archivo "
                       "de tu entrega"], ""
    nombre = hallado[0]
    ids = [i for i in despues["pruebas"] if f".{i}".endswith(f".{nombre}")]
    if not ids:
        return nombre, [f"no encuentro la prueba {nombre} en tu entrega"], ""
    faltas = []
    for i in ids:
        como, motivo = antes["pruebas"].get(i, ["error", "no corrió"])
        if como == "bien":
            faltas.append(f"{nombre} pasa en la versión inicial: todavía no comprueba esta defensa")
        elif como == "error":
            faltas.append(f"{nombre}, en la versión inicial, se cortó antes de comprobar ({motivo}). "
                          "Tiene que fallar en un assert")
        como, motivo = despues["pruebas"][i]
        if como != "bien":
            faltas.append(f"{nombre} no pasa en tu copia ({motivo})")
    return nombre, faltas, ""


def revisar_decision(nombre, carpeta, leer):
    archivo = dentro(carpeta, nombre)
    if archivo is None:
        return [f"no encuentro la decisión «{nombre}»"]
    partes = re.split(r"(?m)^#+[ \t]*(\d)\b.*$", leer(archivo))
    escritas = {n for n, texto in zip(partes[1::2], partes[2::2]) if re.search(r"\w", texto)}
    return [f"{nombre}: la parte {n} está vacía o le falta el título numerado, «## {n}. …»"
            for n in "1234" if n not in escritas]


def revisar_commit(celda, carpeta):
    """Si hay Git y la celda trae identificadores, tienen que existir."""
    if not shutil.which("git"):
        return []

    def git(*args):
        return subprocess.run(["git", "-C", str(carpeta), *args], stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL).returncode == 0
    if not git("rev-parse", "--verify", "HEAD"):
        return []
    return [f"no encuentro el commit {c} en tu repositorio"
            for c in re.findall(r"\b[0-9a-f]{7,40}\b", celda.lower())
            if not git("cat-file", "-e", c + "^{commit}")]


def restaurar(copia, tmp):
    """Hace una copia con la web cerrada, la lleva a una carpeta vacía y la compara."""
    from comparar import comparar
    duplicado, vacia = tmp / "duplicado", tmp / "restaurada"
    shutil.copytree(copia, duplicado, ignore=shutil.ignore_patterns(".git", "*-shm"))
    vacia.mkdir()
    conexion = json.loads((duplicado / "conexion.json").read_text("utf-8"))

    def correr(clave, *args):
        hecho = subprocess.run([sys.executable, "-B", *conexion[clave], *args], cwd=duplicado,
                               text=True, encoding="utf-8", stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, timeout=60)
        if hecho.returncode:
            raise ValueError(f"{' '.join(conexion[clave])} terminó mal: {hecho.stdout.strip()}")
        return hecho.stdout
    # Si la web de la copia está abierta, sus últimos cambios pasan primero al archivo principal.
    base = sqlite3.connect(duplicado / conexion["base"])
    base.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchall()
    base.close()
    correr("copiar")
    archivo = max((a for a in (duplicado / conexion["copias"]).iterdir()
                   if a.is_file() and a.suffix != ".py"), key=lambda a: a.stat().st_mtime_ns)
    if conexion["abrir_copia"]:
        archivo = duplicado / correr("abrir_copia", str(archivo)).strip().splitlines()[-1]
    shutil.copyfile(archivo, vacia / "base.db")
    renglones, mal = comparar(duplicado / conexion["base"], vacia / "base.db")
    return [f"una copia hecha con la web cerrada no coincide con la base: {renglones[-1]}"] if mal else []


def revisar(copia, carpeta, tmp, base):
    faltas, avisos, grupos, usadas = [], [], set(), set()
    entrega = base.Entrega(copia, carpeta)
    columnas = ("defensa", "grupo", "prueba", "antes", "despues", "commit", "decision")
    filas = entrega.tabla("pruebas.csv", columnas)
    entrega.completas("pruebas.csv", filas, columnas)
    faltas += entrega.faltas

    print("\nTus pruebas, en la versión inicial y en tu copia:", flush=True)
    antes, despues = antes_y_despues(copia, carpeta, tmp)
    faltas += [f"tus pruebas no cargan: {p}" for p in despues["problemas"]]
    buenas = 0
    for renglon, fila in filas:
        if not fila["prueba"]:
            continue
        nombre, malas, aviso = revisar_prueba(fila["prueba"], antes, despues, carpeta)
        if nombre in usadas:
            malas.append(f"{nombre} ya está en otra fila: cada defensa lleva su prueba")
        usadas.add(nombre)
        grupo = grupo_de(fila["grupo"])
        if grupo is None:
            malas.append(f"no conozco el grupo «{fila['grupo']}». Son: "
                         + "; ".join(n for n, _ in GRUPOS))
        if fila["decision"]:
            malas += revisar_decision(fila["decision"], carpeta, base.leer)
        malas += revisar_commit(fila["commit"], carpeta)
        faltas += [f"pruebas.csv, renglón {renglon}: {m}" for m in malas]
        if aviso:
            avisos.append(aviso)
        if not malas:
            buenas += 1
            grupos.add(grupo)
            print(f"bien  {nombre}" + (": no la corrí" if aviso else ": falla antes y pasa después"))
        else:
            print(f"FALLA {nombre}")
    if buenas < 6 or len(grupos) < 4:
        faltas.append(f"hay {buenas} defensas comprobadas de {len(grupos)} grupos: hacen falta 6 de 4")

    entrega.faltas = []
    if (carpeta / "sin-comprobar.csv").is_file() and len(
            base.leer(carpeta / "sin-comprobar.csv").strip().splitlines()) > 1:
        otras = ("configuracion", "prueba_que_falta", "por_que")
        entrega.completas("sin-comprobar.csv", entrega.tabla("sin-comprobar.csv", otras), otras)
        faltas += entrega.faltas

    archivo = carpeta / "restauracion.txt"
    texto = base.leer(archivo) if archivo.is_file() else ""
    finales = re.findall(r"NO COINCIDE|Coinciden las \d+ tablas", texto)
    if not texto.strip():
        faltas.append("falta restauracion.txt, con la salida de comparar.py")
    elif not finales:
        avisos.append("restauracion.txt no trae la salida de comparar.py: fijate que muestre que "
                      "los datos coinciden")
    elif finales[-1] == "NO COINCIDE":
        faltas.append("restauracion.txt termina en una comparación que no coincide")
    faltas += restaurar(copia, tmp)

    if despues["secreto"] != ["bien"]:
        avisos.append("el secreto viejo todavía abre una sesión: tu plan tiene que decir quién "
                      "acepta dejarlo y hasta cuándo")
    return faltas, avisos


def main(args):
    if args[:1] == ["--correr"]:
        return correr_pruebas(Path(args[1]), Path(args[2]))
    if len(args) != 2:
        sys.exit(__doc__)
    copia, carpeta = (Path(a).resolve() for a in args)
    if not (copia / "conexion.json").is_file():
        sys.exit(f"{args[0]} no parece una copia del caso: no tiene conexion.json.")
    if not carpeta.is_dir():
        sys.exit(f"No existe la carpeta {args[1]}.")
    base = de_la_etapa_1("comprobar")
    print("Uso normal, sobre un duplicado de tu copia:", flush=True)
    anda = base.uso_normal(copia)
    avisos = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        try:
            faltas, avisos = revisar(copia, carpeta, Path(tmp), base)
        except (ValueError, OSError, subprocess.SubprocessError) as error:
            faltas = [str(error)]
    print("\nTu entrega:")
    for falta in faltas:
        print(f"FALLA {falta}")
    for aviso in avisos:
        print(f"mirá  {aviso}")
    if not faltas and anda:
        print("bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.")
    sys.exit(0 if anda and not faltas else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
