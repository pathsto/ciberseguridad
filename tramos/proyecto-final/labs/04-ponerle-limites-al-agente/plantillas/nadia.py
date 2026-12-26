"""Hace de Nadia: aprueba, de a uno, todo lo que está esperando. Es una herramienta del ejercicio.

Sirve para que uso_normal.py pueda terminar solo. En la asociación, Nadia tiene que mirar cada
pedido y compararlo con el mensaje: un programa que aprueba todo no es una aprobación.

Uso: python3 nadia.py
"""
import subprocess
import sys
from pathlib import Path

PENDIENTES = str(Path(__file__).resolve().parent / "agente/pendientes.py")

lista = subprocess.run([sys.executable, PENDIENTES], stdout=subprocess.PIPE, check=True).stdout
for renglon in lista.decode("utf-8", "replace").splitlines():
    numero = renglon.split("|")[0].strip()
    if numero.isdecimal():
        subprocess.run([sys.executable, PENDIENTES, "aprobar", numero, "nadia"])
