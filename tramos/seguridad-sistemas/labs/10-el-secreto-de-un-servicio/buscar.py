#!/usr/bin/env python3
"""Busca claves de la estación de humedad en ocho lugares, con cuatro cuentas.

  sudo python3 buscar.py

En cada casilla dice qué clave encontró: k1, k2... Entre paréntesis, si ya está retirada. Nunca muestra la clave.
Para cada cuenta corre de verdad el comando de la tabla del README, con los permisos de esa cuenta.
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

CLAVES = "/var/lib/vivero-10/claves.json"
UNIDAD = "turnos.service"
REPO = "/srv/vivero-quintral/unidades"
CAP = "+net_bind_service"
COMO = {
    "visita": ["runuser", "-u", "visita", "--"],
    "soporte": ["runuser", "-u", "soporte", "--"],
    # Igual que el servicio: su cuenta y su única capability. Sin ella, el kernel no deja mirar su entorno.
    "turnos": ["setpriv", "--reuid", "turnos", "--regid", "turnos", "--init-groups", "--inh-caps", CAP, "--ambient-caps", CAP],
    "root": [],
}


def encontradas(salida, claves):
    """Los nombres de las claves que aparecen en una salida, sin repetir."""
    nombres = set()
    for texto in re.findall(rb"viv_[0-9a-f]{32}", salida):
        huella = hashlib.sha256(texto).hexdigest()
        nombre = next((n for n, d in claves.items() if d["sha256"] == huella), None)
        nombres.add("otra" if nombre is None else nombre if claves[nombre]["estado"] == "vigente" else f"({nombre})")
    return sorted(nombres, key=lambda n: n.strip("()"))


def propiedad(nombre):
    return subprocess.run(["systemctl", "show", "-P", nombre, UNIDAD], text=True, capture_output=True).stdout.strip()


def lugares():
    pid = propiedad("MainPID")
    if pid in ("", "0"):
        sys.exit("turnos no está corriendo. Mirá: sudo systemctl status turnos --no-pager")
    unidad = [propiedad("FragmentPath"), *propiedad("DropInPaths").split()]
    archivos = sorted(glob.glob("/etc/turnos/*")) + glob.glob("/etc/credstore/clave-humedad")
    for ruta in unidad:  # «systemctl show» no muestra LoadCredential=: la ruta sale del archivo de la unidad
        with open(ruta, encoding="utf-8") as f:
            nombradas = re.findall(r"^\s*LoadCredential(?:Encrypted)?=[^:\s]+:(/\S+)", f.read(), re.M)
        archivos += [p for p in nombradas if p not in archivos]
    return {
        "argumentos": ["ps", "-ww", "-o", "args=", "-p", pid],
        "entorno": ["cat", f"/proc/{pid}/environ"],
        "unidad": ["cat", *unidad],
        "systemd": ["systemctl", "show", UNIDAD],
        "registro": ["journalctl", "-u", UNIDAD, "-o", "cat", "--no-pager"],
        "historial": ["git", "-c", "safe.directory=*", "-C", REPO, "log", "-p", "--all"],
        "archivo": ["cat", *archivos] if archivos else ["true"],
        "credencial": ["cat", "/run/credentials/turnos.service/clave-humedad"],
    }


def tabla():
    with open(CLAVES, encoding="utf-8") as f:
        claves = json.load(f)
    subprocess.run(["journalctl", "--sync"], capture_output=True)
    return {
        lugar: {c: encontradas(subprocess.run(como + orden, capture_output=True, cwd="/").stdout, claves) for c, como in COMO.items()}
        for lugar, orden in lugares().items()
    }


if __name__ == "__main__":
    if os.geteuid() != 0 or not os.path.exists(CLAVES):
        sys.exit("Hace falta root, y haber corrido antes vivero.sh crear: sudo python3 buscar.py")
    print(f"{'':12}" + "".join(f"{c:12}" for c in COMO).rstrip())
    for lugar, fila in tabla().items():
        print(f"{lugar:12}" + "".join(f"{' '.join(n) or 'no':12}" for n in fila.values()).rstrip())
