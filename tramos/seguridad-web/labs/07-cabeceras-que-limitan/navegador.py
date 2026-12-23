"""Mantenimiento: maneja un navegador de verdad, sin ventana, con el protocolo WebDriver.

Lo usa probar.py. Quien estudia no lo necesita: mira la página en su propio navegador.
"""
import json
import os
import shutil
import subprocess
import time
import urllib.error
import urllib.request

CLAVE = "element-6066-11e4-a52e-4f735466cecf"  # el nombre que WebDriver le da a un elemento
CUALES = {
    "chrome": ("chromedriver", "CHROMEWEBDRIVER", 9515, "--port=9515", {
        "browserName": "chrome", "goog:loggingPrefs": {"browser": "ALL"},
        "goog:chromeOptions": {"args": ["--headless=new", "--no-sandbox", "--disable-dev-shm-usage"]}}),
    "firefox": ("geckodriver", "GECKOWEBDRIVER", 4444, "--port=4444", {
        "browserName": "firefox", "moz:firefoxOptions": {"args": ["-headless"]}}),
}


def programa(cual):
    nombre, variable = CUALES[cual][:2]
    return shutil.which(nombre, path=os.pathsep.join([os.environ.get(variable, ""), os.environ["PATH"]]))


class Navegador:
    def __init__(self, cual):
        _, _, puerto, opcion, pide = CUALES[cual]
        self.cual, self.sesion = cual, None
        self.raiz = f"http://127.0.0.1:{puerto}"
        self.proceso = subprocess.Popen([programa(cual), opcion], stdout=subprocess.DEVNULL,
                                        stderr=subprocess.DEVNULL)
        try:
            for _ in range(100):
                try:
                    self._pedir("GET", "/status")
                    break
                except OSError:
                    time.sleep(0.1)
            abierta = self._pedir("POST", "/session", {"capabilities": {"alwaysMatch": pide}})
        except BaseException:
            self.proceso.kill()
            raise
        self.sesion = "/session/" + abierta["sessionId"]
        self.version = f"{abierta['capabilities']['browserName']} {abierta['capabilities']['browserVersion']}"

    def _pedir(self, metodo, ruta, datos=None):
        cuerpo = None if metodo == "GET" or metodo == "DELETE" else json.dumps(datos or {}).encode()
        pedido = urllib.request.Request(self.raiz + ruta, cuerpo, {"Content-Type": "application/json"},
                                        method=metodo)
        try:
            with urllib.request.urlopen(pedido, timeout=60) as r:
                return json.load(r)["value"]
        except urllib.error.HTTPError as error:
            raise RuntimeError(error.read().decode()[:500]) from None

    def abrir(self, url, espera=0.5):
        self._pedir("POST", self.sesion + "/url", {"url": url})
        time.sleep(espera)  # para lo que se ejecuta después de cargar

    def correr(self, codigo):
        return self._pedir("POST", self.sesion + "/execute/sync", {"script": codigo, "args": []})

    def elemento(self, css):
        hallado = self._pedir("POST", self.sesion + "/element", {"using": "css selector", "value": css})
        return self.sesion + "/element/" + hallado[CLAVE]

    def escribir(self, css, texto):
        self._pedir("POST", self.elemento(css) + "/value", {"text": texto})

    def apretar(self, css):
        """Aprieta un botón que lleva a otra página, y espera a que la anterior ya no esté."""
        boton = self.elemento(css)
        self._pedir("POST", boton + "/click")
        for _ in range(100):
            try:
                self._pedir("GET", boton + "/name")
            except RuntimeError:
                return
            time.sleep(0.05)
        raise RuntimeError("sigue la misma página después de apretar " + css)

    def en_el_marco(self, codigo):
        """Corre algo adentro del primer marco. Si no se puede entrar, devuelve None."""
        try:
            self._pedir("POST", self.sesion + "/frame", {"id": 0})
            return self.correr(codigo)
        except RuntimeError:
            return None
        finally:
            self._pedir("POST", self.sesion + "/frame", {"id": None})

    def consola(self):
        """Lo que se anotó desde la última vez. Solo Chrome lo ofrece por acá."""
        if self.cual != "chrome":
            return []
        return [r["message"] for r in self._pedir("POST", self.sesion + "/se/log", {"type": "browser"})]

    def cerrar(self):
        try:
            if self.sesion:
                self._pedir("DELETE", self.sesion)
        finally:
            self.proceso.terminate()
            self.proceso.wait(timeout=20)
