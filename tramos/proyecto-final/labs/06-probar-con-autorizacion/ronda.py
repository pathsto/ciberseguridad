"""Corre tus pruebas sobre una versión y anota la corrida en etapa-6.

Uso, desde la carpeta de tu proyecto:
     python3 ronda.py inicial                      la versión inicial, recién armada
     python3 ronda.py percha                       tu copia defendida
     python3 ronda.py ensayo --solo test_ALGO      otra copia, y una sola prueba
     python3 ronda.py inicial --pruebas ARCHIVO    otras pruebas que no sean etapa-6/pruebas.py

Cada prueba trabaja en un duplicado: la copia no cambia. Suma un renglón por prueba a
etapa-6/bitacora.csv y deja en etapa-6/registros lo que cada una escribió en los cinco registros.
"""
import argparse
import csv
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parent
ETAPA_1 = LAB.parent / "01-conocer-la-organizacion"
COLUMNAS = ("corrida", "version", "estado", "prueba", "desde", "hasta", "resultado", "detalle",
            "trazas")
ROTULOS = {"encontró": "ENCONTRÓ ", "nada": "nada     ", "no corrió": "NO CORRIÓ"}


class Problema(Exception):
    """Algo que quien corre esto tiene que arreglar antes de seguir."""


def cargar(archivo, nombre):
    ficha = importlib.util.spec_from_file_location(nombre, archivo)
    modulo = importlib.util.module_from_spec(ficha)
    ficha.loader.exec_module(modulo)
    return modulo


# --- Adentro del proceso que corre las pruebas ---

class Resultado(unittest.TestResult):
    def __init__(self, apoyo):
        super().__init__()
        self.apoyo, self.hubo = apoyo, {}

    def startTest(self, prueba):
        super().startTest(prueba)
        self.desde = self.apoyo.ahora()

    def anotar(self, prueba, resultado, detalle=""):
        nombre = prueba.id().rpartition(".")[2]
        if nombre not in self.hubo:
            self.hubo[nombre] = {"desde": self.desde, "resultado": resultado, "detalle": detalle}

    def terminar(self, prueba, error):
        if issubclass(error[0], self.apoyo.Hallazgo):
            return self.anotar(prueba, "encontró", str(error[1]))
        renglon = (str(error[1]).strip().splitlines() or [""])[-1]
        if not issubclass(error[0], self.apoyo.NoCorrio):
            renglon = f"{error[0].__name__}: {renglon}"
            if issubclass(error[0], AssertionError):
                renglon += ". Un hallazgo se declara con hallazgo_si"
        self.anotar(prueba, "no corrió", renglon)

    def addSuccess(self, prueba):
        if getattr(prueba, "miro", False):
            self.anotar(prueba, "nada")
        else:
            self.anotar(prueba, "no corrió", "terminó sin llegar a ningún hallazgo_si")

    def addFailure(self, prueba, error):
        self.terminar(prueba, error)

    def addError(self, prueba, error):
        self.terminar(prueba, error)

    def addSubTest(self, prueba, parte, error):
        if error:
            self.terminar(prueba, error)

    def addSkip(self, prueba, motivo):
        self.anotar(prueba, "no corrió", f"se saltó: {motivo}")

    def addExpectedFailure(self, prueba, error):
        self.terminar(prueba, error)

    def addUnexpectedSuccess(self, prueba):
        self.addSuccess(prueba)


def adentro(archivo, salida, solo):
    """Modo interno: corre las pruebas con la copia que diga PERCHA."""
    sys.path[:0] = [str(LAB), str(archivo.parent)]
    import apoyo

    resultado, rastros = Resultado(apoyo), {}
    modulo = cargar(archivo, archivo.stem)

    def con_rastro(prueba):
        """Junta los renglones antes de que se borre el duplicado."""
        limpiar = prueba.tearDown

        def tear_down():
            rastros[prueba.id().rpartition(".")[2]] = prueba.rastro()
            limpiar()
        prueba.tearDown = tear_down
        return prueba

    def sueltas(grupo):
        for cosa in grupo:
            yield from sueltas(cosa) if isinstance(cosa, unittest.TestSuite) else [cosa]
    for prueba in sueltas(unittest.TestLoader().loadTestsFromModule(modulo)):
        nombre = prueba.id().rpartition(".")[2]
        if solo and nombre != solo:
            continue
        if nombre in resultado.hubo:
            raise SystemExit(f"hay dos pruebas que se llaman {nombre}")
        (con_rastro(prueba) if isinstance(prueba, apoyo.Prueba) else prueba).run(resultado)
        resultado.hubo[nombre]["hasta"] = apoyo.ahora()
        resultado.hubo[nombre]["rastro"] = rastros.get(nombre, [])
    salida.write_text(json.dumps(resultado.hubo, ensure_ascii=False), "utf-8")


# --- Afuera ---

def correr(copia, archivo, solo=""):
    """{prueba: {desde, hasta, resultado, detalle, rastro}} de un archivo sobre una copia."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        salida = Path(tmp) / "hubo.json"
        entorno = {**os.environ, "PERCHA": str(copia), "PYTHONUTF8": "1",
                   "PYTHONDONTWRITEBYTECODE": "1"}
        hecho = subprocess.run([sys.executable, "-B", str(LAB / "ronda.py"), "--adentro",
                                str(archivo), str(salida), solo], env=entorno, timeout=900,
                               stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        if not salida.is_file():
            quejas = hecho.stderr.decode("utf-8", "replace").strip().splitlines()
            raise Problema(f"{archivo.name} no se pudo correr: {(quejas or ['sin mensaje'])[-1]}")
        return json.loads(salida.read_text("utf-8"))


def armar_inicial(destino, numero):
    sys.path.insert(0, str(ETAPA_1))
    import preparar
    return preparar.armar(numero, destino)


def numero_de(copia):
    return json.loads((copia / "conexion.json").read_text("utf-8")).get("numero", 27)


def estado_de(copia):
    """Con qué versión se corrió: el commit, o que no se puede saber."""
    def git(*args):
        if not shutil.which("git"):
            return None
        hecho = subprocess.run(["git", "-C", str(copia), *args], stdout=subprocess.PIPE,
                               stderr=subprocess.DEVNULL)
        return None if hecho.returncode else hecho.stdout.decode("utf-8", "replace").strip()
    commit = git("rev-parse", "--short", "HEAD")
    if not commit or not git("ls-files", "--", "conexion.json"):
        return "sin commit"
    # Los registros cambian con solo abrir la web: no cuentan como otra versión.
    otros = git("status", "--porcelain", "--", ".", ":!registros", ":!*.db*")
    return commit + (" con cambios sin guardar" if otros else "")


def separador(archivo):
    """Una planilla puede haberla guardado con punto y coma."""
    return ";" if ";" in archivo.read_text("utf-8-sig").partition("\n")[0] else ","


def leer_bitacora(entrega):
    archivo = entrega / "bitacora.csv"
    if not archivo.is_file():
        return []
    with open(archivo, encoding="utf-8-sig", newline="") as abierto:
        return list(csv.DictReader(abierto, delimiter=separador(archivo)))


def anotar(entrega, version, estado, hubo):
    """Suma la corrida a la bitácora y guarda su rastro. Devuelve su número."""
    corrida = 1 + max((int(f["corrida"]) for f in leer_bitacora(entrega)
                       if (f.get("corrida") or "").isdecimal()), default=0)
    archivo, nueva = entrega / "bitacora.csv", not (entrega / "bitacora.csv").is_file()
    renglones, corte = [], "," if nueva else separador(archivo)
    with open(archivo, "a", encoding="utf-8", newline="") as abierto:
        escribir = csv.writer(abierto, delimiter=corte, lineterminator="\n")
        if nueva:
            escribir.writerow(COLUMNAS)
        for prueba, h in hubo.items():
            trazas = dict.fromkeys(t for _, r in h["rastro"] for t in re.findall(
                r"(?:traza=|\"traza\": \"|,)([0-9a-f]{8})(?:\"|$)", r))
            escribir.writerow((corrida, version, estado, prueba, h["desde"], h["hasta"],
                               h["resultado"], h["detalle"], " ".join(trazas)))
            renglones += [f"{prueba} | {fuente} | {r}" for fuente, r in h["rastro"]]
    (entrega / "registros").mkdir(exist_ok=True)
    (entrega / f"registros/corrida-{corrida}.txt").write_text("\n".join(renglones) + "\n", "utf-8")
    return corrida


def mostrar(hubo):
    for prueba, h in hubo.items():
        print(f"{ROTULOS[h['resultado']]}  {prueba}" + (f": {h['detalle']}" if h["detalle"] else ""))


def main():
    pedido = argparse.ArgumentParser(description="Corre tus pruebas sobre una versión.")
    pedido.add_argument("version", help="inicial, o la carpeta de una copia, como percha")
    pedido.add_argument("--pruebas", default="etapa-6/pruebas.py", help="el archivo de pruebas")
    pedido.add_argument("--solo", default="", help="corre solo esa prueba")
    datos = pedido.parse_args()
    archivo, entrega = Path(datos.pruebas).resolve(), Path("etapa-6").resolve()
    if not entrega.is_dir():
        raise Problema("no está etapa-6. Corré esto desde la carpeta de tu proyecto")
    if not archivo.is_file():
        raise Problema(f"no está {datos.pruebas}")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        if datos.version == "inicial":
            propia = Path("percha/conexion.json")
            numero = numero_de(propia.parent) if propia.is_file() else 27
            copia, version = armar_inicial(Path(tmp) / "inicial", numero), "inicial"
            estado = f"número {numero}"
        else:
            copia = Path(datos.version).resolve()
            if not (copia / "conexion.json").is_file():
                raise Problema(f"{datos.version} no parece una copia del caso: no tiene conexion.json")
            version, estado = copia.name, estado_de(copia)
        hubo = correr(copia, archivo, datos.solo)
    if not hubo:
        raise Problema(f"no hay una prueba {datos.solo}" if datos.solo else
                       f"{datos.pruebas} no tiene ninguna función que empiece con test_")
    print(f"== {version} ({estado})")
    mostrar(hubo)
    print(f"Quedó anotada: corrida {anotar(entrega, version, estado, hubo)} de "
          "etapa-6/bitacora.csv")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--adentro"]:
        adentro(Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4])
    else:
        try:
            main()
        except (Problema, OSError, ValueError, subprocess.SubprocessError) as error:
            sys.exit(f"No se pudo: {error}")
