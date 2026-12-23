#!/usr/bin/env python3
"""Maneja dos consolas de PostgreSQL a la vez, en una base temporal aparte.

comprobar [archivo]  prueba las correcciones de trabajo/, o una sola
transcribir <dir>    escribe ahí las transcripciones de los guiones
"""
import os
import pty
import re
import select
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ARCHIVOS = ("1-condicion.sql", "2-bloqueo.sql")
ESPERA = 15  # segundos: pasado ese tiempo, algo anda mal


class Falla(Exception):
    """Algo que quien estudia puede corregir."""


def terminar(aviso):
    """No se pudo probar: no es que la corrección esté mal."""
    print(aviso, file=sys.stderr)
    sys.exit(2)


def base(*orden):
    """Corre base.sh y devuelve lo que muestra."""
    hecho = subprocess.run(["bash", "base.sh", *orden], capture_output=True, text=True)
    if hecho.returncode:
        terminar(hecho.stderr.strip() or f"base.sh {orden[0]} terminó con error")
    return hecho.stdout


def trabada(ventana):
    """¿Esa ventana está esperando que otra termine?"""
    consulta = (
        "SELECT count(*) FROM pg_stat_activity WHERE cardinality(pg_blocking_pids(pid)) > 0"
        f" AND application_name = '{ventana}'"
    )
    return base("consola", "Z", "-Atc", consulta).strip() == "1"


class Ventana:
    """Una consola psql en una terminal propia, como si alguien escribiera."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.fin = re.compile(rf"(?:^|\n){nombre}([*!?]?)> $")
        self.texto = ""
        self.proceso, self.terminal = pty.fork()
        if self.proceso == 0:
            # -n: sin edición de línea, para que la salida no traiga códigos.
            os.execvp("bash", ["bash", "base.sh", "consola", nombre, "-n"])
        self.leer()

    def recibir(self, segundos):
        if select.select([self.terminal], [], [], segundos)[0]:
            try:
                nuevo = os.read(self.terminal, 65536)
            except OSError:
                nuevo = b""
            if not nuevo:
                raise Falla("la consola se cerró")
            self.texto += nuevo.decode("utf-8", "replace").replace("\r", "")

    def leer(self):
        """Espera a que vuelva el prompt. Devuelve lo que salió."""
        limite = time.monotonic() + ESPERA
        while not self.fin.search(self.texto):
            if time.monotonic() > limite:
                raise Falla(f"la ventana {self.nombre} no respondió en {ESPERA} segundos")
            self.recibir(0.2)
        salida, self.texto = self.texto, ""
        self.estado = self.fin.search(salida).group(1)
        return salida[: self.fin.search(salida).start()].strip("\n")

    def mandar(self, linea):
        os.write(self.terminal, (linea + "\n").encode())

    def quedo_esperando(self):
        """True si la instrucción quedó trabada; False si ya respondió."""
        limite = time.monotonic() + ESPERA
        while time.monotonic() < limite:
            self.recibir(0.1)
            if self.fin.search(self.texto):
                return False
            if trabada(self.nombre):
                return True
        raise Falla(f"la ventana {self.nombre} ni respondió ni quedó esperando")

    def correr(self, linea):
        """Manda una línea y devuelve la respuesta, sin el eco de lo escrito."""
        self.mandar(linea)
        return self.leer().partition("\n")[2]

    def cerrar(self):
        os.kill(self.proceso, signal.SIGKILL)
        os.waitpid(self.proceso, 0)
        os.close(self.terminal)


# --- Las transcripciones guardadas -------------------------------------------

LEER = "SELECT disponibles FROM equipos WHERE id = 1;"
RESERVAR = "SELECT disponibles FROM equipos WHERE id = 1 FOR UPDATE;"
DESCONTAR = "UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1;"
ESCRIBIR_CERO = "UPDATE equipos SET disponibles = 0 WHERE id = 1;"
CONDICION = "UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1 AND disponibles > 0;"
EMA = "INSERT INTO prestamos VALUES (1, 'Ema');"
CIRO = "INSERT INTO prestamos VALUES (1, 'Ciro');"
FINAL = [("A", LEER), ("A", "SELECT * FROM prestamos;")]
CONTAR = "SELECT count(*) FROM anotados WHERE salida = 1;"
VER_ANOTADOS = "SELECT persona FROM anotados WHERE salida = 1 FOR UPDATE;"
VER_CUPO = "SELECT cupo FROM salidas WHERE id = 1 FOR UPDATE;"
ANOTAR = "INSERT INTO anotados SELECT 1, '{}' WHERE (SELECT count(*) FROM anotados WHERE salida = 1) < 3;"
EMA_VA = "INSERT INTO anotados VALUES (1, 'Ema');"
CIRO_VA = "INSERT INTO anotados VALUES (1, 'Ciro');"

CUERDAS = "SELECT disponibles FROM equipos WHERE id = 3"
MENOS_UNA = "UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 3;"
CASCOS = "UPDATE equipos SET disponibles = disponibles - 4 WHERE id = 2 AND disponibles >= 4;"

GUIONES = {
    "lectura-1": [
        ("A", "BEGIN;"), ("A", CUERDAS + ";"), ("A", MENOS_UNA), ("A", CUERDAS + ";"),
        ("B", "BEGIN;"), ("B", CUERDAS + ";"), ("A", "COMMIT;"),
        ("B", CUERDAS + ";"), ("B", "COMMIT;"),
    ],
    "lectura-2": [
        ("A", "BEGIN;"), ("A", CASCOS), ("B", "BEGIN;"), ("B", CASCOS), ("A", "COMMIT;"),
        ("B", "SELECT disponibles FROM equipos WHERE id = 2;"), ("B", "ROLLBACK;"),
    ],
    "lectura-3": [
        ("A", "BEGIN;"), ("A", CUERDAS + " FOR UPDATE;"), ("B", "BEGIN;"),
        ("B", CUERDAS + " FOR UPDATE;"), ("A", MENOS_UNA), ("A", "COMMIT;"), ("B", "ROLLBACK;"),
    ],
    "1-falla": [
        ("A", "BEGIN;"), ("A", LEER), ("B", "BEGIN;"), ("B", LEER),
        ("A", DESCONTAR), ("A", LEER), ("B", LEER), ("A", EMA),
        ("B", DESCONTAR), ("A", "COMMIT;"), ("B", LEER), ("B", CIRO), ("B", "COMMIT;"), *FINAL,
    ],
    "2-numero-calculado": [
        ("A", "BEGIN;"), ("A", LEER), ("B", "BEGIN;"), ("B", LEER),
        ("A", ESCRIBIR_CERO), ("A", LEER), ("B", LEER), ("A", EMA),
        ("B", ESCRIBIR_CERO), ("A", "COMMIT;"), ("B", LEER), ("B", CIRO), ("B", "COMMIT;"), *FINAL,
    ],
    "3-condicion": [
        ("A", "BEGIN;"), ("A", LEER), ("B", "BEGIN;"), ("B", LEER),
        ("A", CONDICION), ("B", CONDICION), ("A", EMA), ("A", "COMMIT;"),
        ("B", "ROLLBACK;"), *FINAL,
    ],
    "4-condicion-y-la-primera-cancela": [
        ("A", "BEGIN;"), ("A", CONDICION), ("B", "BEGIN;"), ("B", CONDICION),
        ("A", "ROLLBACK;"), ("B", CIRO), ("B", "COMMIT;"), *FINAL,
    ],
    "5-bloqueo": [
        ("A", "BEGIN;"), ("A", RESERVAR), ("B", "BEGIN;"), ("B", RESERVAR),
        ("A", DESCONTAR), ("A", EMA), ("A", "COMMIT;"), ("B", "ROLLBACK;"), *FINAL,
    ],
    "6-uno-reserva-y-el-otro-no": [
        ("A", "BEGIN;"), ("A", RESERVAR), ("B", "BEGIN;"), ("B", LEER),
        ("A", DESCONTAR), ("A", EMA), ("B", DESCONTAR), ("A", "COMMIT;"),
        ("B", CIRO), ("B", "COMMIT;"), *FINAL,
    ],
    "7-cupo-propuesta-1": [
        ("A", "BEGIN;"), ("A", ANOTAR.format("Ema")), ("B", "BEGIN;"), ("B", ANOTAR.format("Ciro")),
        ("A", "COMMIT;"), ("B", "COMMIT;"), ("A", CONTAR),
    ],
    "8-cupo-propuesta-2": [
        ("A", "BEGIN;"), ("A", VER_ANOTADOS), ("B", "BEGIN;"), ("B", VER_ANOTADOS),
        ("A", EMA_VA), ("A", "COMMIT;"), ("B", CIRO_VA), ("B", "COMMIT;"), ("A", CONTAR),
    ],
    "9-cupo-propuesta-3": [
        ("A", "BEGIN;"), ("A", VER_CUPO), ("A", CONTAR), ("B", "BEGIN;"), ("B", VER_CUPO),
        ("A", EMA_VA), ("A", "COMMIT;"), ("B", CONTAR), ("B", "ROLLBACK;"), ("A", CONTAR),
    ],
}


def transcribir(nombre):
    """Corre un guion y devuelve lo que mostraron las dos ventanas, en orden."""
    base("de-nuevo")
    ventanas = {v: Ventana(v) for v in "AB"}
    partes, pendiente = [], None
    try:
        for paso, (quien, linea) in enumerate(GUIONES[nombre], 1):
            ventana = ventanas[quien]
            prompt = f"{quien}{ventana.estado}> "
            ventana.mandar(linea)
            partes.append(f"--- paso {paso}, ventana {quien}")
            if ventana.quedo_esperando():
                partes += [prompt + linea, "(no responde: queda esperando)"]
                pendiente = ventana
                continue
            partes.append(prompt + ventana.leer())
            if pendiente is not None and not pendiente.quedo_esperando():
                partes.append(f"--- paso {paso}, ventana {pendiente.nombre}: ahora responde")
                partes.append(pendiente.leer().partition("\n")[2])
                pendiente = None
    finally:
        for ventana in ventanas.values():
            ventana.cerrar()
    return "\n".join(renglon.rstrip() for renglon in "\n".join(partes).split("\n")) + "\n"


# --- La comprobación ---------------------------------------------------------


def consultar(sql):
    return base("consola", "Z", "-Atc", sql).split()


def entender(archivo, salida, estado):
    """Saca de la respuesta el número que mira el programa: filas cambiadas o disponibles."""
    if re.search(r"^(psql:.*)?(ERROR|FATAL|WARNING):", salida, re.M):
        raise Falla("PostgreSQL contestó: " + re.search(r"(ERROR|FATAL|WARNING):.*", salida).group(0))
    if estado != "*":
        raise Falla("la transacción quedó cerrada: dejá una sola instrucción, sin BEGIN, COMMIT ni ROLLBACK")
    if archivo.startswith("1"):
        cuentas = re.findall(r"^UPDATE (\d+)$", salida, re.M)
        if len(cuentas) != 1:
            raise Falla(f"tiene que haber un solo UPDATE y encontré {len(cuentas)}")
        if int(cuentas[0]) > 1:
            raise Falla(f"cambió {cuentas[0]} filas, y el pedido es de un solo equipo")
        return int(cuentas[0])
    tablas = re.findall(r"^\((\d+) rows?\)$", salida, re.M)
    if len(tablas) != 1:
        raise Falla(f"tiene que haber un solo SELECT y encontré {len(tablas)}")
    if tablas[0] != "1":
        raise Falla(f"trajo {tablas[0]} filas, y tenía que traer la del equipo 1")
    columnas, valores = [renglon.split("|") for renglon in salida.split("\n")[:2]]
    if "disponibles" not in columnas:
        raise Falla("falta la columna disponibles")
    return int(valores[columnas.index("disponibles")])


def prestar(ventana, archivo, numero, persona, confirmar=True):
    """Lo que hace el programa del mostrador con ese número."""
    if numero <= 0:
        ventana.correr("ROLLBACK;")
        return
    if archivo.startswith("2"):
        ventana.correr(DESCONTAR)
    ventana.correr(f"INSERT INTO prestamos VALUES (1, '{persona}');")
    ventana.correr("COMMIT;" if confirmar else "ROLLBACK;")


# cuántos hay, si la primera confirma, quiénes se lo llevan, qué se está probando
CASOS = [
    (1, True, ["Ema"], "queda uno y la primera confirma"),
    (1, False, ["Ciro"], "queda uno y la primera cancela"),
    (3, True, ["Ciro", "Ema"], "quedan tres"),
    (0, True, [], "no queda ninguno"),
]


def probar_caso(archivo, cuantos, confirma, esperados):
    base("de-nuevo")
    consultar(f"UPDATE equipos SET disponibles = {cuantos} WHERE id = 1")
    a, b = Ventana("A"), Ventana("B")
    correr = f"\\i trabajo/{archivo}"
    try:
        for ventana in (a, b):
            ventana.correr("\\pset format unaligned")
            ventana.correr("BEGIN;")
        numero_a = entender(archivo, a.correr(correr), a.estado)
        if archivo.startswith("2"):
            otro = b.correr("SELECT nombre FROM equipos WHERE id = 2 FOR UPDATE NOWAIT;")
            if "ERROR" in otro:
                raise Falla("reservó también otros equipos: alcanza con la fila del 1")
        b.mandar(correr)
        espero = b.quedo_esperando()
        if archivo.startswith("2") and not espero:
            entender(archivo, b.leer().partition("\n")[2], b.estado)
            raise Falla("la segunda sesión leyó sin esperar a la primera")
        prestar(a, archivo, numero_a, "Ema", confirma)
        salida = b.leer().partition("\n")[2]
        prestar(b, archivo, entender(archivo, salida, b.estado), "Ciro")
    finally:
        a.cerrar()
        b.cerrar()
    prestados = consultar("SELECT persona FROM prestamos ORDER BY persona")
    quedan = consultar("SELECT disponibles FROM equipos ORDER BY id")
    if prestados != esperados:
        raise Falla(f"se registraron {len(prestados)} préstamos y tenían que ser {len(esperados)}")
    if quedan != [str(cuantos - len(esperados)), "6", "3"]:
        raise Falla(f"disponibles quedó en {', '.join(quedan)} para los equipos 1, 2 y 3")


def comprobar(archivos):
    mal = 0
    for archivo in archivos:
        if not Path("trabajo", archivo).is_file():
            terminar(f"No existe trabajo/{archivo}. ¿Corriste preparar.sh?")
    with encendida():
        for archivo in archivos:
            for cuantos, confirma, esperados, que in CASOS:
                try:
                    probar_caso(archivo, cuantos, confirma, esperados)
                except Falla as falla:
                    print(f"MAL   {archivo}, {que}: {falla}")
                    mal += 1
                    break
            else:
                print(f"bien  {archivo}: con dos sesiones a la vez no se prestó de más ni de menos")
    return 1 if mal else 0


class encendida:
    """Una base aparte de la tuya, que se borra al terminar."""

    def __enter__(self):
        self.carpeta = tempfile.mkdtemp(prefix="dos-sesiones-", dir="/tmp")
        os.environ["BASE_DATOS"] = self.carpeta + "/base"
        try:
            base("arrancar")
        except BaseException:
            shutil.rmtree(self.carpeta)
            raise

    def __exit__(self, *_):
        base("apagar")
        shutil.rmtree(self.carpeta)


def main(argumentos):
    os.chdir(AQUI)
    if argumentos == ["comprobar"]:
        return comprobar(ARCHIVOS)
    if len(argumentos) == 2 and argumentos[0] == "comprobar" and argumentos[1] in ARCHIVOS:
        return comprobar(argumentos[1:])
    if len(argumentos) == 2 and argumentos[0] == "transcribir":
        destino = Path(argumentos[1])
        with encendida():
            for nombre in GUIONES:
                (destino / f"{nombre}.txt").write_text(transcribir(nombre), encoding="utf-8")
        return 0
    print("Uso: sesiones.py comprobar [archivo] | transcribir <carpeta>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
