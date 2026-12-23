#!/usr/bin/env python3
"""Para quien mantiene la clase. Resuelve la práctica: no lo abras antes de terminarla.

  python3 mantenimiento.py servidor PUERTO       los pedidos de la práctica, hechos sin navegador
  python3 mantenimiento.py navegador PUERTO      los mismos pasos con Chrome y con Firefox, si están instalados
  python3 mantenimiento.py resolver pedidos|metodos    completa las tablas de TRABAJO
  python3 mantenimiento.py contrastar            comprueba que las respuestas guardadas sean las de acá

Con el navegador no se mira el panel Red: Chrome entrega los mismos datos por su protocolo de
depuración. Todo pasa en 127.0.0.1, con un perfil temporal.
"""
import fcntl
import http.client
import json
import os
import queue
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time

sys.dont_write_bytecode = True
import laboratorio  # noqa: E402

CLAVE = dict.fromkeys(laboratorio.LEEN, ("get", "igual"))
CLAVE.update(dict.fromkeys(["cerrar", "sector", "borrar", "reemplazar", "salir"], ("post", "igual")))
CLAVE.update(dict.fromkeys(["cargar", "agregar", "correo", "copiar", "imprimir"], ("post", "suma")))


def exigir(condicion, mensaje):
    if not condicion:
        sys.exit(f"FALLA: {mensaje}")


class Servidor:
    """El mismo comando de la práctica, con su registro a mano."""

    def __init__(self, puerto, carpeta):
        orden = [sys.executable, "-u", "-m", "http.server", str(puerto), "--bind", "127.0.0.1", "--directory", carpeta]
        self.puerto = puerto
        self.registro = tempfile.TemporaryFile("w+", encoding="utf-8")
        self.proceso = subprocess.Popen(orden, stdout=self.registro, stderr=subprocess.STDOUT)
        self.leido = 0
        for _ in range(100):
            try:
                http.client.HTTPConnection("127.0.0.1", puerto, timeout=2).connect()
                break
            except OSError:
                time.sleep(0.1)
        else:
            sys.exit("FALLA: el servidor no abrió")

    def nuevo(self):
        """Lo que anotó desde la última vez."""
        # Se lee con os.pread para no mover el lugar en el que escribe el servidor.
        datos = os.pread(self.registro.fileno(), 1 << 20, self.leido)
        self.leido += len(datos)
        return datos.decode()

    def cerrar(self):
        self.proceso.send_signal(signal.SIGINT)
        self.proceso.wait(10)


def pedidos(texto):
    return [(m, laboratorio.normalizar(d), c) for m, d, c in laboratorio.RENGLON.findall(texto)]


def mostrar(titulo, texto):
    print(f"\n-- {titulo}")
    print(texto.rstrip() or "(el servidor no anotó nada)", flush=True)


def pedir(puerto, metodo, direccion, cuerpo=None, cabeceras=None):
    conexion = http.client.HTTPConnection("127.0.0.1", puerto, timeout=10)
    conexion.request(metodo, direccion, cuerpo, cabeceras or {})
    respuesta = conexion.getresponse()
    respuesta.read()
    conexion.close()
    return respuesta


def probar_servidor(puerto, sitio):
    servidor = Servidor(puerto, sitio)
    mostrar("al abrir", servidor.nuevo())
    for direccion, tipo in (("/", "text/html"), ("/estilos.css", "text/css"), ("/avisos.js", None),
                            ("/plano.svg", "image/svg+xml"), ("/rayas.svg", "image/svg+xml")):
        respuesta = pedir(puerto, "GET", direccion)
        exigir(respuesta.status == 200, f"{direccion} dio {respuesta.status}")
        exigir(tipo in (None, respuesta.headers.get_content_type()), f"{direccion} es {respuesta.headers['Content-Type']}")
        exigir(respuesta.headers["Cache-Control"] is None, "el servidor manda Cache-Control")
    fecha = pedir(puerto, "GET", "/plano.svg").headers["Last-Modified"]
    exigir(pedir(puerto, "GET", "/plano.svg", None, {"If-Modified-Since": fecha}).status == 304, "no hubo 304")
    exigir(pedir(puerto, "GET", "/favicon.ico").status == 404, "favicon.ico no dio 404")
    texto = servidor.nuevo()
    mostrar("una visita sin navegador", texto)
    laboratorio.escribir("registro.txt", texto)
    exigir(pedir(puerto, "GET", "/?buscar=tanque").status == 200, "la búsqueda no dio 200")
    exigir(pedir(puerto, "POST", "/arreglos", "titulo=Prueba").status == 501, "el POST no dio 501")
    mostrar("los dos formularios, sin navegador", servidor.nuevo())
    servidor.cerrar()
    mostrar("al cerrar con Ctrl-C", servidor.nuevo())


def canio():
    """Un caño con números altos: Chrome espera los suyos en el 3 y el 4."""
    puntas = os.pipe()
    altas = [fcntl.fcntl(punta, fcntl.F_DUPFD_CLOEXEC, 20) for punta in puntas]
    for punta in puntas:
        os.close(punta)
    return altas


class Chrome:
    """Chrome sin ventana, manejado por dos caños: no hace falta instalar nada más."""

    def __init__(self, programa, perfil):
        a_chrome, self.salida = canio()
        self.entrada, de_chrome = canio()
        orden = ["bash", "-c", f'exec 3<&{a_chrome} 4>&{de_chrome}; exec "$@"', "bash", programa, "--headless",
                 "--remote-debugging-pipe", f"--user-data-dir={perfil}", "--no-first-run",
                 "--disable-background-networking", "--disable-gpu", "about:blank"]
        self.errores = tempfile.TemporaryFile("w+")
        self.proceso = subprocess.Popen(orden, pass_fds=(a_chrome, de_chrome), stderr=self.errores)
        os.close(a_chrome)
        os.close(de_chrome)
        self.mensajes, self.eventos, self.numero, self.sesion = queue.Queue(), [], 0, None
        threading.Thread(target=self.escuchar, daemon=True).start()
        destino = self.mandar("Target.createTarget", url="about:blank")["targetId"]
        self.sesion = self.mandar("Target.attachToTarget", targetId=destino, flatten=True)["sessionId"]
        for parte in ("Network", "Page", "Runtime"):
            self.mandar(f"{parte}.enable")

    def escuchar(self):
        resto = b""
        while True:
            datos = os.read(self.entrada, 65536)
            if not datos:
                self.mensajes.put(None)
                return
            *enteros, resto = (resto + datos).split(b"\0")
            for entero in enteros:
                self.mensajes.put(json.loads(entero))

    def recibir(self, espera):
        mensaje = self.mensajes.get(timeout=espera)
        if mensaje is None:
            self.errores.seek(0)
            sys.exit("FALLA: Chrome se cerró\n" + self.errores.read()[-3000:])
        if "method" in mensaje:
            self.eventos.append(mensaje)
        return mensaje

    def mandar(self, metodo, **datos):
        self.numero += 1
        mensaje = {"id": self.numero, "method": metodo, "params": datos}
        if self.sesion:
            mensaje["sessionId"] = self.sesion
        os.write(self.salida, json.dumps(mensaje).encode() + b"\0")
        while True:
            respuesta = self.recibir(30)
            if respuesta.get("id") == mensaje["id"]:
                exigir("error" not in respuesta, f"{metodo}: {respuesta.get('error')}")
                return respuesta["result"]

    def esperar_carga(self):
        limite = time.time() + 30
        while not any(evento["method"] == "Page.loadEventFired" for evento in self.eventos):
            exigir(time.time() < limite, "la página no terminó de cargar")
            try:
                self.recibir(1)
            except queue.Empty:
                pass
        # Un rato más, por lo que el navegador pide después de cargar.
        limite = time.time() + 2
        while time.time() < limite:
            try:
                self.recibir(0.2)
            except queue.Empty:
                pass

    def hacer(self, metodo, **datos):
        """Hace algo que carga una página y devuelve la lista de pedidos que mostraría el panel Red."""
        self.eventos.clear()
        self.mandar(metodo, **datos)
        self.esperar_carga()
        lista, orden = {}, []
        for evento in self.eventos:
            datos = evento["params"]
            quien = datos.get("requestId")
            if evento["method"] == "Network.requestWillBeSent":
                pedido = datos["request"]
                lista[quien] = {"pedido": f"{pedido['method']} {re.sub(r'^https?://[^/]+', '', pedido['url'])}",
                                "tipo": datos.get("type"), "origen": datos["initiator"].get("url", datos["initiator"]["type"])}
                orden.append(quien)
            elif evento["method"] == "Network.requestServedFromCache" and quien in lista:
                lista[quien]["guardado"] = "memoria"
            elif evento["method"] == "Network.responseReceived" and quien in lista:
                lista[quien]["codigo"] = datos["response"]["status"]
                if datos["response"].get("fromDiskCache"):
                    lista[quien]["guardado"] = "disco"
            elif evento["method"] == "Network.responseReceivedExtraInfo" and quien in lista:
                # El código que llegó por la red: cuando es 304, el otro evento puede decir 200.
                lista[quien]["llegó"] = datos["statusCode"]
            elif evento["method"] == "Network.loadingFailed" and quien in lista:
                lista[quien]["error"] = datos["errorText"]
            elif evento["method"] == "Network.loadingFinished" and quien in lista:
                lista[quien]["bytes"] = datos["encodedDataLength"]
        return [lista[quien] for quien in orden]

    def ver(self, expresion):
        return self.mandar("Runtime.evaluate", expression=expresion, returnByValue=True)["result"].get("value")

    def cerrar(self):
        self.proceso.terminate()
        self.proceso.wait(20)


SE_VE = """JSON.stringify({
  aviso: document.querySelector('#aviso')?.textContent,
  fondoDelTitulo: getComputedStyle(document.querySelector('h1')).backgroundColor,
  anchoDelPlano: document.querySelector('img')?.naturalWidth,
  mensaje: document.body.innerText.slice(0, 60) })"""


def version(programa):
    print("\n== " + subprocess.run([programa, "--version"], capture_output=True, text=True).stdout.strip(), flush=True)


def con_chrome(programa, puerto, sitio, perfil):
    version(programa)
    raiz = f"http://127.0.0.1:{puerto}/"
    servidor = Servidor(puerto, sitio)
    servidor.nuevo()
    chrome = Chrome(programa, perfil)

    def paso(titulo, metodo, **datos):
        lista = chrome.hacer(metodo, **datos)
        print(f"\n-- {titulo}: lo que lista el navegador")
        for uno in lista:
            print("  ", json.dumps(uno, ensure_ascii=False))
        print("   se ve:", chrome.ver(SE_VE))
        texto = servidor.nuevo()
        mostrar(f"{titulo}: lo que anotó el servidor", texto)
        if titulo == "primera visita":
            laboratorio.escribir("registro.txt", texto)
        return pedidos(texto)

    primera = paso("primera visita", "Page.navigate", url=raiz)
    for direccion in laboratorio.PRIMERA_VEZ:
        exigir(("GET", direccion, "200") in primera, f"en la primera visita falta {direccion}")
    exigir("/nuevo.html" not in [direccion for _, direccion, _ in primera], "pidió el enlace")
    paso("página en blanco", "Page.navigate", url="about:blank")
    segunda = paso("segunda visita", "Page.navigate", url=raiz)
    exigir("/plano.svg" not in [direccion for _, direccion, _ in segunda], "volvió a pedir el plano")
    paso("recargar", "Page.reload")
    os.rename(os.path.join(sitio, "plano.svg"), os.path.join(sitio, "plano-viejo.svg"))
    paso("sin plano.svg, visita común", "Page.navigate", url=raiz)
    chrome.mandar("Network.setCacheDisabled", cacheDisabled=True)
    sin_plano = paso("sin plano.svg, sin usar lo guardado", "Page.reload")
    exigir(("GET", "/plano.svg", "404") in sin_plano, "el plano no dio 404")
    exigir(("GET", "/estilos.css", "200") in sin_plano, "los estilos no dieron 200")
    os.rename(os.path.join(sitio, "plano-viejo.svg"), os.path.join(sitio, "plano.svg"))
    os.rename(os.path.join(sitio, "estilos.css"), os.path.join(sitio, "estilos-viejo.css"))
    sin_estilos = paso("sin estilos.css, sin usar lo guardado", "Page.reload")
    exigir(("GET", "/estilos.css", "404") in sin_estilos, "los estilos no dieron 404")
    exigir("/rayas.svg" not in [direccion for _, direccion, _ in sin_estilos], "pidió las rayas sin los estilos")
    os.rename(os.path.join(sitio, "estilos-viejo.css"), os.path.join(sitio, "estilos.css"))
    chrome.mandar("Network.setCacheDisabled", cacheDisabled=False)
    enviar = "document.querySelector('input').value = {}; document.querySelector('form button').click()"
    buscar = paso("buscar «tanque»", "Runtime.evaluate", expression=enviar.format("'tanque'"))
    exigir(("GET", "/", "200") in buscar, "la búsqueda no fue un GET")
    paso("abrir nuevo.html", "Page.navigate", url=raiz + "nuevo.html")
    guardar = paso("guardar un arreglo", "Runtime.evaluate", expression=enviar.format("'Gotea el tanque'"))
    exigir(("POST", "/arreglos", "501") in guardar, "el formulario no mandó un POST")
    chrome.cerrar()
    servidor.cerrar()


def con_firefox(programa, puerto, sitio, perfil):
    """Firefox solo saca una captura de la página: alcanza para leer el registro del servidor."""
    version(programa)
    servidor = Servidor(puerto, sitio)
    servidor.nuevo()
    for titulo in ("primera visita", "segunda visita, con el mismo perfil"):
        orden = [programa, "--headless", "--no-remote", "--profile", perfil, "--screenshot", os.path.join(perfil, "p.png"),
                 f"http://127.0.0.1:{puerto}/"]
        try:
            subprocess.run(orden, capture_output=True, timeout=90)
        except subprocess.TimeoutExpired:
            print("Firefox tardó más de 90 segundos: se corta.")
        time.sleep(1)
        texto = servidor.nuevo()
        mostrar(f"{titulo}: lo que anotó el servidor", texto)
        if titulo == "primera visita":
            for direccion in laboratorio.PRIMERA_VEZ:
                exigir(("GET", direccion, "200") in pedidos(texto), f"en la primera visita falta {direccion}")
    servidor.cerrar()


def con_navegadores(puerto, sitio):
    alguno = False
    for nombres, probar in ((("google-chrome", "chromium", "chromium-browser"), con_chrome), (("firefox",), con_firefox)):
        programa = next(filter(None, map(shutil.which, nombres)), None)
        if programa:
            alguno = True
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
                probar(programa, puerto, sitio, perfil)
    if not alguno:
        print("No hay Chrome ni Firefox: esta parte no se probó.")


def con_ejemplo(puerto, sitio):
    """El sitio de la lectura 1, con Chrome."""
    programa = shutil.which("google-chrome") or shutil.which("chromium")
    if not programa:
        print("No hay Chrome: el ejemplo de la lectura no se probó.")
        return
    servidor = Servidor(puerto, sitio)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        chrome = Chrome(programa, perfil)
        chrome.hacer("Page.navigate", url=f"http://127.0.0.1:{puerto}/")
        chrome.cerrar()
    texto = servidor.nuevo()
    mostrar("el ejemplo de la lectura 1", texto)
    vistos = [direccion for _, direccion, _ in pedidos(texto)]
    exigir({"/", "/biblioteca.css", "/frente.svg"} <= set(vistos) and "/horarios.html" not in vistos, "el ejemplo cambió")
    servidor.cerrar()


def resolver(que):
    numero, laboratorio.IDIOMA = laboratorio.leer("numero.txt").split()
    ingles = laboratorio.IDIOMA == "en"
    if que == "metodos":
        lineas = []
        for lugar, accion in enumerate(laboratorio.elegir(numero), 1):
            metodo, efecto = CLAVE[accion]
            efecto = {"igual": "same", "suma": "adds"}[efecto] if ingles else efecto
            lineas.append(f"{lugar} | {metodo.upper()} | {efecto} | {laboratorio.t(*laboratorio.ACCIONES[accion])}")
        texto = "\n".join(lineas) + "\n"
    else:
        lineas = ["/nuevo.html | si | - | index.html"]
        for direccion, codigos in laboratorio.leer_registro().items():
            lugar = min(laboratorio.ESCRITA.get(direccion, {"ninguno"}))
            lineas.append(f"{direccion} | {'no' if lugar in ('ninguno', 'estilos.css') else 'si'} | "
                          f"{', '.join(sorted(codigos))} | {lugar}")
        texto = "\n".join(lineas) + "\n"
        if ingles:
            for es, en in (("si", "yes"), ("barra", "bar"), ("ninguno", "none")):
                texto = re.sub(rf"\| {es}\b", f"| {en}", texto)
    print(texto, end="")
    laboratorio.escribir(f"{que}.txt", texto)


def contrastar():
    exigir(set(CLAVE) == set(laboratorio.ACCIONES) == set(laboratorio.RESUMENES), "no son las mismas acciones")
    for accion, datos in CLAVE.items():
        exigir(laboratorio.RESUMENES[accion] == tuple(laboratorio.resumen(accion, dato) for dato in datos), f"cambió {accion}")
    for numero in range(2000):
        ronda = laboratorio.elegir(numero)
        exigir(len(set(ronda)) == 12, f"la ronda {numero} no tiene doce acciones")
        exigir({CLAVE[accion] for accion in ronda} == set(CLAVE.values()), f"en la ronda {numero} falta un caso")
    print("Las respuestas guardadas coinciden, y 2000 rondas traen doce acciones con los tres casos.")


def main():
    orden, *resto = sys.argv[1:] or [""]
    if orden == "contrastar":
        contrastar()
    elif orden == "resolver":
        resolver(resto[0])
    elif orden == "servidor":
        probar_servidor(int(resto[0]), laboratorio.ruta("sitio"))
    elif orden == "navegador":
        con_navegadores(int(resto[0]), laboratorio.ruta("sitio"))
        con_ejemplo(int(resto[0]), os.path.join(laboratorio.AQUI, "ejemplo"))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
