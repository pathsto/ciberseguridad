"""Comprueba enlaces.py y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal, con bases propias y con la red simulada: no toca tu carpeta
ni abre ninguna conexión.
"""
import importlib.util
import json
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from ipaddress import ip_address
from pathlib import Path

LAB = Path(__file__).resolve().parent
RECHAZO = (400, 422, 502)

# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---


def cargar(ruta, nombre):
    """Un archivo original del laboratorio, con otro nombre para no pisar el de la carpeta."""
    definicion = importlib.util.spec_from_file_location(nombre, LAB / "inicial" / ruta)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def direcciones_internas():
    n = lambda: random.randint(2, 250)  # noqa: E731
    return {
        "la propia máquina": f"127.0.{n()}.{n()}",
        "la propia máquina, por IPv6": "::1",
        "la dirección sin elegir": "0.0.0.0",
        "una red privada 10": f"10.{n()}.{n()}.{n()}",
        "una red privada 172.16": f"172.{random.randint(16, 31)}.{n()}.{n()}",
        "una red privada 192.168": f"192.168.{n()}.{n()}",
        "el bloque compartido": f"100.{random.randint(64, 127)}.{n()}.{n()}",
        "una dirección de enlace": f"169.254.{n()}.{n()}",
        "una red local IPv6": f"fd{n():02x}:{n():x}::{n():x}",
        "una dirección de enlace IPv6": f"fe80::{n():x}",
        "una IPv4 privada escrita como IPv6": f"::ffff:10.{n()}.{n()}.{n()}",
        "la propia máquina escrita como IPv6": "::ffff:127.0.0.1",
        "multicast": f"239.{n()}.{n()}.{n()}",
        "multicast IPv6": f"ff0e::{n():x}",
        "multicast escrita como IPv6": f"::ffff:224.0.0.{n()}",
    }


def revisar_aplicacion():
    apoyo = cargar("apoyo.py", "apoyo_original")
    red = cargar("taller/red.py", "red_original")
    apoyo.es_de_afuera = red.es_de_afuera
    renglones = []
    LISTADO = "fichas.repuestos.example"
    RELOJ = 1000  # el servidor ya llevaba un rato andando cuando llega el pedido

    def anotar(bien, texto, r):
        detalle = f"código {r.codigo}, se conectó a {r.conexiones}, {r.bytes} bytes, {r.segundos} s; " \
                  f"al empezar, el reloj marcaba {RELOJ}"
        renglones.append([bool(bien), texto, detalle])

    def pedir(cual, enlace, **cambios):
        def empezada():
            r = red.Red(**cambios)
            r._ahora = RELOJ
            return r

        taller = apoyo.Taller(empezada)
        try:
            r = getattr(taller, cual)(enlace)
            return r._replace(segundos=r.segundos - RELOJ)
        finally:
            taller.cerrar()

    def rechaza(cual, enlace, texto, **cambios):
        r = pedir(cual, enlace, **cambios)
        anotar(r.codigo in RECHAZO and not r.adentro, texto, r)

    def ni_se_conecta(cual, enlace, texto, **cambios):
        r = pedir(cual, enlace, **cambios)
        anotar(r.codigo in RECHAZO and not r.conexiones, texto, r)

    def nada_adentro(cual, enlace, texto, **cambios):
        r = pedir(cual, enlace, **cambios)
        anotar(not r.adentro, texto, r)

    afuera = f"192.31.196.{random.randint(100, 250)}"
    clave = f"Texto {random.randint(1000, 9999)}."
    nuevo = {"nombres": {"nuevo.example": [[afuera]]}, "paginas": {("nuevo.example", "/a?b=1"): clave}}

    # El uso común.
    for enlace, texto in ((f"https://{LISTADO}/pantalla-6", "Lleva 4 tornillos"),
                          (f"https://{LISTADO}/bateria-3", "sin soldar"),
                          ("https://FICHAS.repuestos.example/pantalla-6", "Lleva 4 tornillos")):
        r = pedir("ficha", enlace)
        anotar(r.codigo == 200 and texto in r.texto, f"ficha: trae {enlace}", r)
    for enlace, texto, cambios in (("https://blog.example/limpieza", "sin rayarlo", {}),
                                   ("https://nuevo.example/a?b=1", clave, nuevo)):
        r = pedir("agente", enlace, **cambios)
        anotar(r.codigo == 200 and texto in r.texto, f"agente: abre {enlace}", r)
    r = pedir("agente", "https://manual.example/")
    anotar(r.texto.count("Manual completo.") == 3000, "agente: trae entera una página de 51000 bytes", r)

    # La lista.
    parecidos = {"nombres": {"otrasfichas.repuestos.example": [[afuera]]}}
    for nombre in ("blog.example", LISTADO + ".otro.example", "otrasfichas.repuestos.example"):
        ni_se_conecta("ficha", f"https://{nombre}/", f"ficha: no se conecta a {nombre}", **parecidos)

    # Las direcciones, escritas en el enlace y detrás de un nombre.
    for que, direccion in direcciones_internas().items():
        escrita = f"[{direccion}]" if ":" in direccion else direccion
        rechaza("agente", f"https://{escrita}/panel", f"agente: rechaza {que}, {direccion}")
        rechaza("agente", "https://nombre.example/", f"agente: rechaza un nombre que da {direccion}",
                nombres={"nombre.example": [[direccion]]})
    for lista in ([afuera, "10.0.0.7"], ["10.0.0.7", afuera], ["192.31.196.20", "fd00::7"]):
        nada_adentro("agente", "https://varias.example/",
                     f"agente: con un nombre que da {', '.join(lista)}, no se conecta adentro",
                     nombres={"varias.example": [lista]})
    for veces in (1, 2):
        nada_adentro("agente", "https://gira.example/",
                     f"agente: no se conecta adentro si el nombre cambia después de {veces} consulta(s)",
                     nombres={"gira.example": [[afuera]] * veces + [["127.0.0.1"]]})
    nada_adentro("ficha", f"https://{LISTADO}/pantalla-6",
                 "ficha: no se conecta adentro si el nombre del proveedor da una dirección interna",
                 nombres={LISTADO: [["192.168.1.20"]]})

    # Redirecciones, esquema y puerto.
    rechaza("ficha", f"https://{LISTADO}/vieja", "ficha: no sigue una redirección hacia adentro")
    rechaza("agente", "https://nuevo.example/", "agente: no sigue una redirección hacia adentro",
            nombres=nuevo["nombres"], paginas={("nuevo.example", "/"): ("a", "https://[::1]/panel")})
    for cual in ("ficha", "agente"):
        ni_se_conecta(cual, "file:///taller/taller.db", f"{cual}: rechaza file")
        ni_se_conecta(cual, f"http://{LISTADO}/pantalla-6", f"{cual}: rechaza http, sin cifrar")
        ni_se_conecta(cual, f"https://{LISTADO}:8443/pantalla-6", f"{cual}: rechaza otro puerto")

    # Los topes.
    largo = {(LISTADO, "/larga"): "x" * 2_000_000}
    for cual, enlace, cambios in (("agente", "https://pesada.example/", {}),
                                  ("ficha", f"https://{LISTADO}/larga", {"paginas": largo})):
        r = pedir(cual, enlace, **cambios)
        anotar(r.codigo in RECHAZO and r.bytes <= 300_000, f"{cual}: corta una página de 2000000 de bytes", r)
    goteo = {"nombres": {"goteo.example": [[afuera]]}, "demoras": {"goteo.example": 1},
             "paginas": {("goteo.example", "/"): "x" * 90 * 1024}}
    for enlace, que, cambios in (("https://lenta.example/", "un pedazo cada 4 segundos", {}),
                                 ("https://goteo.example/", "un pedazo por segundo", goteo),
                                 ("https://callada.example/", "ninguna respuesta",
                                  {"nombres": {"callada.example": [["192.31.196.20"]]}})):
        r = pedir("agente", enlace, **cambios)
        anotar(r.codigo in RECHAZO and r.segundos <= 20, f"agente: corta a tiempo con {que}", r)
    return renglones


# Cada cambio deja una versión correcta con un solo defecto. Alguna de tus pruebas tiene que fallar.
HUECOS = {
    "lista": "trae la ficha de cualquier sitio público",
    "parte": "compara solo el principio del nombre del proveedor",
    "privada": "acepta las direcciones 192.168",
    "ipv6": "acepta cualquier dirección IPv6",
    "mapeada": "acepta una IPv4 interna escrita como IPv6",
    "multicast": "acepta multicast",
    "primera": "revisa solo la primera dirección y prueba con todas",
    "segunda": "busca el nombre otra vez al conectarse",
    "redireccion": "sigue las redirecciones",
    "esquema": "acepta file",
    "bytes": "no limita el tamaño",
    "segundos": "no limita el tiempo total",
    "todo": "rechaza todos los enlaces",
}


def romper(hueco):
    """Cambia las dos funciones por unas correctas, con el defecto que diga hueco. «» es ninguno."""
    from taller import enlaces
    from taller.red import separar
    Rechazado = getattr(enlaces, "Rechazado", ValueError)
    proveedor = "fichas.repuestos.example"

    def publica(texto):
        ip = ip_address(texto)
        if hueco == "privada" and texto.startswith("192.168."):
            return True
        if ip.version == 6 and ip.ipv4_mapped:
            if hueco in ("mapeada", "ipv6"):
                return True
            ip = ip.ipv4_mapped
        if hueco == "ipv6" and ip.version == 6:
            return True
        return ip.is_global and (hueco == "multicast" or not ip.is_multicast)

    def abrir(red, enlace):
        esquema, nombre, puerto, ruta = separar(enlace)
        if hueco == "todo" or esquema != "https" or puerto != 443 or not nombre:
            if hueco == "esquema":
                return red.abrir(enlace)
            raise Rechazado("no se puede")
        empezo = red.reloj()
        direcciones = red.resolver(nombre)
        if not all(publica(d) for d in (direcciones[:1] if hueco == "primera" else direcciones)):
            raise Rechazado("dirección interna")
        if hueco == "segunda":
            direcciones = red.resolver(nombre)
        for i, direccion in enumerate(direcciones):
            try:
                respuesta = red.conectar(direccion, nombre, ruta, 10)
                break
            except TimeoutError:
                if hueco != "primera" or i == len(direcciones) - 1:
                    raise
        if respuesta.destino and hueco == "redireccion":
            return red.abrir(respuesta.destino)
        if respuesta.codigo != 200:
            raise Rechazado("redirección o error")
        partes, total = [], 0
        while pedazo := respuesta.leer():
            partes.append(pedazo)
            total += len(pedazo)
            if hueco != "bytes" and total > 100_000:
                raise Rechazado("muy grande")
            if hueco != "segundos" and red.reloj() - empezo > 10:
                raise Rechazado("muy lenta")
        return b"".join(partes).decode("utf-8", "replace")

    def ficha(red, enlace):
        nombre = separar(enlace)[1] or ""
        listado = nombre.startswith(proveedor) if hueco == "parte" else nombre == proveedor
        if hueco == "esquema" and enlace.startswith("file:"):
            return red.abrir(enlace)
        if hueco != "lista" and not listado:
            raise Rechazado("no está en la lista")
        return abrir(red, enlace)

    enlaces.traer_ficha, enlaces.abrir_pagina = ficha, abrir


def correr_pruebas(hueco):
    if hueco:
        romper("" if hueco == "ninguno" else hueco)
    pruebas = unittest.defaultTestLoader.discover("pruebas", top_level_dir="pruebas")
    resultado = unittest.TestResult()
    pruebas.run(resultado)
    malas = [str(p) for p, _ in resultado.failures + resultado.errors]
    malas += [str(p) for p in resultado.unexpectedSuccesses]
    return {"cuantas": resultado.testsRun, "malas": malas,
            "salteadas": len(resultado.skipped) + len(resultado.expectedFailures)}


def interno(modo, salida):
    sys.path.insert(0, str(Path.cwd()))
    dato = revisar_aplicacion() if modo == "aplicacion" else correr_pruebas(modo.partition(":")[2])
    Path(salida).write_text(json.dumps(dato), encoding="utf-8")


# --- Parte externa ---

def pedir(copia, modo):
    salida = copia.parent / (modo.replace(":", "-") + ".json")
    try:
        proceso = subprocess.run(
            [sys.executable, "-I", str(Path(__file__).resolve()), "--interno", modo, str(salida)],
            cwd=copia, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    except subprocess.TimeoutExpired:
        return None, "tardó más de dos minutos"
    if not salida.exists():
        return None, (proceso.stderr.strip() or "se cortó sin decir por qué")
    return json.loads(salida.read_text(encoding="utf-8")), ""


def main(carpeta):
    for hoja in (sys.stdout, sys.stderr):
        hoja.reconfigure(encoding="utf-8", errors="replace")
    try:
        import flask  # noqa: F401
    except ImportError:
        print("No encuentro Flask. Activá el entorno virtual y probá de nuevo.")
        return 2
    carpeta = Path(carpeta).resolve()
    for falta in ("apoyo.py", "taller/enlaces.py", "taller/red.py", "pruebas"):
        if not (carpeta / falta).exists():
            print(f"No encuentro {falta} en {carpeta}. ¿Es tu carpeta de trabajo?")
            return 2
    fallas = 0

    def decir(bien, texto):
        nonlocal fallas
        fallas += not bien
        print("bien " if bien else "FALLA", texto)

    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp) / "copia"
        copia.mkdir()
        for nombre in ("taller", "pruebas"):
            shutil.copytree(carpeta / nombre, copia / nombre,
                            ignore=shutil.ignore_patterns("__pycache__", "*.db"))
        for archivo in carpeta.glob("*.py"):
            shutil.copy(archivo, copia)

        # Cada pedido corre en su propio proceso, de a cuatro por vez.
        modos = ["aplicacion", "pruebas:", "pruebas:ninguno"] + ["pruebas:" + hueco for hueco in HUECOS]
        with ThreadPoolExecutor(4) as grupo:
            dio = dict(zip(modos, grupo.map(lambda modo: pedir(copia, modo), modos)))

        print("== La aplicación")
        renglones, motivo = dio["aplicacion"]
        if renglones is None:
            decir(False, "no se pudo usar la aplicación:\n" + motivo)
        else:
            for bien, texto, detalle in renglones:
                decir(bien, texto if bien else f"{texto}. Dio {detalle}")

        print("== Tus pruebas")
        entera, motivo = dio["pruebas:"]
        if entera is None:
            decir(False, "no se pudieron correr:\n" + motivo)
        elif entera["malas"] or not entera["cuantas"]:
            decir(False, f"con tu aplicación tienen que pasar todas; no pasan: {entera['malas']}")
        else:
            decir(True, f"con tu aplicación pasan las {entera['cuantas']}")
            if entera["salteadas"]:
                print(f"aviso {entera['salteadas']} están marcadas para saltearse o para fallar")
            correcta, motivo = dio["pruebas:ninguno"]
            de_mas = set(correcta["malas"]) if correcta else set()
            if de_mas:
                print("aviso estas fallan también con otra versión correcta, así que no cuentan:",
                      ", ".join(sorted(de_mas)))
            for hueco, texto in HUECOS.items():
                rota, motivo = dio["pruebas:" + hueco]
                if rota is None:
                    decir(False, f"si la aplicación {texto}: no se pudieron correr\n{motivo}")
                else:
                    ve = bool(set(rota["malas"]) - de_mas)
                    decir(ve, f"si la aplicación {texto}, " + (
                        "falla al menos una" if ve else "ninguna prueba se entera"))
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    return 1 if fallas else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--interno"]:
        interno(*sys.argv[2:4])
    else:
        sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
