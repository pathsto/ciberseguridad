#!/usr/bin/env python3
"""Las claves de la estación de humedad (caso ficticio). Hace de quien emite: crea, lista, prueba y retira.

  sudo python3 emisor.py lista            qué claves hay y en qué estado
  sudo python3 emisor.py emitir RUTA      crea una clave y la guarda en RUTA, un archivo nuevo que lee solo root
  sudo python3 emisor.py probar RUTA      hace un pedido con la clave de RUTA y dice si la aceptan
  sudo python3 emisor.py retirar NOMBRE   desde ese momento, esa clave se rechaza

Nunca muestra una clave.
"""
import hashlib
import json
import os
import secrets
import sys
import urllib.error
import urllib.request

CLAVES = os.environ.get("VIVERO_CLAVES", "/var/lib/vivero-10/claves.json")
HUMEDAD = os.environ.get("VIVERO_HUMEDAD", "http://127.0.0.1:8640/humedad")


def cargar():
    with open(CLAVES, encoding="utf-8") as f:
        return json.load(f)


def guardar(claves):
    nuevo = CLAVES + ".nuevo"
    with open(nuevo, "w", encoding="utf-8") as f:
        json.dump(claves, f, indent=1)
    os.chmod(nuevo, 0o644)  # tiene hashes, no claves
    os.replace(nuevo, CLAVES)


def emitir(ruta):
    claves = cargar()
    clave = "viv_" + secrets.token_hex(16)  # 128 bits al azar; «viv_» es para poder buscarla
    descriptor = os.open(ruta, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as f:
        f.write(clave + "\n")
    nombre = f"k{len(claves) + 1}"
    claves[nombre] = {"sha256": hashlib.sha256(clave.encode()).hexdigest(), "estado": "vigente"}
    guardar(claves)
    print(f"{nombre} emitida y guardada en {ruta}. No la muestro.")


def lista():
    for nombre, dato in cargar().items():
        print(f"{nombre}  {dato['estado']}")


def retirar(nombre):
    claves = cargar()
    if nombre not in claves:
        sys.exit(f"No hay ninguna clave {nombre}. Mirá: sudo python3 emisor.py lista")
    claves[nombre]["estado"] = "retirada"
    guardar(claves)
    print(f"{nombre} retirada.")


def probar(ruta):
    with open(ruta, encoding="utf-8") as f:
        pedido = urllib.request.Request(HUMEDAD, headers={"Authorization": f"Bearer {f.read().strip()}"})
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(pedido, timeout=5) as r:
            print(f"{r.status}: la aceptan")
    except urllib.error.HTTPError as error:
        print(f"{error.code}: la rechazan")


if __name__ == "__main__":
    ordenes = {"lista": (lista, 0), "emitir": (emitir, 1), "probar": (probar, 1), "retirar": (retirar, 1)}
    orden, cuantos = ordenes.get(sys.argv[1] if len(sys.argv) > 1 else "", (None, 0))
    if orden is None or len(sys.argv) != 2 + cuantos:
        sys.exit(__doc__)
    try:
        orden(*sys.argv[2:])
    except FileExistsError:
        sys.exit(f"Ya existe {sys.argv[2]} y no lo piso: elegí otro nombre.")
    except urllib.error.URLError:
        sys.exit("La estación de humedad no contesta. Mirá: systemctl status humedad --no-pager")
    except OSError as error:
        sys.exit(f"No pude: {error}. ¿Falta sudo, la carpeta, o correr antes vivero.sh crear?")
