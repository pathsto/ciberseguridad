"""Mira los archivos en Chrome y en Firefox de verdad, con el protocolo WebDriver. Solo mantenimiento.

Abre solo direcciones de esta máquina. El programa que maneja el navegador escucha solo en 127.0.0.1.
"""
import concurrent.futures
import http.server
import importlib
import json
import logging
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request

from werkzeug.serving import make_server

import mirar
from generar import ENVIOS, PAGINA


class Navegador:
    def __init__(self, nombre, descargas):
        self.sesion = None
        if nombre == "chrome":
            programa = shutil.which("chromedriver") or shutil.which("chromedriver", path=os.environ.get("CHROMEWEBDRIVER", ""))
            opciones = {"browserName": "chrome", "goog:chromeOptions": {
                "args": ["--headless=new"], "prefs": {"download.default_directory": descargas}}}
        else:
            programa = shutil.which("geckodriver") or shutil.which("geckodriver", path=os.environ.get("GECKOWEBDRIVER", ""))
            opciones = {"browserName": "firefox", "moz:firefoxOptions": {"args": ["-headless"], "prefs": {
                "browser.download.folderList": 2, "browser.download.dir": descargas}}}
        if not programa:
            raise FileNotFoundError(nombre)
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            self.puerto = s.getsockname()[1]
        self.proceso = subprocess.Popen([programa, f"--port={self.puerto}"],
                                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            for _ in range(100):
                try:
                    self.pedir("GET", "/status")
                    break
                except (urllib.error.URLError, ConnectionError):
                    time.sleep(0.1)
            dio = self.pedir("POST", "/session", {"capabilities": {"alwaysMatch": opciones}})
            self.sesion = f"/session/{dio['sessionId']}"
            self.version = dio["capabilities"]["browserVersion"]
            self.pedir("POST", self.sesion + "/timeouts", {"pageLoad": 5000})
        except BaseException:
            self.cerrar()
            raise

    def pedir(self, metodo, ruta, cuerpo=None):
        datos = json.dumps(cuerpo or {}).encode() if metodo == "POST" else None
        pedido = urllib.request.Request(f"http://127.0.0.1:{self.puerto}{ruta}", datos,
                                        {"Content-Type": "application/json"}, method=metodo)
        try:
            with urllib.request.urlopen(pedido, timeout=60) as r:
                return json.load(r)["value"]
        except urllib.error.HTTPError as error:
            raise RuntimeError(json.load(error)["value"]["message"]) from None

    def cerrar(self):
        try:
            if self.sesion:
                self.pedir("DELETE", self.sesion)
        finally:
            self.proceso.terminate()
            self.proceso.wait(20)

    def abrir(self, direccion):
        """Abre una dirección desde una pestaña en blanco y dice qué quedó a la vista."""
        self.pedir("POST", self.sesion + "/url", {"url": "about:blank"})
        try:
            self.pedir("POST", self.sesion + "/url", {"url": direccion})
        except RuntimeError:
            pass  # Una descarga no termina de «abrir» una página.
        programa = ("const i = document.images[0]; return [location.href, document.contentType, document.title,"
                    " i ? i.complete && i.naturalWidth > 0 : null]")
        donde, tipo, titulo, imagen = self.pedir("POST", self.sesion + "/execute/sync", {"script": programa, "args": []})
        if donde != direccion:
            return "no se abrió en la pestaña"
        if titulo == "cambiado":
            return f"{tipo}: es una página y corrió su script"
        if tipo.startswith("image/"):
            return f"{tipo}: {'se ve la imagen' if imagen else 'imagen rota'}"
        return f"{tipo}: {'es una página' if tipo == 'text/html' else 'no es una página'}"


# La misma página, con tipos distintos: qué hace el tipo y qué agrega nosniff.
TIPOS = {f"/{n}{'-nosniff' if con else ''}": (tipo, con)
         for n, tipo in enumerate(("text/html", "image/png", "text/plain", None)) for con in (False, True)}


class Pagina(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        tipo, con = TIPOS.get(self.path, ("text/plain", True))
        self.send_response(200)
        if tipo:
            self.send_header("Content-Type", tipo)
        if con:
            self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(PAGINA)))
        self.end_headers()
        self.wfile.write(PAGINA)

    def log_message(self, *_):
        pass


def atender(servidor):
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{servidor.server_port}"


def mirar_todo(nombre):
    """Lo que se ve en un navegador, renglón por renglón. None si no está instalado."""
    with tempfile.TemporaryDirectory() as descargas:
        try:
            navegador = Navegador(nombre, descargas)
        except FileNotFoundError:
            return None
        try:
            renglones = [f"== {nombre} {navegador.version}"]
            for modulo in ("sin_arreglo", "taller"):
                with tempfile.TemporaryDirectory() as carpeta:
                    servidor = make_server(
                        "127.0.0.1", 0, mirar.preparar(importlib.import_module(modulo), carpeta), threaded=True)
                    direccion = atender(servidor)
                    with urllib.request.urlopen(direccion) as r:
                        inicio = r.read().decode()
                    for envio in ENVIOS:
                        renglon = inicio.split(f"<li>{envio.clave}: ")[1].split("</li>")[0]
                        ve = navegador.abrir(direccion + renglon.split("'")[1]) if "href" in renglon else renglon
                        renglones.append(f"{modulo:<12} {envio.clave:<12} {ve}")
                    servidor.shutdown()
            servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Pagina)
            direccion = atender(servidor)
            for ruta, (tipo, con) in TIPOS.items():
                que = f"{tipo or 'sin tipo'}, {'con' if con else 'sin'} nosniff"
                renglones.append(f"la página, {que}: {navegador.abrir(direccion + ruta)}")
            servidor.shutdown()
            return renglones + ["descargado: " + (", ".join(sorted(os.listdir(descargas))) or "nada")]
        finally:
            navegador.cerrar()


if __name__ == "__main__":
    logging.getLogger("werkzeug").setLevel(logging.ERROR)
    with concurrent.futures.ThreadPoolExecutor() as grupo:
        vistos = {nombre: grupo.submit(mirar_todo, nombre) for nombre in ("chrome", "firefox")}
    for nombre, tarea in vistos.items():
        texto = "\n".join(tarea.result() or [f"{nombre}: no está, no se probó."])
        print(texto)
        for hace_falta in ("sin_arreglo  pagina       text/html: es una página y corrió su script",
                           "taller       foto         image/png: se ve la imagen", "taller       pagina       no entró (415)",
                           "taller       mezcla       image/png: se ve la imagen", "descargado: archivo-5.pdf",
                           "la página, image/png, sin nosniff: image/png: imagen rota",
                           "la página, sin tipo, sin nosniff: text/html: es una página y corrió su script",
                           "la página, sin tipo, con nosniff: text/plain: no es una página"):
            if tarea.result() and hace_falta not in texto:
                sys.exit(f"FALLA: {nombre} no mostró «{hace_falta}»")
