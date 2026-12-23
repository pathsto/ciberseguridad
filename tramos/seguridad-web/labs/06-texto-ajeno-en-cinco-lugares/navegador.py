"""Usa una página en Chrome o Firefox de verdad, con el protocolo WebDriver. Solo mantenimiento.

Abre solo direcciones de esta máquina. El programa que maneja el navegador escucha solo en 127.0.0.1.
"""
import json
import os
import shutil
import socket
import subprocess
import time
import urllib.error
import urllib.request

ELEMENTO = "element-6066-11e4-a52e-4f735466cecf"


def buscar(programa, variable):
    carpeta = os.environ.get(variable, "")
    return shutil.which(programa) or shutil.which(programa, path=carpeta)


class Navegador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sesion = None
        if nombre == "chrome":
            programa = buscar("chromedriver", "CHROMEWEBDRIVER")
            opciones = {"browserName": "chrome", "goog:chromeOptions": {"args": ["--headless=new"]}}
        else:
            programa = buscar("geckodriver", "GECKOWEBDRIVER")
            opciones = {"browserName": "firefox", "moz:firefoxOptions": {"args": ["-headless"]}}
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
        except BaseException:
            self.cerrar()
            raise

    def pedir(self, metodo, ruta, cuerpo=None):
        datos = json.dumps(cuerpo if cuerpo is not None else {}).encode() if metodo == "POST" else None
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
        self.pedir("POST", self.sesion + "/url", {"url": direccion})

    def correr(self, programa, *valores):
        return self.pedir("POST", self.sesion + "/execute/sync", {"script": programa, "args": list(valores)})

    def titulo(self):
        return self.pedir("GET", self.sesion + "/title")

    def hallar(self, selector):
        return self.pedir("POST", self.sesion + "/element", {"using": "css selector", "value": selector})[ELEMENTO]

    def tocar(self, selector):
        self.pedir("POST", f"{self.sesion}/element/{self.hallar(selector)}/click")

    def escribir(self, selector, texto):
        self.pedir("POST", f"{self.sesion}/element/{self.hallar(selector)}/value", {"text": texto})
