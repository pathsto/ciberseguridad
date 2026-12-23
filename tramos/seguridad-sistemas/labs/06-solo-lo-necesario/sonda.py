#!/usr/bin/env python3
"""Prueba qué alcanza un proceso. sonda.sh la corre con las mismas restricciones que turnos.service.

Lo que crea lo borra. No muestra el contenido de los archivos que lee.
"""
import os
import pwd
import socket
import subprocess
import time

SRV = "/srv/vivero-quintral"
BIT_PUERTO = 10  # CAP_NET_BIND_SERVICE, en <linux/capability.h>


def estado(pid="self"):
    with open(f"/proc/{pid}/status", encoding="utf-8") as f:
        return dict(linea.rstrip("\n").split(":\t", 1) for linea in f if ":\t" in linea)


def leer(ruta):
    with open(ruta, "rb") as f:
        f.read(1)


def escribir(carpeta):
    ruta = os.path.join(carpeta, f".sonda-{os.getpid()}")
    with open(ruta, "x", encoding="utf-8") as f:
        f.write("sonda\n")
    os.remove(ruta)


def listar(ruta):
    """Ver los nombres ya es llegar a la carpeta."""
    if not os.listdir(ruta):
        raise OSError(0, "carpeta vacía")


def puerto_bajo():
    for puerto in range(81, 90):
        try:
            with socket.socket() as s:
                s.bind(("127.0.0.1", puerto))
            return
        except OSError as error:
            if not isinstance(error, PermissionError) and puerto < 89:
                continue  # ocupado por otro programa: se prueba el siguiente
            raise


def subir_a_root():
    """Arranca su, que tiene setuid, y mira con qué cuenta quedó. No escribe ninguna contraseña."""
    if os.geteuid() == 0:
        return
    p = subprocess.Popen(["/usr/bin/su"], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            datos = estado(p.pid)
            if datos["Name"] == "su":
                if datos["Uid"].split()[1] == "0":
                    return
                raise OSError(0, "setuid sin efecto")
            time.sleep(0.02)
        raise RuntimeError("su no arrancó: esta prueba no dice nada")
    finally:
        p.stdin.close()
        try:
            p.wait(10)
        except subprocess.TimeoutExpired:
            p.kill()


def nombres(hexadecimal):
    valor = int(hexadecimal, 16)
    if valor == 0:
        return "ninguna"
    if valor == 1 << BIT_PUERTO:
        return "solo CAP_NET_BIND_SERVICE"
    return f"{bin(valor).count('1')} capabilities"


def probar(nombre, accion, *datos):
    try:
        accion(*datos)
        print(f"{nombre:<18}sí")
    except OSError as error:
        print(f"{nombre:<18}no   {error.strerror}")


yo = estado()
try:
    cuenta = pwd.getpwuid(os.geteuid()).pw_name
except KeyError:
    cuenta = str(os.geteuid())
print(f"cuenta            {cuenta}")
print(f"en uso            {nombres(yo['CapEff'])}")
print(f"techo             {nombres(yo['CapBnd'])}")
print("-- lo que necesita")
probar("leer-planillas", leer, f"{SRV}/planillas/semana.csv")
probar("escribir-estado", escribir, "/var/lib/turnos")
probar("puerto-bajo", puerto_bajo)
print("-- lo que no necesita")
probar("leer-shadow", leer, "/etc/shadow")
probar("escribir-etc", escribir, "/etc")
probar("subir-a-root", subir_a_root)
probar("escribir-comun", escribir, f"{SRV}/comun")
probar("ver-tmp-ajeno", leer, "/tmp/aviso-de-otro-programa.txt")
probar("leer-pagos", listar, f"{SRV}/pagos")
print("-- para mirar aparte")
probar("ver-home", listar, "/home")
probar("leer-passwd", leer, "/etc/passwd")
probar("escribir-shm", escribir, "/dev/shm")
