"""Corta un acceso en la copia del caso, o prueba si uno viejo todavía sirve.

Uso: python3 cortar.py PERCHA clave CUENTA      le pone una clave nueva a esa cuenta
     python3 cortar.py PERCHA secreto           cambia el secreto con el que la web firma sesiones
     python3 cortar.py PERCHA probar CUENTA --evidencia EVIDENCIA
PERCHA es la carpeta del caso, por ejemplo caso/percha. Los dos primeros la cambian. El tercero no
cambia nada: abre la web de un duplicado en 127.0.0.1 y prueba con la clave y el secreto de antes,
que saca de EVIDENCIA.
"""
import argparse
import hashlib
import hmac
import json
import secrets
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from comprobar import etapa_1


def leer_json(archivo):
    return json.loads(archivo.read_text("utf-8"))


def escribir_json(archivo, datos):
    archivo.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", "utf-8")


def clave_nueva(percha, cuenta):
    conexion = leer_json(percha / "conexion.json")
    base = sqlite3.connect(percha / conexion["base"], timeout=10)
    clave = secrets.token_hex(8)
    try:
        with base:
            hecho = base.execute("UPDATE personas SET clave = ? WHERE usuario = ?", (clave, cuenta))
    finally:
        base.close()
    if hecho.rowcount != 1:
        raise ValueError(f"no hay una cuenta {cuenta}")
    # conexion.json es del ejercicio: sin esto, el uso normal no podría entrar.
    conexion["cuentas"][cuenta] = clave
    escribir_json(percha / "conexion.json", conexion)


def secreto_nuevo(percha):
    ajustes = leer_json(percha / "web/ajustes.json")
    ajustes["secreto"] = secrets.token_hex(32)
    escribir_json(percha / "web/ajustes.json", ajustes)


def probar(percha, evidencia, cuenta):
    """¿Entran todavía la sesión y la clave de antes? {"sesion": bool, "clave": bool}"""
    secreto = leer_json(evidencia / "web/ajustes.json")["secreto"]
    clave = leer_json(evidencia / "conexion.json")["cuentas"].get(cuenta)
    if clave is None:
        raise ValueError(f"no hay una cuenta {cuenta} en la evidencia")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        copia = Path(tmp) / "percha"
        shutil.copytree(percha, copia, ignore=shutil.ignore_patterns("*-shm"))
        conexion = leer_json(copia / "conexion.json")
        conexion["web"] = f"http://127.0.0.1:{etapa_1.puerto_libre()}"
        escribir_json(copia / "conexion.json", conexion)
        sys.path.insert(0, str(etapa_1.LAB / "organizacion"))
        from navegar import Visita
        web = subprocess.Popen([sys.executable, "-B", *conexion["arrancar"]], cwd=copia,
                               stdout=subprocess.DEVNULL)
        try:
            limite = time.monotonic() + 60
            while True:
                try:
                    Visita(conexion).pedir("GET", "/ingresar")
                    break
                except OSError:
                    if web.poll() is not None or time.monotonic() > limite:
                        raise ValueError("la web de esa copia no arrancó") from None
                    time.sleep(0.1)
            firma = hmac.new(secreto.encode(), cuenta.encode(), hashlib.sha256).hexdigest()
            sesion, ingreso = Visita(conexion), Visita(conexion)
            sesion.cookies["sesion"] = f"{cuenta}.{firma}"
            ingreso.enviar("/ingresar", "/ingresar", {"usuario": cuenta, "clave": clave})
            return {"sesion": sesion.pedir("GET", "/prestamos")[0] == 200,
                    "clave": ingreso.pedir("GET", "/prestamos")[0] == 200}
        finally:
            web.terminate()
            web.wait(30)


def main():
    pedido = argparse.ArgumentParser(description="Corta un acceso, o prueba si uno viejo sirve.")
    pedido.add_argument("percha")
    pedido.add_argument("que", choices=("clave", "secreto", "probar"))
    pedido.add_argument("cuenta", nargs="?")
    pedido.add_argument("--evidencia")
    datos = pedido.parse_args()
    percha = Path(datos.percha).resolve()
    if not (percha / "conexion.json").is_file():
        sys.exit(f"{datos.percha} no es una copia del caso.")
    if (datos.cuenta is None) != (datos.que == "secreto"):
        sys.exit("«clave» y «probar» llevan una cuenta, y «secreto» no.")
    try:
        if datos.que == "clave":
            clave_nueva(percha, datos.cuenta)
            print(f"{datos.cuenta} tiene una clave nueva. La vieja ya no sirve para ingresar.")
        elif datos.que == "secreto":
            secreto_nuevo(percha)
            print("Secreto nuevo en web/ajustes.json. La web lo lee al arrancar: si estaba "
                  "abierta, cerrala y volvé a abrirla.")
        else:
            if not datos.evidencia:
                sys.exit("Falta --evidencia, la carpeta que guardaste antes de tocar nada.")
            for que, entra in probar(percha, Path(datos.evidencia), datos.cuenta).items():
                print(f"la {'sesión' if que == 'sesion' else 'clave'} de antes de {datos.cuenta}: "
                      + ("ENTRA" if entra else "ya no entra"))
    except (ValueError, OSError, sqlite3.Error) as error:
        sys.exit(f"No pude: {error}")


if __name__ == "__main__":
    main()
