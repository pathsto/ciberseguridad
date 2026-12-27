#!/usr/bin/env python3
"""Arma en la máquina virtual los cinco rastros de la práctica. Todos son inofensivos.

    python3 escena.py empezar [en]     arma la escena
    python3 escena.py estado           dice si sigue en pie y si el equipo se reinició
    python3 escena.py terminar         borra lo que hizo

Es un solo archivo, para copiarlo a la máquina virtual. Usa ~/totoral-escena y /tmp/totoral-nota.txt.
"""
import hashlib
import json
import os
import secrets
import shutil
import signal
import socket
import subprocess
import sys
import syslog
import time
from pathlib import Path

CARPETA = Path.home() / "totoral-escena"
PROGRAMA = CARPETA / "copia-sleep"
CUADERNO = CARPETA / "inicio.json"
NOTA = Path("/tmp/totoral-nota.txt")
ETIQUETA = "totoral"


class Aviso(Exception):
    pass


def idioma():
    if "en" in sys.argv[2:]:
        return "en"
    try:
        return json.loads(CUADERNO.read_text(encoding="utf-8"))["idioma"]
    except (OSError, ValueError, KeyError):
        return "es"


def t(es, en):
    return en if idioma() == "en" else es


def arranque():
    """Cambia cada vez que el equipo arranca: el identificador del kernel y cuándo empezó el proceso 1."""
    inicio_uno = Path("/proc/1/stat").read_text().rsplit(")", 1)[1].split()[19]
    return Path("/proc/sys/kernel/random/boot_id").read_text().strip() + ":" + inicio_uno


def sigue(pid):
    """El proceso de la escena, y no otro que haya recibido el mismo número."""
    try:
        return os.readlink(f"/proc/{pid}/exe") == f"{PROGRAMA} (deleted)"
    except OSError:
        return False


def empezar():
    if os.getuid() == 0:
        raise Aviso(t("Corré esto con tu usuario, sin sudo.", "Run this as your own user, without sudo."))
    if CARPETA.exists() or NOTA.exists():
        raise Aviso(t(f"Ya hay una escena en {CARPETA} o en {NOTA}. Para empezar otra: python3 escena.py terminar",
                      f"There is already a scene in {CARPETA} or {NOTA}. To start another: python3 escena.py terminar"))
    original = shutil.which("sleep")
    if not original:
        raise Aviso(t("No encuentro el programa sleep.", "I can't find the program sleep."))
    CARPETA.mkdir(mode=0o700)
    # Un renglón al azar al final hace que cada copia tenga su propio hash. El programa anda igual.
    contenido = Path(original).read_bytes() + f"\ntotoral {secrets.token_hex(16)}\n".encode()
    PROGRAMA.write_bytes(contenido)
    PROGRAMA.chmod(0o700)

    # Las dos puntas de una conexión de este equipo consigo mismo. Quedan en manos de la copia de sleep.
    with socket.create_server(("127.0.0.1", 0)) as espera:
        una = socket.create_connection(espera.getsockname())
        otra, _ = espera.accept()
    try:
        proceso = subprocess.Popen([str(PROGRAMA), "86400"], pass_fds=[una.fileno(), otra.fileno()], cwd="/", start_new_session=True,
                                   stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(0.5)
        if proceso.poll() is not None:
            raise OSError(f"sleep: {proceso.returncode}")
    except OSError as error:
        shutil.rmtree(CARPETA)
        raise Aviso(t(f"La copia de sleep no arrancó ({error}). No quedó nada armado.",
                      f"The copy of sleep did not start ({error}). Nothing was left behind."))
    PROGRAMA.unlink()

    marca_nota, marca_registro = secrets.token_hex(6), secrets.token_hex(6)
    NOTA.write_text(f"Nota de la escena de práctica, inofensiva. Marca {marca_nota}\n", encoding="utf-8")
    syslog.openlog(ETIQUETA)
    syslog.syslog(f"Mensaje de la escena de práctica, inofensivo. Marca {marca_registro}")
    CUADERNO.write_text(json.dumps({
        "idioma": "en" if "en" in sys.argv[2:] else "es",
        "arranque": arranque(),
        "pid": proceso.pid,
        "sha256": hashlib.sha256(contenido).hexdigest(),
        "puertos": sorted([una.getsockname()[1], otra.getsockname()[1]]),
        "nota": marca_nota,
        "registro": marca_registro,
    }, indent=1) + "\n", encoding="utf-8")
    os.sync()
    print(t("Listo: hay cinco rastros en este equipo. Todavía no los busques.",
            "Done: there are five traces on this machine. Don't look for them yet."))


def estado():
    if not CUADERNO.exists():
        raise Aviso("No hay ninguna escena. / There is no scene.")
    datos = json.loads(CUADERNO.read_text(encoding="utf-8"))
    otro = datos["arranque"] != arranque()
    print(t("¿El equipo se reinició desde que empezó la escena? ", "Has the machine restarted since the scene began? ") + t(*(("Sí", "Yes") if otro else ("No", "No"))))
    print(t("¿Sigue corriendo la copia de sleep? ", "Is the copy of sleep still running? ") + t(*(("Sí", "Yes") if sigue(datos["pid"]) else ("No", "No"))))


def terminar():
    final = t("Borré la escena. El mensaje que escribió en el registro queda ahí.",
              "The scene is gone. The message it wrote to the system log stays there.")
    if CUADERNO.exists():
        pid = json.loads(CUADERNO.read_text(encoding="utf-8"))["pid"]
        if sigue(pid):
            os.kill(pid, signal.SIGTERM)
    if NOTA.exists() and NOTA.stat().st_uid == os.getuid():
        NOTA.unlink()
    shutil.rmtree(CARPETA, ignore_errors=True)
    print(final)


if __name__ == "__main__":
    orden = {"empezar": empezar, "estado": estado, "terminar": terminar}.get(sys.argv[1] if len(sys.argv) > 1 else "")
    if not orden:
        sys.exit(__doc__)
    try:
        orden()
    except Aviso as aviso:
        sys.exit(str(aviso))
