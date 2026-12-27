#!/usr/bin/env python3
"""Arma la imagen de la práctica. Abrilo al final: tiene toda la escena, con sus fechas.

    python3 armar.py SALIDA.img

Hace falta Linux con mke2fs y debugfs, del paquete e2fsprogs. No hace falta ser root ni montar nada.
Para tu proyecto: copiá este archivo, cambiá escena() y dejá construir() como está.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

DUENOS = {"root": (0, 0), "turno": (1000, 1000), "crontab": (1000, 101), "registro": (0, 4)}


def utc(texto):
    """«2027-06-23 05:20:31», en UTC, como fecha."""
    return datetime.strptime(texto, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)


# --- La escena: qué archivos hay, qué dicen y qué fechas tienen. Todo es inventado.

def escena():
    """{ruta: datos}. Cada fecha va en UTC: a, último acceso; m, contenido; c, metadatos; b, creación."""
    disco = {}

    def poner(ruta, contenido=None, dueno="root", modo=None, enlace=None, b="2027-05-03 13:00:00", m=None, c=None, a=None):
        """Sin contenido ni enlace, es una carpeta. Las fechas que no se dan salen de las otras."""
        carpeta = contenido is None and enlace is None
        m = m or b
        disco[ruta] = {"contenido": contenido, "enlace": enlace, "dueno": dueno, "modo": modo or (0o755 if carpeta else 0o644),
                       "fechas": {"a": a or m, "m": m, "c": c or m, "b": b}}

    entrada, casa = "203.0.113.45", "/home/turno"

    # El equipo, como quedó al instalarlo.
    for ruta in ("/etc", "/etc/ssh", "/home", "/usr", "/usr/share", "/var", "/var/log", "/var/lib", "/var/lib/dpkg", "/var/spool", "/var/spool/cron"):
        poner(ruta)
    poner("/lost+found", modo=0o700)
    poner("/etc/hostname", "cabina\n")
    poner("/etc/localtime", enlace="/usr/share/zoneinfo/America/Argentina/Buenos_Aires")
    poner("/etc/passwd", "root:x:0:0:root:/root:/bin/bash\nturno:x:1000:1000:Quien esta de turno:/home/turno:/bin/bash\n")
    poner("/etc/ssh/sshd_config", "PermitRootLogin no\nPasswordAuthentication yes\n")

    # La cuenta que comparten las personas de la radio.
    poner(casa, dueno="turno", modo=0o750, b="2027-05-03 13:20:00", m="2027-05-04 14:30:00")
    poner(f"{casa}/programacion", dueno="turno", b="2027-05-04 14:00:00", m="2027-05-04 14:06:10")
    poner(f"{casa}/notas", dueno="turno", b="2027-05-04 14:00:00", m="2027-05-04 14:10:00")
    dias = {"lunes": "Discos que llegaron", "martes": "La huerta en casa", "miercoles": "Cuentos cortos", "jueves": "Radio escuela",
            "viernes": "La vuelta de la semana", "sabado": "Pedidos de oyentes", "domingo": "Tangos del domingo"}
    for i, (dia, programa) in enumerate(dias.items()):
        poner(f"{casa}/programacion/{dia}.txt", f"TOTORAL-GRILLA {dia}\n10:00 Ronda de mate\n20:00 {programa}\n", "turno",
              b=f"2027-05-04 14:0{i}:10", m=f"2027-06-21 20:1{i}:32", a="2027-06-23 09:00:02")
    # Se guardó dos veces: una entre la revisión del 22 y la mañana del 23, y otra a las 11:04:44. Solo se ve la última.
    disco[f"{casa}/programacion/miercoles.txt"]["fechas"].update(m="2027-06-23 11:04:44", c="2027-06-23 11:04:44", a="2027-06-23 11:04:45")
    poner(f"{casa}/notas/cambios.txt", "2027-06-21 17:20 lucia: cargue la grilla de la semana.\n"
          "2027-06-22 18:10 lucia: revise la semana entera. Todos los horarios estan bien.\n"
          "2027-06-23 08:05 lucia: miercoles.txt decia 21:00 Ronda de mate. Va a las 10:00, lo corregi.\n", "turno",
          b="2027-05-04 14:10:00", m="2027-06-23 11:05:52")

    # Lo que pasó en la madrugada.
    poner(f"{casa}/.cache", dueno="turno", modo=0o700, b="2027-05-04 14:20:00", m="2027-06-23 05:20:31")
    poner(f"{casa}/.cache/actualizar.sh", "# TOTORAL-RASTRO\n# Texto inofensivo de la practica. No es un programa y no hace nada.\n"
          "# En el caso, ocupa el lugar de un archivo que nadie de la radio reconoce.\n", "turno", modo=0o755,
          b="2027-06-23 05:20:31", c="2027-06-23 05:21:50", m="2025-03-10 12:00:00", a="2027-06-23 05:30:01")
    poner(f"{casa}/.bash_history", "cd programacion\nls\nnano lunes.txt\nexit\nls -la\nnano .cache/actualizar.sh\nchmod +x .cache/actualizar.sh\n"
          'touch -d "2025-03-10 09:00" .cache/actualizar.sh\ncrontab -e\nnano programacion/miercoles.txt\nexit\n', "turno", modo=0o600,
          b="2027-05-04 14:30:00", m="2027-06-23 05:41:10")
    poner("/var/spool/cron/crontabs", modo=0o730, m="2027-06-23 05:24:02")
    poner("/var/spool/cron/crontabs/turno", f"*/15 * * * * {casa}/.cache/actualizar.sh\n", "crontab", modo=0o600,
          b="2027-06-23 05:24:02", a="2027-06-23 05:25:01")

    # Una actualización legítima: 180 archivos en menos de un minuto. dpkg conserva la fecha de contenido que trae el paquete.
    iconos = "/usr/share/iconos-cabina"
    nombres = [f"{iconos}/icono-{i:03}.txt" for i in range(1, 181)]
    for i, ruta in enumerate(nombres):
        ahora = (utc("2027-06-23 09:40:05") + timedelta(seconds=i // 5)).strftime("%Y-%m-%d %H:%M:%S")
        poner(ruta, f"icono {i + 1} version 2.2\n", b=ahora, c=ahora, a=ahora, m="2027-06-10 15:00:00")
    poner(iconos, m="2027-06-23 09:40:40")
    poner("/var/lib/dpkg/info", m="2027-06-23 09:40:41")
    poner("/var/lib/dpkg/info/iconos-cabina.list", "\n".join(["/.", "/usr", "/usr/share", iconos, *nombres]) + "\n", b="2027-06-23 09:40:41")

    # Tres registros. El primero y el segundo dicen su huso; el de paquetes, no.
    def linea(hora, texto):
        local = utc(hora).astimezone(timezone(timedelta(hours=-3)))
        return f"{local.isoformat()} cabina {texto}\n"

    ingresos = [("2027-06-22 21:02:10", "sshd-session[1402]: Accepted password for turno from 192.168.10.21 port 51144 ssh2"),
                ("2027-06-22 21:02:10", "sshd-session[1402]: pam_unix(sshd:session): session opened for user turno(uid=1000) by turno(uid=0)"),
                ("2027-06-22 21:19:33", "sshd-session[1402]: pam_unix(sshd:session): session closed for user turno"),
                ("2027-06-23 05:12:40", f"sshd-session[1817]: Failed password for turno from {entrada} port 40112 ssh2"),
                ("2027-06-23 05:12:47", f"sshd-session[1817]: Failed password for turno from {entrada} port 40112 ssh2"),
                ("2027-06-23 05:13:05", f"sshd-session[1821]: Accepted password for turno from {entrada} port 40118 ssh2"),
                ("2027-06-23 05:13:05", "sshd-session[1821]: pam_unix(sshd:session): session opened for user turno(uid=1000) by turno(uid=0)"),
                ("2027-06-23 05:41:10", "sshd-session[1821]: pam_unix(sshd:session): session closed for user turno"),
                ("2027-06-23 12:41:00", "systemd-logind[588]: System is powering down.")]
    poner("/var/log/auth.log", "".join(linea(*i) for i in ingresos), "registro", modo=0o640, m="2027-06-23 12:41:00")

    tareas = [("2027-06-23 05:23:40", "crontab[1894]: (turno) BEGIN EDIT (turno)"), ("2027-06-23 05:24:02", "crontab[1894]: (turno) REPLACE (turno)"),
              ("2027-06-23 05:24:02", "crontab[1894]: (turno) END EDIT (turno)"), ("2027-06-23 05:25:01", "cron[603]: (turno) RELOAD (crontabs/turno)")]
    momento, numero = utc("2027-06-22 21:17:01"), 1410
    while momento < utc("2027-06-23 12:41:00"):
        tareas.append((momento.strftime("%Y-%m-%d %H:%M:%S"), f"CRON[{numero}]: (root) CMD (cd / && run-parts --report /etc/cron.hourly)"))
        momento, numero = momento + timedelta(hours=1), numero + 60
    momento, numero = utc("2027-06-23 05:30:01"), 1901
    while momento < utc("2027-06-23 12:41:00"):
        tareas.append((momento.strftime("%Y-%m-%d %H:%M:%S"), f"CRON[{numero}]: (turno) CMD ({casa}/.cache/actualizar.sh)"))
        momento, numero = momento + timedelta(minutes=15), numero + 15
    poner("/var/log/cron.log", "".join(linea(*t) for t in sorted(tareas, key=lambda t: t[0])), "registro", modo=0o640, m="2027-06-23 12:30:01")

    paquete = "iconos-cabina:all"
    poner("/var/log/dpkg.log", f"2027-05-03 10:12:07 startup archives unpack\n2027-05-03 10:12:08 install {paquete} <none> 2.1-1\n"
          f"2027-05-03 10:12:11 status installed {paquete} 2.1-1\n2027-06-23 06:40:02 startup archives unpack\n"
          f"2027-06-23 06:40:05 upgrade {paquete} 2.1-1 2.2-1\n2027-06-23 06:40:05 status half-installed {paquete} 2.1-1\n"
          f"2027-06-23 06:40:41 status unpacked {paquete} 2.2-1\n2027-06-23 06:40:43 configure {paquete} 2.2-1 <none>\n"
          f"2027-06-23 06:40:43 status installed {paquete} 2.2-1\n", m="2027-06-23 09:40:43")
    return disco


# --- Los dos pasos. Esto no depende de la escena.

def herramienta(nombre):
    """En Debian están en /usr/sbin, que no suele estar en el PATH de una cuenta común."""
    ruta = shutil.which(nombre, path="/usr/sbin:/sbin:" + os.environ.get("PATH", ""))
    if not ruta:
        sys.exit(f"No encuentro {nombre} / {nombre} not found (e2fsprogs)")
    return ruta


def correr(*args):
    # SOURCE_DATE_EPOCH evita que la fecha de hoy quede en los datos generales de la imagen.
    entorno = {**os.environ, "LC_ALL": "C", "SOURCE_DATE_EPOCH": str(int(utc("2027-05-03 13:00:00").timestamp()))}
    r = subprocess.run([str(a) for a in args], capture_output=True, text=True, env=entorno)
    if r.returncode != 0:
        sys.exit(f"{Path(str(args[0])).name}: {(r.stderr or r.stdout).strip()}")
    return r.stdout + r.stderr


def construir(disco, salida, bloques=6144):
    """Crea la imagen ext4 «salida», de «bloques» de 1 KB, con los archivos, los dueños y las fechas de «disco»."""
    with tempfile.TemporaryDirectory() as tmp:
        raiz = Path(tmp) / "raiz"
        raiz.mkdir()
        for ruta, datos in sorted(disco.items()):
            lugar = raiz / ruta.lstrip("/")
            if ruta == "/lost+found":
                continue  # La crea mke2fs.
            lugar.parent.mkdir(parents=True, exist_ok=True)
            if datos["enlace"]:
                lugar.symlink_to(datos["enlace"])
            elif datos["contenido"] is None:
                lugar.mkdir(exist_ok=True)
            else:
                lugar.write_text(datos["contenido"], encoding="utf-8")

        # Paso 1. mke2fs -d crea la imagen con lo que hay en una carpeta. No necesita montarla.
        Path(salida).unlink(missing_ok=True)
        correr(herramienta("mke2fs"), "-q", "-t", "ext4", "-b", 1024, "-I", 256, "-N", 512, "-L", "cabina", "-O", "^orphan_file,^metadata_csum_seed",
               "-U", "7d1b2c1e-5a0f-4c55-9f0e-0c0a1de50005", "-E", "hash_seed=7d1b2c1e-5a0f-4c55-9f0e-0c0a1de50006,root_owner=0:0,lazy_itable_init=0",
               "-d", raiz, salida, bloques)

        # Paso 2. debugfs escribe las fechas en la imagen. touch no alcanza: la de metadatos la pone siempre el sistema.
        ordenes = []
        for ruta, datos in disco.items():
            usuario, grupo = DUENOS[datos["dueno"]]
            tipo = 0o120000 if datos["enlace"] else 0o040000 if datos["contenido"] is None else 0o100000
            campos = {"uid": usuario, "gid": grupo, "mode": oct(tipo | (0o777 if datos["enlace"] else datos["modo"])).replace("0o", "0")}
            for letra, campo in (("a", "atime"), ("m", "mtime"), ("c", "ctime"), ("b", "crtime")):
                campos[campo] = f"@{int(utc(datos['fechas'][letra]).timestamp())}"
                campos[f"{campo}_extra"] = 0  # Las fracciones de segundo.
            ordenes += [f"set_inode_field {ruta} {campo} {valor}" for campo, valor in campos.items()]
        (Path(tmp) / "ordenes").write_text("\n".join(ordenes) + "\n", encoding="utf-8")
        errores = [r for r in correr(herramienta("debugfs"), "-w", "-f", Path(tmp) / "ordenes", salida).splitlines()
                   if r.strip() and not r.startswith(("debugfs:", "debugfs 1"))]
        if errores:
            sys.exit("debugfs: " + errores[0])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    construir(escena(), sys.argv[1])
    print(sys.argv[1])
