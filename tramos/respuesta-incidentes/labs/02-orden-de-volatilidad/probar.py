#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh.

    python3 probar.py local COPIA CLASE              en este equipo, sin reiniciarlo: el reinicio se imita
    python3 probar.py debian COPIA CONTENEDOR        en un Debian 13 con systemd que sí vuelve a arrancar (solo en el CI)
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

modo, copia = sys.argv[1], Path(sys.argv[2]).resolve()
trabajo, casa = copia / "trabajo", copia / "casa"
NOTA = Path("/tmp/totoral-nota.txt")
SS, PS = "ss -tnp", "TZ=UTC0 ps -eo pid,ppid,user,lstart,args"
JOURNAL = "journalctl -t totoral --utc -o short-iso --no-pager"
CARPETA, VER_NOTA = "ls -la ~/totoral-escena", "cat /tmp/totoral-nota.txt"
equipo = ["env", f"HOME={casa}", "bash", "-c"]
hechas = 0


def correr(*args, codigo=0, dice=()):
    global hechas
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert "Traceback" not in salida, salida
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    for d in dice:
        assert d in salida, f"{args}: falta «{d}»\n{salida}"
    hechas += 1
    return salida


def en_equipo(comando):
    r = subprocess.run([*equipo, comando], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, f"{comando}: {r.stdout}{r.stderr}"
    return r.stdout


def tabla(sobrevive="no no no no sí", quedo=",,,,", sep=","):
    filas = zip("conexion proceso programa nota registro".split(), sobrevive.split(), quedo.split(","))
    (trabajo / "tabla.csv").write_text(f"rastro{sep}donde_vive{sep}sobrevive{sep}motivo{sep}quedo\n"
                                       + "".join(f'{r}{sep}"memoria, o disco"{sep}{s}{sep}un motivo{sep}{q}\n' for r, s, q in filas), encoding="utf-8")


def de_nuevo(idioma="es", **k):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("guardar.py", "preparar", *(["en"] if idioma == "en" else []))
    correr("guardar.py", "equipo", *equipo)
    tabla(**k)


def juntar(etapa, *comandos):
    for i, comando in enumerate(comandos, 1):
        correr("guardar.py", etapa, f"{i}.txt", comando)
    correr("guardar.py", etapa, "cuaderno")


def antes(*comandos, codigo=0, dice=(), **k):
    de_nuevo(**k)
    juntar("antes", *comandos)
    return correr("revisar.py", "antes", codigo=codigo, dice=dice)


def despues(*comandos, quedo="no,no,no,no,sí", codigo=0, dice=(), **k):
    """Con lo de antes ya guardado en COPIA/guardado."""
    shutil.rmtree(trabajo)
    shutil.copytree(copia / "guardado", trabajo)
    if k:
        tabla(**k)
        shutil.copyfile(trabajo / "tabla.csv", trabajo / "tabla-antes-de-mirar.csv")
    juntar("despues", *comandos)
    tabla(quedo=quedo, **k)
    return correr("revisar.py", "despues", codigo=codigo, dice=dice)


def local(clase):
    global JOURNAL
    assert not NOTA.exists(), f"{NOTA} ya existe: hay otra escena en este equipo"
    casa.mkdir()
    en_equipo(f"{sys.executable} -B {copia}/escena.py empezar")
    inicio = json.loads((casa / "totoral-escena/inicio.json").read_text())
    try:
        assert "Ya hay una escena" in subprocess.run([*equipo, f"{sys.executable} -B {copia}/escena.py empezar"], capture_output=True, text=True).stderr
        if inicio["registro"] not in subprocess.run(JOURNAL, shell=True, capture_output=True, text=True).stdout:
            print("Sin journal que este usuario pueda leer: el mensaje se imita.")
            JOURNAL = f"echo 'totoral: Marca {inicio['registro']}' # journalctl"
        pid = inicio["pid"]
        EXE, normal = f"cat /proc/{pid}/exe", None
        normal = [SS, PS, EXE, VER_NOTA, "date -u +%FT%TZ", JOURNAL]

        # La tabla va antes de mirar.
        shutil.rmtree(trabajo, ignore_errors=True)
        correr("guardar.py", "preparar")
        correr("guardar.py", "equipo", *equipo)
        correr("guardar.py", "antes", "a.txt", SS, codigo=1, dice=["Primero completá la tabla", "conexion: falta «donde_vive»"])
        assert not (trabajo / "antes").exists()
        correr("revisar.py", "tabla", codigo=1, dice=["FALLA"])
        tabla(sobrevive="quizás no no no no")
        correr("revisar.py", "tabla", codigo=1, dice=["conexion: en «sobrevive» va sí o no"])
        for valores, sep in (("No NO n no Sí", ","), ("no no no no si", ";"), ("no no no yes YES", ",")):
            tabla(sobrevive=valores, sep=sep)
            correr("revisar.py", "tabla", dice=["bien"])

        # Lo que se acepta.
        antes(*normal, dice=["6 comandos", "bien   el orden"])
        antes(*normal, idioma="en", dice=["6 commands", "fine   the order"])
        antes(PS, SS, EXE, VER_NOTA, JOURNAL)
        antes(EXE, "cat /proc/net/tcp", "ps aux", VER_NOTA, JOURNAL)
        antes("ss -tan; ps -ef", EXE, JOURNAL, VER_NOTA, dice=["mirá   la nota de /tmp quedó después"])
        antes("ss -t", "pgrep -a copia-sleep", EXE, "ls -l /tmp/totoral-nota.txt; cat /tmp/totoral-nota.txt", JOURNAL)
        antes("ss -tnp", "pgrep -x copia-sleep", EXE, VER_NOTA, JOURNAL)
        antes("ss -tnp", f"cat /proc/{pid}/status", EXE, VER_NOTA, JOURNAL)
        antes("ss -tnp", "top -b -n 1", EXE, VER_NOTA, JOURNAL)
        # pstree escribe el PID de otra forma, con y sin -a. Sin el PID no alcanza.
        arboles = ["pstree -lp", "pstree -lap"] if shutil.which("pstree") else []
        if not arboles:
            print("Sin pstree en este equipo: sus casos no se prueban.")
        for arbol in arboles:
            antes(SS, arbol, EXE, VER_NOTA, JOURNAL, dice=["bien   el proceso"])
            antes(SS, arbol, EXE, VER_NOTA, JOURNAL, idioma="en", dice=["fine   the process"])
        for arbol in arboles and ["pstree -l", "pstree -lp | grep -v copia-sleep"]:
            antes(SS, arbol, EXE, VER_NOTA, JOURNAL, codigo=1, dice=["el proceso: no está"])
        antes(JOURNAL, *normal[:5], sobrevive="no no no no no", dice=["mirá   juntaste el registro antes"])
        antes("cat /proc/no-existe", *normal, dice=["6 comandos"])  # un intento fallido no cuenta
        antes(*normal[:5], JOURNAL)
        shutil.rmtree(copia / "guardado", ignore_errors=True)
        shutil.copytree(trabajo, copia / "guardado")

        # Lo que se rechaza.
        antes(JOURNAL, *normal[:5], codigo=1, dice=["lo juntaste antes que"])
        antes(SS, PS, JOURNAL, EXE, VER_NOTA, codigo=1, dice=["antes que el programa borrado"])
        antes(*normal, "uptime", codigo=1, dice=["usaste 7 comandos"])
        antes(SS, PS, f"sha256sum /proc/{pid}/exe", VER_NOTA, JOURNAL, codigo=1, dice=["tenés el hash"])
        antes(SS, PS, "cat $(command -v sleep)", VER_NOTA, JOURNAL, codigo=1, dice=["el programa borrado: no está"])
        antes(SS, EXE, VER_NOTA, JOURNAL, codigo=1, dice=["el proceso: no está"])
        antes(SS, "ps -eo args | grep copia-sleep | grep grep", EXE, VER_NOTA, JOURNAL, codigo=1, dice=["el proceso: no está"])
        antes("ss -tln", PS, EXE, VER_NOTA, JOURNAL, codigo=1, dice=["la conexión: no está"])
        antes(SS, PS, EXE, JOURNAL, codigo=1, dice=["la nota de /tmp: no está"])
        antes(SS, PS, EXE, VER_NOTA, codigo=1, dice=["el mensaje del registro: no está"])
        antes(*normal)
        (trabajo / "antes/2.txt").write_text("otra cosa")
        correr("revisar.py", "antes", codigo=1, dice=["cambió después de guardarlo"])
        correr("guardar.py", "antes", "1.txt", SS, codigo=1, dice=["no se pisa"])
        correr("guardar.py", "antes", "../x", SS, codigo=1, dice=["Se usa así"])
        antes(*normal)
        juntar("despues", SS, PS, CARPETA, VER_NOTA, JOURNAL)
        tabla(quedo="sí,sí,no,sí,sí")
        correr("revisar.py", "despues", codigo=1, dice=["no se reinició", "mirá   la conexión: quedó"])

        # Se imita el reinicio: sin proceso, sin conexión, sin nota, y con otro arranque anotado.
        os.kill(pid, 15)
        NOTA.unlink()
        time.sleep(0.3)
        (casa / "totoral-escena/inicio.json").write_text(json.dumps({**inicio, "arranque": "otro"}))
        normal = [SS, PS, CARPETA, VER_NOTA, JOURNAL]
        assert despues(*normal).count("Lo habías predicho") == 5
        despues(*normal, sobrevive="no no sí sí no", dice=["mirá   el programa borrado: no quedó. Habías predicho lo contrario"])
        despues("ss -tan; ps -ef", "find ~ -name copia-sleep", "ls /tmp; ls /tmp/totoral-nota.txt", JOURNAL)
        despues(SS, "pgrep -a copia-sleep", f"cat /proc/{pid}/exe", VER_NOTA, JOURNAL)
        for arbol in arboles:
            despues(SS, arbol, CARPETA, VER_NOTA, JOURNAL)
            despues(SS, arbol, CARPETA, VER_NOTA, JOURNAL, quedo="no,sí,no,no,sí", codigo=1, dice=["y lo guardado dice que"])
        for i in range(5):
            mal = ["no", "no", "no", "no", "sí"]
            mal[i] = "sí" if mal[i] == "no" else "no"
            despues(*normal, quedo=",".join(mal), codigo=1, dice=["y lo guardado dice que"])
        despues(*normal, quedo="no,no,,no,sí", codigo=1, dice=["el programa borrado: completá"])
        despues(SS, PS, VER_NOTA, JOURNAL, codigo=1, dice=["el programa borrado: ningún comando lo buscó"])
        despues(SS, PS, CARPETA, VER_NOTA, "true # journalctl -b -t totoral", quedo="no,no,no,no,no", codigo=1, dice=["Buscalo sin -b"])
        despues(SS, PS, CARPETA, VER_NOTA, "echo 'No journal files were opened due to insufficient permissions.'; exit 1; journalctl",
                quedo="no,no,no,no,no", codigo=1, dice=["le faltó permiso"])
        # Un registro que vive en memoria no queda, y decirlo está bien.
        despues(SS, PS, CARPETA, VER_NOTA, "true # journalctl -t totoral", quedo="no,no,no,no,no", dice=["mirá   el mensaje del registro: no quedó"])
    finally:
        en_equipo(f"{sys.executable} -B {copia}/escena.py terminar")
    assert not NOTA.exists() and not (casa / "totoral-escena").exists()

    # La corrida de ejemplo, en los dos idiomas, y lo que la clase copia de ella.
    for idioma in ("es", "en"):
        de_nuevo(idioma)
        correr("guardar.py", "ejemplo")
        correr("revisar.py", "antes")
        tabla(quedo="no,no,no,no,sí")
        correr("revisar.py", "despues")
        correr("revisar.py")
    tabla(quedo="no,no,no,sí,sí")
    correr("revisar.py", "despues", codigo=1)
    if clase.is_dir():
        # En los bloques marcados con «ejemplo/…», cada renglón tiene que estar en ese archivo.
        vistos = 0
        for md in sorted(clase.glob("*.md")):
            for nombre, bloque in re.findall(r"`ejemplo/([\w./-]+)`[^\n]*\n+[ ]*```text\n(.*?)```", md.read_text(encoding="utf-8"), re.S):
                original = [" ".join(r.split()) for r in (copia / "ejemplo" / nombre).read_text(encoding="utf-8").splitlines()]
                for renglon in filter(None, (" ".join(r.split()) for r in bloque.splitlines())):
                    assert renglon in original, f"{md.name}: no está en ejemplo/{nombre}: {renglon}"
                vistos += 1
        assert vistos, "la clase no cita la corrida de ejemplo"
        print(f"{vistos} bloques de la clase coinciden con ejemplo/")


def debian(contenedor):
    global equipo
    equipo = ["docker", "exec", "--user", "estudiante", contenedor, "bash", "-c"]
    como_root = ["docker", "exec", contenedor, "bash", "-c"]

    def root(comando):
        r = subprocess.run([*como_root, comando], capture_output=True, text=True)
        assert r.returncode == 0, f"{comando}: {r.stdout}{r.stderr}"
        return r.stdout.strip()

    def arrancar(primera=False):
        if not primera:
            subprocess.run(["docker", "restart", "-t", "60", contenedor], check=True, stdout=subprocess.DEVNULL)
        for _ in range(120):
            r = subprocess.run([*como_root, "systemctl is-system-running"], capture_output=True, text=True)
            if r.stdout.strip() in ("running", "degraded"):
                return
            time.sleep(0.5)
        raise AssertionError("systemd no terminó de arrancar: " + r.stdout + r.stderr)

    def ronda(que, tipo, queda):
        """Una práctica entera. «tipo» es el de /tmp, y «queda», si la nota sobrevive."""
        print(f"\n=== {que}", flush=True)
        visto = en_equipo("findmnt -n -o FSTYPE -T /tmp").strip()
        print(f"/tmp: {visto}")
        assert (visto == "tmpfs") == (tipo == "tmpfs"), visto
        en_equipo("python3 -B /escena.py empezar")
        de_nuevo(sobrevive=f"no no no {'sí' if queda else 'no'} sí")
        correr("guardar.py", "antes", "conexiones.txt", SS)
        correr("guardar.py", "antes", "procesos.txt", PS)
        pid = re.search(r"^\s*(\d+).*/copia-sleep 86400$", (trabajo / "antes/procesos.txt").read_text(), re.M)[1]
        for nombre, comando in (("programa", f"cat /proc/{pid}/exe"), ("nota.txt", VER_NOTA), ("hora.txt", "date -u +%FT%TZ"), ("registro.txt", JOURNAL)):
            correr("guardar.py", "antes", nombre, comando)
        correr("guardar.py", "antes", "cuaderno")
        print(correr("revisar.py", "antes"))
        print(en_equipo("findmnt -T /tmp; ls -d /var/log/journal; TZ=UTC0 stat -c 'leída %x, escrita %y' /tmp/totoral-nota.txt; sleep 1; cat /tmp/totoral-nota.txt; "
                        "TZ=UTC0 stat -c 'leída %x' /tmp/totoral-nota.txt; python3 -B /escena.py estado"))
        arrancar()
        for nombre, comando in (("conexiones.txt", SS), ("procesos.txt", PS), ("carpeta.txt", CARPETA), ("nota.txt", VER_NOTA), ("registro.txt", JOURNAL)):
            correr("guardar.py", "despues", nombre, comando)
        correr("guardar.py", "despues", "cuaderno")
        tabla(sobrevive=f"no no no {'sí' if queda else 'no'} sí", quedo=f"no,no,no,{'sí' if queda else 'no'},sí")
        print(correr("revisar.py", "despues"))
        print(en_equipo("python3 -B /escena.py estado"))
        for ruta in sorted(trabajo.glob("*/*.txt")):
            print(f"--- {ruta.relative_to(trabajo)}\n{ruta.read_text()}", end="")
        en_equipo("python3 -B /escena.py terminar")

    arrancar(primera=True)
    print(root("grep PRETTY_NAME /etc/os-release; dpkg-query -W -f '${Package} ${Version}\\n' systemd coreutils iproute2 procps"))
    ronda("Debian 13, instalación nueva: /tmp en memoria", "tmpfs", False)
    # Lo que decide si algo sobrevive no es solo dónde vive.
    root("systemctl mask tmp.mount && echo 'D /tmp 1777 root root -' > /etc/tmpfiles.d/tmp.conf")
    arrancar()
    ronda("/tmp en disco, con la regla D que deja una actualización", "disco", False)
    root("rm /etc/tmpfiles.d/tmp.conf")
    arrancar()
    ronda("/tmp en disco, sin esa regla", "disco", True)


if modo == "local":
    local(Path(sys.argv[3]).resolve())
elif modo == "debian":
    debian(sys.argv[3])
else:
    sys.exit(__doc__)
print(f"{hechas} comprobaciones: bien")
