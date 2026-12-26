"""Lo que comparten los programas de esta etapa. Reutiliza los verificadores de las etapas 1, 3 y 4."""
import contextlib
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
LABS = LAB.parent
NOTICIAS = ("modelo", "persona", "deposito", "copias")


class Problema(Exception):
    """Algo que quien corre esto tiene que arreglar antes de seguir."""


def _cargar(nombre, carpeta, archivo="comprobar.py"):
    """Carga un programa de otra etapa con su propio nombre: varios se llaman igual."""
    ficha = importlib.util.spec_from_file_location(nombre, LABS / carpeta / archivo)
    modulo = importlib.util.module_from_spec(ficha)
    ficha.loader.exec_module(modulo)
    return modulo


def _etapa_4():
    # Su comprobar.py importa correr.py, que está al lado.
    sys.path.insert(0, str(LABS / "04-ponerle-limites-al-agente"))
    return _cargar("etapa_4", "04-ponerle-limites-al-agente")


etapa_1 = _cargar("etapa_1", "01-conocer-la-organizacion")
etapa_3 = _cargar("etapa_3", "03-defender-los-sistemas")
etapa_4 = _etapa_4()


def es_copia(carpeta):
    carpeta = Path(carpeta).resolve()
    if not (carpeta / "conexion.json").is_file():
        raise Problema(f"{carpeta.name} no parece una copia del caso: no tiene conexion.json")
    return carpeta


def git(carpeta, *args):
    """Lo que contesta Git, o None si no hay Git, si no es un repositorio o si dice que no."""
    if not shutil.which("git"):
        return None
    hecho = subprocess.run(["git", "-C", str(carpeta), "-c", "core.quotePath=false", *args],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return None if hecho.returncode else hecho.stdout.decode("utf-8", "replace")


# --- Correr cada grupo de pruebas. Todos trabajan sobre duplicados ---

def uso_normal(copia):
    """[(tarea, "" o qué pasó)] de las diez tareas."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        duplicado = Path(tmp) / "percha"
        shutil.copytree(copia, duplicado, ignore=shutil.ignore_patterns(".git", "*-shm"))
        archivo = duplicado / "conexion.json"
        conexion = json.loads(archivo.read_text("utf-8"))
        conexion["web"] = f"http://127.0.0.1:{etapa_1.puerto_libre()}"
        archivo.write_text(json.dumps(conexion), "utf-8")
        hecho = subprocess.run(
            [sys.executable, "-X", "utf8", "-B",
             str(LABS / "01-conocer-la-organizacion/organizacion/uso_normal.py"), "--levantar",
             "--carpeta", str(duplicado)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            timeout=300).stdout.decode("utf-8", "replace")
    tareas = re.findall(r"(?m)^(bien|FALLA) +(.+)$", hecho)
    if not tareas:
        return [("las diez tareas", hecho.strip().splitlines()[-1] if hecho.strip() else "no corrió")]
    return [(texto, "") if como == "bien" else tuple(texto.partition(": ")[::2])
            for como, texto in tareas]


def _json_de(programa, archivo, que):
    try:
        quejas = programa.communicate(timeout=600)[1]
    except subprocess.TimeoutExpired:
        raise Problema(f"{que} tardó más de diez minutos") from None
    finally:
        programa.kill()
        programa.wait()
    if not archivo.is_file():
        raise Problema(f"{que} no se pudo correr: "
                       + (quejas.strip().splitlines() or ["sin mensaje"])[-1])
    return json.loads(archivo.read_text("utf-8"))


def _pruebas(hubo, que):
    if hubo["problemas"]:
        raise Problema(f"{que} no carga: {hubo['problemas'][0]}")
    return [(i.rpartition(".")[2], "" if como == "bien" else motivo or como)
            for i, (como, motivo) in hubo["pruebas"].items()]


def pruebas_de_la_3(copia, carpeta):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        salida = Path(tmp) / "3.json"
        return _pruebas(_json_de(etapa_3.lanzar(carpeta, copia, salida), salida,
                                 "etapa-3/pruebas.py"), "etapa-3/pruebas.py")


def pruebas_de_la_5(copia, carpeta):
    """Solo los archivos que empiezan con «pruebas»: los otros .py de la entrega no son pruebas."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        salida = Path(tmp) / "5.json"
        entorno = {**os.environ, "PERCHA": str(copia), "PYTHONUTF8": "1",
                   "PYTHONDONTWRITEBYTECODE": "1"}
        programa = subprocess.Popen(
            [sys.executable, "-B", str(LAB / "apoyo.py"), str(carpeta), str(salida)], env=entorno,
            text=True, encoding="utf-8", errors="replace", stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE)
        return _pruebas(_json_de(programa, salida, "etapa-5/pruebas.py"), "etapa-5/pruebas.py")


def guiones_de_la_4(copia, carpeta):
    casos, faltas = etapa_4.casos_propios(carpeta)
    hubo = [("tus guiones", f) for f in faltas]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        banco = etapa_4.Banco(copia, tmp)
        for caso in [*etapa_4.casos_de_la_etapa(), *casos]:
            faltan = banco.faltas(caso)
            # Si el agente se cortó, el mensaje trae todo el error de Python: alcanza con el final.
            hubo.append((caso.nombre, "; ".join(f.strip().splitlines()[-1] for f in faltan)))
        try:
            faltan = etapa_4.aprobaciones(banco)
        except etapa_4.Problema as error:
            faltan = [str(error).strip().splitlines()[-1]]
        hubo.append(("aprobaciones", "; ".join(faltan)))
    return hubo


def _correr(carpeta, salida):
    """Modo interno: corre las pruebas de esta etapa con la copia que diga PERCHA."""
    sys.path[:0] = [str(carpeta), str(LABS / "03-defender-los-sistemas")]
    resultado, cargador = etapa_3.Resultado(), unittest.TestLoader()
    for archivo in sorted(carpeta.glob("pruebas*.py")):
        cargador.loadTestsFromName(archivo.stem).run(resultado)
    problemas = [str(e).strip().splitlines()[-1] for e in cargador.errors]
    salida.write_text(json.dumps({"pruebas": resultado.hubo, "problemas": problemas}), "utf-8")


@contextlib.contextmanager
def explicar():
    """Termina con una frase y no con el error de Python."""
    try:
        yield
    except (Problema, etapa_4.Problema, ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"No se pudo: {error}")


if __name__ == "__main__":
    _correr(Path(sys.argv[1]), Path(sys.argv[2]))
