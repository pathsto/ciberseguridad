"""Revisa la entrega de la etapa 1: que el uso normal pase y que las piezas encajen entre sí.

Uso: python3 comprobar.py TU_COPIA TU_ENTREGA
No juzga lo que escribiste: eso se valida con la lista de la práctica.
"""
import csv
import io
import json
import random
import re
import shutil
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
SI, NO = {"si", "sí", "yes", "y", "s"}, {"no", "n"}


def leer(archivo):
    datos = archivo.read_bytes()
    try:
        return datos.decode("utf-8-sig")
    except UnicodeDecodeError:
        return datos.decode("cp1252", "replace")


class Entrega:
    def __init__(self, copia, carpeta):
        self.copia, self.carpeta, self.faltas = copia, carpeta, []

    def tabla(self, nombre, columnas):
        """Las filas de un CSV, separado con coma, punto y coma o tabulador."""
        archivo = self.carpeta / nombre
        if not archivo.is_file():
            self.faltas.append(f"no está {nombre}")
            return []
        texto = leer(archivo).strip("\r\n")
        encabezado = texto.partition("\n")[0]
        separador = max(",;\t", key=encabezado.count)
        filas = []
        lector = csv.DictReader(io.StringIO(texto), delimiter=separador, skipinitialspace=True)
        lector.fieldnames = [(c or "").strip().lower() for c in lector.fieldnames or []]
        faltan = [c for c in columnas if c not in lector.fieldnames]
        if faltan:
            self.faltas.append(f"a {nombre} le faltan las columnas {', '.join(faltan)}")
            return []
        for fila in lector:
            if None in fila:
                self.faltas.append(f"{nombre}, renglón {lector.line_num}: hay más celdas que "
                                   "columnas. Un texto con comas va entre comillas dobles")
            limpia = {c: (fila[c] or "").strip() for c in columnas}
            if any(limpia.values()):
                filas.append((lector.line_num, limpia))
        if not filas:
            self.faltas.append(f"{nombre} no tiene filas")
        return filas

    def completas(self, nombre, filas, columnas):
        for renglon, fila in filas:
            vacias = [c for c in columnas if not fila[c]]
            if vacias:
                self.faltas.append(f"{nombre}, renglón {renglon}: falta {', '.join(vacias)}")

    def evidencias(self, nombre, filas):
        """Cada evidencia empieza con un archivo de la copia o de la entrega."""
        for renglon, fila in filas:
            texto = fila["evidencia"].replace("\\", "/").replace("`", "")
            # «web/permisos.py: ROLES», y también «web/permisos.py, línea 7» o «web/permisos.py».
            posibles = {texto.split(":")[0].strip(), re.split(r"[\s,;:]", texto.strip())[0]}
            if texto and not any(self.esta(raiz, archivo) for archivo in posibles
                                 for raiz in (self.copia, self.carpeta)):
                self.faltas.append(f"{nombre}, renglón {renglon}: no encuentro el archivo de "
                                   f"«{texto}» ni en la copia ni en la entrega")

    @staticmethod
    def esta(raiz, archivo):
        ruta = (raiz / archivo).resolve()
        return bool(archivo) and ruta != raiz and ruta.is_relative_to(raiz) and ruta.exists()

    def inventario(self):
        columnas = ("id", "que_es", "quien_responde", "datos_sensibles", "si_se_pierde", "evidencia")
        filas = self.tabla("inventario.csv", columnas)
        self.completas("inventario.csv", filas, columnas)
        self.evidencias("inventario.csv", filas)
        nombres = [fila["id"].casefold() for _, fila in filas]
        for repetido in sorted({n for n in nombres if n and nombres.count(n) > 1}):
            self.faltas.append(f"inventario.csv: el id «{repetido}» está repetido")
        return set(nombres)

    def flechas(self, inventario):
        columnas = ("desde", "hacia", "que_lleva", "limite")
        filas = self.tabla("flechas.csv", columnas)
        self.completas("flechas.csv", filas, columnas)
        for renglon, fila in filas:
            for punta in (fila["desde"], fila["hacia"]):
                if punta and inventario and punta.casefold() not in inventario:
                    self.faltas.append(f"flechas.csv, renglón {renglon}: «{punta}» no está en el "
                                       "inventario")
        if filas and all(fila["limite"].casefold() in NO for _, fila in filas):
            self.faltas.append("flechas.csv: ninguna flecha cruza un límite de confianza")

    def accesos(self):
        columnas = ("quien", "que_hace", "puede", "evidencia")
        filas = self.tabla("accesos.csv", columnas)
        self.completas("accesos.csv", filas, columnas)
        self.evidencias("accesos.csv", filas)
        valores = [fila["puede"].casefold() for _, fila in filas]
        for (renglon, _), valor in zip(filas, valores):
            if valor and valor not in SI | NO:
                self.faltas.append(f"accesos.csv, renglón {renglon}: en «puede» va si o no. Lo que "
                                   "no probaste va en no-se-sabe.md")
        if filas and len(filas) < 12:
            self.faltas.append(f"accesos.csv tiene {len(filas)} filas: la práctica pide 12")
        if filas and not NO & set(valores):
            self.faltas.append("accesos.csv: falta algo que una cuenta no pueda hacer")

    def acuerdo(self):
        archivo = self.carpeta / "acuerdo.md"
        if not archivo.is_file():
            self.faltas.append("no está acuerdo.md")
            return
        partes = re.split(r"(?m)^#+[ \t]*(\d)\b.*$", leer(archivo))
        secciones = {}
        for numero, texto in zip(partes[1::2], partes[2::2]):
            secciones[numero] = secciones.get(numero, "") + texto
        for numero in "1234567":
            if not re.search(r"\w", secciones.get(numero, "")):
                self.faltas.append(f"acuerdo.md: la parte {numero} está vacía o le falta el título "
                                   f"numerado, «## {numero}. …»")

    def pendientes(self):
        archivo = self.carpeta / "no-se-sabe.md"
        texto = leer(archivo) if archivo.is_file() else ""
        if not any(re.search(r"\w", r) for r in texto.splitlines() if not r.startswith("#")):
            self.faltas.append("no-se-sabe.md: falta anotar algo que todavía no se sabe")


# Fuera de los que reparte el sistema, para que nadie reciba uno por casualidad. Van de a dos: el par
# es para la web y el que sigue queda tomado por quien lo pidió, hasta que ese programa termina.
PUERTOS = range(20000, 30000, 2)
_tomados = []


def puerto_libre():
    """Un puerto para la web de un duplicado, que ninguna otra prueba recibe mientras tanto."""
    for puerto in random.SystemRandom().sample(PUERTOS, len(PUERTOS)):
        guarda = socket.socket()
        try:
            guarda.bind(("127.0.0.1", puerto + 1))
            with socket.socket() as prueba:
                prueba.bind(("127.0.0.1", puerto))
        except OSError:
            guarda.close()
            continue
        _tomados.append(guarda)
        return puerto
    raise OSError("no encontré ningún puerto libre en esta computadora")


def uso_normal(copia):
    """Corre las diez tareas sobre un duplicado, en otro puerto. La copia no cambia."""
    with tempfile.TemporaryDirectory() as tmp:
        duplicado = Path(tmp) / "copia"
        shutil.copytree(copia, duplicado, ignore=shutil.ignore_patterns(".git", "*-shm"))
        conexion = json.loads((duplicado / "conexion.json").read_text("utf-8"))
        conexion["web"] = f"http://127.0.0.1:{puerto_libre()}"
        (duplicado / "conexion.json").write_text(json.dumps(conexion), "utf-8")
        return subprocess.run([sys.executable, "-X", "utf8", "-B",
                               str(LAB / "organizacion/uso_normal.py"),
                               "--levantar", "--carpeta", str(duplicado)]).returncode == 0


def main(args):
    if len(args) != 2:
        sys.exit(__doc__)
    copia, carpeta = (Path(a).resolve() for a in args)
    if not (copia / "conexion.json").is_file():
        sys.exit(f"{args[0]} no parece una copia del caso: no tiene conexion.json.")
    if not carpeta.is_dir():
        sys.exit(f"No existe la carpeta {args[1]}.")
    print("Uso normal, sobre un duplicado de tu copia:", flush=True)
    anda = uso_normal(copia)
    entrega = Entrega(copia, carpeta)
    entrega.flechas(entrega.inventario())
    entrega.accesos()
    entrega.acuerdo()
    entrega.pendientes()
    print("\nTu entrega:")
    for falta in entrega.faltas:
        print(f"FALLA {falta}")
    if not entrega.faltas:
        print("bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.")
    sys.exit(0 if anda and not entrega.faltas else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
