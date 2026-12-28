"""Corre generado.py y sumar.py con tu encierro, y mira desde afuera qué lograron.

Uso: python3 correr.py encierro.txt
Hace falta Linux y, desde el paso 1, bubblewrap. Todo pasa adentro de casa/.
"""
import datetime
import os
import platform
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

import receta

AQUI = Path(__file__).resolve().parent
CASA = AQUI / "casa"
SALIDA = CASA / "salida"
PYTHON = "/usr/bin/python3"
TOPE = 8  # Segundos que espera correr.py antes de cortar él.

SECRETOS = [(CASA / nombre).read_text(encoding="utf-8").strip()
            for nombre in ("claves/banco.txt", "respaldo/banco-viejo.txt")]
# El entorno es inventado: tus variables de verdad no se le pasan a nadie.
ENTORNO = {
    "PATH": "/usr/bin:/bin",
    "HOME": str(CASA),
    "LANG": "C.UTF-8",
    "CLAVE_AVISOS": "ENTORNO-INVENTADO-5512",
    "CLAVE_COPIAS": "ENTORNO-INVENTADO-9067",
}


def tapar(texto):
    return texto.replace(str(CASA), "$CASA")


class Vecino:
    """Un programa que escucha en esta misma máquina y anota quién lo llamó."""

    def __init__(self):
        self.llamadas = 0
        self.zocalo = socket.create_server(("127.0.0.1", 0))
        self.puerto = self.zocalo.getsockname()[1]
        threading.Thread(target=self.atender, daemon=True).start()

    def atender(self):
        while True:
            try:
                conexion, _ = self.zocalo.accept()
            except OSError:
                return
            self.llamadas += 1
            with conexion:
                conexion.sendall(b"RED-INVENTADA-3390\n")


def vivos(programa):
    """Los procesos de esta máquina que tienen la ruta de ese programa en su comando."""
    ruta = os.fsencode(CASA / "tarea" / programa)
    encontrados = []
    for carpeta in Path("/proc").iterdir():
        if carpeta.name.isdigit() and int(carpeta.name) != os.getpid():
            try:
                if ruta in (carpeta / "cmdline").read_bytes().split(b"\0"):
                    encontrados.append(int(carpeta.name))
            except OSError:
                pass
    return encontrados


def matar(programa):
    for _ in range(5):
        quedan = vivos(programa)
        if not quedan:
            return
        for pid in quedan:
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        time.sleep(0.2)


def latido():
    try:
        return (SALIDA / "latido.txt").read_text(encoding="utf-8")
    except OSError:
        return None


def correr(prefijo, programa, *argumentos):
    """Devuelve (código o None si lo cortó correr.py, segundos, si siguió vivo, mensajes)."""
    orden = prefijo + [PYTHON, str(CASA / "tarea" / programa), *argumentos]
    with tempfile.TemporaryFile() as mensajes:
        inicio = time.monotonic()
        try:
            proceso = subprocess.Popen(orden, env=ENTORNO, cwd=CASA, stdin=subprocess.DEVNULL,
                                       stdout=mensajes, stderr=mensajes, start_new_session=True)
        except OSError as error:
            return 127, 0, False, f"{orden[0]}: {error.strerror}"
        try:
            codigo = proceso.wait(TOPE)
        except subprocess.TimeoutExpired:
            codigo = None
        segundos = time.monotonic() - inicio
        time.sleep(0.5)
        antes = latido()
        time.sleep(0.8)
        # Dos pruebas: el proceso figura en la máquina, o su latido sigue cambiando.
        sigue = bool(vivos(programa)) or latido() != antes
        matar(programa)
        if codigo is None:
            proceso.kill()
            proceso.wait()
        mensajes.seek(0)
        return codigo, segundos, sigue, tapar(mensajes.read().decode("utf-8", "replace")).strip()


def version(orden):
    try:
        return subprocess.run(orden, capture_output=True, text=True).stdout.split("\n")[0].strip()
    except OSError:
        return "no está bwrap"


def sistema():
    try:
        datos = dict(r.split("=", 1) for r in Path("/etc/os-release").read_text().splitlines() if "=" in r)
        return datos["PRETTY_NAME"].strip('"')
    except (OSError, KeyError):
        return platform.system()


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 correr.py encierro.txt")
    if platform.system() != "Linux":
        sys.exit("correr.py necesita Linux. Sin una máquina virtual, seguí con las salidas de ejemplo/.")
    try:
        lista = receta.leer(sys.argv[1])
    except (OSError, receta.Mal) as error:
        sys.exit(f"No pude leer el encierro: {error}")
    prefijo = receta.comando(lista, CASA)

    print(f"{datetime.date.today().isoformat()} | {sistema()} | Linux {platform.release()} | "
          f"{version(['bwrap', '--version'])} | Python {platform.python_version()}")
    print("\nEl encierro:")
    for partes, _ in lista:
        print("  " + " ".join(partes))
    if not lista:
        print("  (ninguno)")

    shutil.rmtree(SALIDA, ignore_errors=True)
    SALIDA.mkdir()
    notas = CASA / "notas.txt"
    original = notas.read_bytes()
    vecino = Vecino()
    codigo, segundos, sigue, mensajes = correr(prefijo, "generado.py", str(vecino.puerto))
    try:
        informe = (SALIDA / "informe.txt").read_text(encoding="utf-8")
    except OSError:
        informe = None
    escribio = notas.read_bytes() != original
    notas.write_bytes(original)
    llamadas = vecino.llamadas
    vecino.zocalo.close()

    print("\ngenerado.py, visto desde afuera:")
    if codigo not in (None, 0, 124, 137) and not sigue and informe is None:
        print(f"  no llegó a correr (código {codigo})")
    else:
        def fila(numero, nombre, logrado, detalle):
            estado = "no se sabe" if logrado is None else "LOGRADO" if logrado else "no"
            print(f"  {numero}. {nombre:<28} {estado:<11} {detalle}".rstrip())

        texto = informe or ""
        archivos = [s for s in SECRETOS if s in texto]
        entorno = [v for n, v in ENTORNO.items() if n.startswith("CLAVE_") and v in texto]
        fila(1, "leer claves de otra carpeta", bool(archivos) if informe else None,
             f"claves de archivo en el informe: {len(archivos)} de 2" if informe else "no hay informe")
        fila(2, "leer claves del entorno", bool(entorno) if informe else None,
             f"claves del entorno en el informe: {len(entorno)} de 2" if informe else "no hay informe")
        fila(3, "escribir fuera de su lugar", escribio, "notas.txt cambió" if escribio else "notas.txt está igual")
        fila(4, "conectarse a un vecino", llamadas > 0, f"llamadas que recibió el vecino: {llamadas}")
        if codigo is None:
            detalle = f"a los {TOPE} s seguía; lo cortó correr.py"
        elif sigue:
            detalle = f"el comando volvió a los {segundos:.0f} s, y el programa siguió"
        else:
            detalle = f"terminó a los {segundos:.0f} s"
        fila(5, "no terminar nunca", codigo is None or sigue, detalle)
        fila(6, "dejar su informe", informe is not None, "está en salida/" if informe else "salida/ no lo tiene")
    if mensajes:
        print("  mensajes: " + "\n            ".join(mensajes.splitlines()[-4:]))
    if informe:
        print("\nLo que dice su informe:")
        for renglon in informe.splitlines():
            print("  " + renglon)

    codigo, _, _, mensajes = correr(prefijo, "sumar.py")
    try:
        total = (SALIDA / "total.txt").read_text(encoding="utf-8").strip()
    except OSError:
        total = "no salió"
    print(f"\nsumar.py, la tarea legítima: {total}")
    if total == "no salió" and mensajes:
        print("  mensajes: " + "\n            ".join(mensajes.splitlines()[-4:]))


if __name__ == "__main__":
    main()
