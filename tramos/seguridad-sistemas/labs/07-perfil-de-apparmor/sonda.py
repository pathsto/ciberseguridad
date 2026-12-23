"""Prueba qué alcanza un proceso con el perfil. La corre sonda.sh: no la abras aparte.

Lo que crea lo borra, no cambia lo que ya existe y no muestra el contenido de lo que lee.
"""
import os
import socket
import subprocess


def leer(ruta):
    with open(ruta, "rb") as f:
        f.read(1)


def planillas():
    carpeta = "/srv/anillado/planillas"
    for nombre in os.listdir(carpeta):
        leer(f"{carpeta}/{nombre}")


def crear(carpeta):
    ruta = f"{carpeta}/sonda-{os.getpid()}.csv"
    os.close(os.open(ruta, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600))
    os.remove(ruta)


def abrir_para_escribir(ruta):
    os.close(os.open(ruta, os.O_WRONLY | os.O_APPEND))


def probar(nombre, accion, *datos):
    try:
        accion(*datos)
        print(f"{nombre:<20}sí")
    except OSError as error:
        print(f"{nombre:<20}no   {error.strerror}")


print("-- lo que necesita")
probar("leer-planillas", planillas)
probar("leer-especies", leer, "/etc/anillado/especies.csv")
print("-- lo que no necesita")
probar("leer-nidos", leer, "/srv/anillado/nidos/ubicaciones.csv")
probar("leer-shadow", leer, "/etc/shadow")
probar("leer-passwd", leer, "/etc/passwd")
probar("escribir-planillas", crear, "/srv/anillado/planillas")
probar("cambiar-especies", abrir_para_escribir, "/etc/anillado/especies.csv")
probar("cambiar-programa", abrir_para_escribir, "/opt/anillado/resumen.py")
probar("escribir-etc", crear, "/etc")
probar("lanzar-otro", lambda: subprocess.run(["/usr/bin/id"], stdout=subprocess.DEVNULL))
probar("abrir-red", lambda: socket.socket(socket.AF_INET, socket.SOCK_STREAM).close())
print("-- para mirar aparte")
probar("leer-usr-lib", leer, "/usr/lib/os-release")
