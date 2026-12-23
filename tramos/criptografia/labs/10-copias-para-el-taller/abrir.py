# Corre en el taller. Intenta abrir las tres copias y guarda lo que recupera en trabajo/recuperado.
#   python abrir.py                    con la clave privada del taller
#   python abrir.py --con notebook     con lo único que tiene la notebook, la clave pública
#   python abrir.py --con CARPETA      con la clave privada guardada en otra carpeta de trabajo
#   python abrir.py --uso TEXTO        con otro comienzo del campo info
import argparse
import os

from comun import NOMBRES, SUITE, USO, InvalidTag, escribir, huella, info_de, leer, leer_parte, revisar_armada, ruta
from hibrida import armar_privada, armar_publica

opciones = argparse.ArgumentParser()
opciones.add_argument("--con", default="taller")
opciones.add_argument("--uso", default=USO)
pedido = opciones.parse_args()

if pedido.con == "notebook":
    clave = armar_publica(leer_parte("notebook", "publica-mlkem.txt"), leer_parte("notebook", "publica-x25519.txt"))
    revisar_armada(clave, "armar_publica")
else:
    clave = armar_privada(leer_parte(pedido.con, "privada-mlkem.txt"), leer_parte(pedido.con, "privada-x25519.txt"))
    revisar_armada(clave, "armar_privada")

for nombre in NOMBRES:
    # Lo recuperado en una prueba anterior no tiene que confundirse con lo de esta.
    if os.path.exists(ruta("recuperado", nombre)):
        os.remove(ruta("recuperado", nombre))
    try:
        texto = SUITE.decrypt(leer("copias", nombre + ".hpke"), clave, info=info_de(nombre, pedido.uso))
    except InvalidTag:
        print(f"NO ABRE  {nombre:16} InvalidTag")
    except TypeError:
        print(f"NO ABRE  {nombre:16} TypeError: esta clave no es privada")
    else:
        escribir(texto, "recuperado", nombre)
        print(f"ABRE     {nombre:16} huella {huella(texto)}  {texto.decode().strip()}")
