"""Usa una página en Chrome o Firefox de verdad, con el protocolo WebDriver. Solo mantenimiento.

Abre archivos de la máquina con file://. El programa que maneja el navegador escucha solo en 127.0.0.1.
"""
import json
import os
import shutil
import socket
import subprocess
import time
import urllib.error
import urllib.request

TAB = "\ue004"
ELEMENTO = "element-6066-11e4-a52e-4f735466cecf"
QUIEN = """const n = document.activeElement;
if (!n || n === document.body || n === document.documentElement) return null;
const e = getComputedStyle(n);
return [n.getAttribute('name') || n.getAttribute('href') || n.localName,
        e.outlineStyle === 'none' ? 'nada' : e.outlineStyle + ' ' + e.outlineWidth];"""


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
        self.proceso = subprocess.Popen([programa, f"--port={self.puerto}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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

    def abrir(self, ruta):
        self.pedir("POST", self.sesion + "/url", {"url": ruta.resolve().as_uri()})

    def correr(self, programa, *valores):
        return self.pedir("POST", self.sesion + "/execute/sync", {"script": programa, "args": list(valores)})

    def direccion(self):
        return self.pedir("GET", self.sesion + "/url")

    def hallar(self, selector):
        return self.pedir("POST", self.sesion + "/element", {"using": "css selector", "value": selector})[ELEMENTO]

    def tocar(self, selector):
        self.pedir("POST", f"{self.sesion}/element/{self.hallar(selector)}/click")

    def para_un_programa(self, selector):
        """El rol y el nombre que el navegador les da a los programas de asistencia."""
        base = f"{self.sesion}/element/{self.hallar(selector)}"
        return self.pedir("GET", base + "/computedrole"), self.pedir("GET", base + "/computedlabel")

    def activo(self):
        return self.correr(QUIEN)

    def tabular(self):
        """Aprieta Tab hasta salir de la página o repetir. Devuelve [quién, qué marca] por parada."""
        paradas = []
        for _ in range(20):
            self.pedir("POST", self.sesion + "/actions", {"actions": [{"type": "key", "id": "teclado", "actions": [
                {"type": "keyDown", "value": TAB}, {"type": "keyUp", "value": TAB}]}]})
            parada = self.activo()
            if parada is None or (paradas and parada[0] == paradas[0][0]):
                break
            paradas.append(parada)
        return paradas

    def telefono(self, ancho):
        """Como el modo teléfono de las herramientas de desarrollo. Solo Chrome."""
        self.pedir("POST", self.sesion + "/goog/cdp/execute", {
            "cmd": "Emulation.setDeviceMetricsOverride",
            "params": {"width": ancho, "height": 640, "deviceScaleFactor": 1, "mobile": True}})

    def anchos(self):
        """Con qué ancho se armó la página y cuánto mide su contenido."""
        return self.correr("return [document.documentElement.clientWidth, document.scrollingElement.scrollWidth]")
