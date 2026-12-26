"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador."""
import http.cookiejar
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from ipaddress import ip_address
from pathlib import Path

lab, tmp = Path(sys.argv[1]), Path(sys.argv[2])
clase = lab.parent.parent / "clases" / "12-cuando-el-servidor-busca-una-direccion"
inicial = lab / "inicial"
BLOQUE = re.compile(r"^```python\n(.*?)^```$", re.M | re.S)
problemas = []


def leer(nombre, sufijo=""):
    archivo = clase / f"{nombre}{sufijo}.md"
    return archivo.read_text("utf-8") if archivo.exists() else ""


def bloque(archivo, *marcas):
    hallados = [b for b in BLOQUE.findall(leer(archivo)) if all(m in b for m in marcas)]
    assert len(hallados) == 1, f"{archivo}: {len(hallados)} bloques con {marcas!r}"
    return hallados[0]


def pedir(condicion, texto):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)


def mostrar(titulo, salida, archivo="solucion-practica"):
    print(f"\n--- {titulo}\n{salida}--- fin", flush=True)
    for sufijo in ("", ".en"):
        if f"```text\n{salida}```" not in leer(archivo, sufijo):
            problemas.append(f"{archivo}{sufijo}.md no trae la salida de «{titulo}»")


def correr(carpeta, *args):
    return subprocess.run([sys.executable, "-X", "utf8", *args], cwd=carpeta, text=True, encoding="utf-8",
                          timeout=120, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout


def cambiar(texto, viejo, nuevo):
    assert texto.count(viejo) == 1, f"{texto.count(viejo)} veces: {viejo!r}"
    return texto.replace(viejo, nuevo)


def poner(base, piezas):
    """base con las funciones de piezas en lugar de las que tenía con ese nombre."""
    for nombre in re.findall(r"^def (\w+)", piezas, re.M):
        base = re.sub(rf"^def {nombre}\(.*?(?=^\S|\Z)", "", base, flags=re.M | re.S)
    return base.rstrip() + "\n\n\n" + piezas


print(sys.version, "| Flask", version("flask"))

for archivo in ("lectura-1", "lectura-2", "lectura-3", "practica", "solucion-practica"):
    pedir(BLOQUE.findall(leer(archivo)) == BLOQUE.findall(leer(archivo, ".en")),
          f"{archivo}: mismos programas en ES y EN")

# Las etapas de la solución.
S = "solucion-practica"
INICIAL = (inicial / "taller" / "enlaces.py").read_text("utf-8")
PRUEBAS = (inicial / "pruebas" / "test_enlaces.py").read_text("utf-8")
LISTA = poner(INICIAL, bloque(S, "PROVEEDORES = {"))
INTENTO = poner(LISTA, bloque(S, "def es_publica"))
FIJADA = poner(INTENTO, bloque(S, "MAX_SEGUNDOS = 10"))
FINAL = poner(FIJADA, bloque(S, "MAX_BYTES = "))
P_LISTA = bloque(S, "def test_la_ficha_es_solo_de_la_lista")
P_ADENTRO = bloque(S, "def test_el_agente_no_se_conecta_adentro")
P_TOPES = bloque(S, "def test_una_pagina_enorme_se_corta")
ADENTRO = bloque(S, "ADENTRO = [")


def pruebas(*partes):
    texto = cambiar(PRUEBAS, "    # Escribí acá tus pruebas.\n", "\n".join(partes))
    return cambiar(texto, "class Enlaces(", ADENTRO + "\n\nclass Enlaces(")


TODAS = pruebas(P_LISTA, P_ADENTRO, P_TOPES)


def armar(nombre, enlaces=INICIAL, prueba=PRUEBAS):
    carpeta = tmp / nombre
    shutil.copytree(inicial, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
    (carpeta / "taller" / "enlaces.py").write_text(enlaces, "utf-8")
    (carpeta / "pruebas" / "test_enlaces.py").write_text(prueba, "utf-8")
    return carpeta


def letras(salida, cuales):
    return "".join(b for b in re.split(r"(?m)^(?=[A-Z] )", salida) if b[:1] and b[0] in cuales)


def adentro(salida):
    """Las letras que tocaron algo interno."""
    return "".join(b[0] for b in re.split(r"(?m)^(?=[A-Z] )", salida) if b and re.search(
        r"se conectó a:.*(127\.0\.0\.1|192\.168|fd12|224\.|archivo)", b))


# direcciones.py y explorar.py. No necesitan Flask.
mostrar("direcciones", correr(inicial, "direcciones.py"))
antes = correr(armar("e0"), "explorar.py", "ficha")
mostrar("inicial", antes)
pedir(antes == correr(tmp / "e0", "explorar.py", "agente"), "antes, las dos funciones dan lo mismo")
pedir(adentro(antes) == "BCDEFGHJK", f"antes llegan: {adentro(antes)}")
lista = correr(armar("e1", LISTA), "explorar.py", "ficha")
mostrar("lista", letras(lista, "AJ"))
pedir(lista.count("nada\n   resultado:    Rechazado: no es un proveedor de la lista\n") == 11, "la lista rechaza once")
intento = correr(armar("e2", INTENTO), "explorar.py", "agente")
mostrar("intento", letras(intento, "IJ"))
pedir(adentro(intento) == "IJ", f"primer intento: llegan {adentro(intento)}")
fijada = correr(armar("e3", FIJADA), "explorar.py", "agente")
mostrar("fijada", letras(fijada, "IJ"))
pedir(adentro(fijada) == "", "segundo intento: no llega ninguno")
buena = armar("buena", FINAL, TODAS)
mostrar("final-agente", correr(buena, "explorar.py", "agente"))
ficha = correr(buena, "explorar.py", "ficha")
mostrar("final-ficha", letras(ficha, "AJ"))
pedir(ficha.count("se conectó a: nada") == 11, "ficha: los otros once, nada")

# Lo que se afirma alrededor.
pedir(ip_address("64:ff9b::7f00:1").is_global, "64:ff9b::7f00:1 da verdadero en is_global")
pedir(not ip_address("::ffff:127.0.0.1").is_global, "::ffff:127.0.0.1 da falso en is_global")

espacio = {}
exec(bloque("lectura-1", "SERVICIOS = {"), espacio)
for enlace, esperado in (("https://clima.example/hoy", True), ("https://CLIMA.example/", True),
                         ("https://otro.example/?de=clima.example", False),
                         ("https://clima.example.otro.example/", False), ("file:///clima.example", False),
                         ("http://clima.example/", False)):
    pedir(espacio["nombre_permitido"](enlace) is esperado, f"lectura 1: {enlace} da {esperado}")
espacio = {"ip_address": ip_address, "Rechazado": ValueError}
exec(bloque("lectura-2", "def revisar(").replace("____", "ip.is_multicast"), espacio)
for direccion, pasa in (("192.31.196.10", True), ("2620:4f:8000::50", True), ("127.0.0.1", False),
                        ("::1", False), ("10.0.0.5", False), ("192.168.1.20", False), ("fd12:3456:789a::5", False),
                        ("169.254.0.9", False), ("fe80::5", False), ("100.64.0.1", False),
                        ("224.0.0.1", False), ("::ffff:127.0.0.1", False), ("::ffff:224.0.0.1", False)):
    try:
        espacio["revisar"]([direccion])
        dio = True
    except ValueError:
        dio = False
    pedir(dio is pasa, f"lectura 2: {direccion} {'pasa' if pasa else 'se rechaza'}")

# Parte 7.
sys.path.insert(0, str(buena))
from taller import enlaces, red as simulada  # noqa: E402

espacio = {"separar": simulada.separar, "Rechazado": enlaces.Rechazado, "ip_address": ip_address,
           "leer_todo": enlaces.leer_todo}
exec(bloque("practica", "def traer_foto("), espacio)
P = "192.31.196.40"
CLUB = {"A": ("uno.example", [[P]]), "B": ("dos.example", [["192.168.0.9", P]]),
        "C": ("tres.example", [[P, "192.168.0.9"]]), "D": ("cuatro.example", [["100.64.0.9"]]),
        "E": ("cinco.example", [[P], ["127.0.0.1"]]), "F": ("seis.example", [[P]])}
paginas = {(nombre, "/"): "Una foto." for nombre, _ in CLUB.values()}
paginas["seis.example", "/"] = ("a", "https://192.168.0.9/")
simulada.INTERNO = "Algo de adentro."
salida = ""
for letra, (nombre, respuestas) in CLUB.items():
    prueba = simulada.Red({nombre: respuestas}, paginas)
    try:
        dio = espacio["traer_foto"](prueba, f"https://{nombre}/")
    except ValueError as error:
        dio = f"Rechazado: {error}"
    salida += f"{letra} -> {', '.join(prueba.conexiones) or 'nada'} | {dio}\n"
mostrar("club", salida)


def unittest(carpeta):
    return correr(carpeta, "-m", "unittest", "discover", "-s", "pruebas")


def renglones(salida):
    salida = re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", salida, flags=re.M)
    return "".join(re.findall(r"^(?:FAIL|ERROR|AssertionError|Ran|OK).*\n", salida, re.M))


# Partes 3 a 5: en rojo y en verde.
mostrar("rojo-lista", renglones(unittest(armar("r1", prueba=pruebas(P_LISTA)))))
print("\n--- después de la lista\n" + renglones(unittest(armar("r1b", LISTA, pruebas(P_LISTA)))))
mostrar("rojo-agente", renglones(unittest(armar("r2", LISTA, pruebas(P_LISTA, P_ADENTRO)))))
print("\n--- primer intento\n" + renglones(unittest(armar("r2b", INTENTO, pruebas(P_LISTA, P_ADENTRO)))))
mostrar("rojo-topes", renglones(unittest(armar("r3", FIJADA, TODAS))))
mostrar("verde", re.sub(r"^(Ran \d+ tests?) in .*$", r"\1", unittest(buena), flags=re.M))


def verificar(carpeta):
    r = subprocess.run(["sh", str(lab / "check.sh"), str(carpeta)], text=True, encoding="utf-8",
                       timeout=600, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode, r.stdout


codigo, texto = verificar(buena)
print("\n--- check.sh con la solución\n" + texto)
pedir(codigo == 0 and texto.endswith("Todo bien.\n"), "acepta la solución")
print("\n--- check.sh con la copia inicial\n" + verificar(armar("sin-tocar"))[1])

# El servidor optativo, por HTTP y solo en 127.0.0.1.
RAIZ = "http://127.0.0.1:8018"


def entrar(nombre, clave):
    """Una función que pide páginas con la cuenta que entró, como un navegador."""
    abrir = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())).open

    def ir(ruta, datos=None):
        cuerpo = None if datos is None else urllib.parse.urlencode(datos).encode()
        return abrir(urllib.request.Request(RAIZ + ruta, cuerpo, {"Origin": RAIZ}), timeout=10).read().decode()
    ir("/ingresar", {"nombre": nombre, "clave": clave})
    return ir


proceso = subprocess.Popen([sys.executable, "-u", "servir.py"], cwd=armar("servir", FINAL), text=True,
                           encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
try:
    claves, renglon = {}, proceso.stdout.readline()
    while renglon and "Running on" not in renglon:
        if len(renglon.split()) == 2:
            claves.update([renglon.split()])
        renglon = proceso.stdout.readline()
    pedir(RAIZ in renglon, "servir.py escucha en 127.0.0.1:8018")
    ana, tomas = entrar("ana", claves["ana"]), entrar("tomas", claves["tomas"])
    pedir('action="/repuestos/ficha"' in tomas("/"), "la página de Tomás trae el formulario")
    pedir("Lleva 4 tornillos" in tomas("/repuestos/ficha", {"enlace": "https://fichas.repuestos.example/pantalla-6"}),
          "la ficha anda en el servidor")
    pedir('action="/reparaciones/1/agente"' in ana("/reparaciones/1/comentarios",
                                                  {"texto": "https://blog.example/limpieza"}),
          "con un comentario aparece el botón del agente")
    pedir("sin rayarlo" in tomas("/reparaciones/1/agente", {}), "el agente abre el enlace de Ana")
finally:
    proceso.terminate()
    proceso.wait(timeout=10)

# Otras maneras correctas.
FALLO = "        if not es_publica(direccion):\n            raise Rechazado(f\"dirección no pública: {direccion}\")\n"
FILTRA = cambiar(cambiar(FINAL, "    for direccion in direcciones:\n" + FALLO,
                         "    direcciones = [d for d in direcciones if es_publica(d)]\n    if not direcciones:\n"
                         "        raise Rechazado(\"ninguna es pública\")\n"), "nombre not in PROVEEDORES",
                 "nombre not in list(PROVEEDORES)")
CONECTA = "    respuesta = red.conectar(direcciones[0], nombre, ruta, MAX_SEGUNDOS)\n"
VARIAS = cambiar(FINAL, CONECTA, """    respuesta = None
    for direccion in direcciones:
        try:
            respuesta = red.conectar(direccion, nombre, ruta, MAX_SEGUNDOS / 2)
            break
        except TimeoutError:
            continue
    if respuesta is None:
        raise Rechazado("no contestó")
""")
CODIGO = "    if respuesta.codigo != 200:\n        raise Rechazado(f\"contestó {respuesta.codigo}\")\n"
SIGUE = cambiar(cambiar(FINAL, "def abrir_publica(red, enlace):", "def abrir_publica(red, enlace, saltos=3):"), CODIGO,
                "    if respuesta.destino and saltos:\n"
                "        return abrir_publica(red, respuesta.destino, saltos - 1)\n" + CODIGO)
SIN_MAPEADAS = cambiar(FINAL, "        ip = ip.ipv4_mapped\n", "        return False\n")
ACEPTA = {
    "usar solo las públicas": (FILTRA, TODAS),
    "probar con la siguiente dirección pública": (VARIAS, TODAS),
    "seguir redirecciones revisando cada una": (SIGUE, TODAS),
    "rechazar toda IPv4 escrita como IPv6": (SIN_MAPEADAS, TODAS),
    "una prueba de más que pide un texto propio": (FINAL, cambiar(
        TODAS, "\n\nif __name__", '''
    def test_mi_texto(self):
        from taller import enlaces, red
        with self.assertRaisesRegex(enlaces.Rechazado, "de la lista"):
            enlaces.traer_ficha(red.Red(), "https://blog.example/")


if __name__''')),
}

SOLO_PRIMERA = cambiar(VARIAS, "for direccion in direcciones:\n" + FALLO, "for direccion in direcciones[:1]:\n" + FALLO)
RECHAZA = {
    "la copia inicial con buenas pruebas": (INICIAL, TODAS),
    "la lista sola": (LISTA, TODAS),
    "revisar y después abrir": (INTENTO, TODAS),
    "sin topes": (FIJADA, TODAS),
    "la ficha con red.abrir": (poner(FINAL, bloque(S, "PROVEEDORES = {").split("\n\n\n")[1]), TODAS),
    "la ficha sin lista": (cambiar(FINAL, "nombre not in PROVEEDORES", "False"), TODAS),
    "el agente con la lista": (cambiar(FINAL, "    return abrir_publica(red, enlace)\n\n\nMAX_BYTES",
                                       "    return traer_ficha(red, enlace)\n\n\nMAX_BYTES"), TODAS),
    "el nombre por el final": (cambiar(FINAL, "nombre not in PROVEEDORES",
                                       "not (nombre or '').endswith('fichas.repuestos.example')"), TODAS),
    "el nombre adentro del enlace": (cambiar(FINAL, "nombre not in PROVEEDORES",
                                             "'fichas.repuestos.example' not in enlace"), TODAS),
    "is_private": (cambiar(FINAL, "ip.is_global and", "not ip.is_private and"), TODAS),
    "sin multicast": (cambiar(FINAL, " and not ip.is_multicast", ""), TODAS),
    "sin la IPv4 de adentro": (cambiar(FINAL, "        ip = ip.ipv4_mapped\n", "        return True\n"), TODAS),
    "mira solo la primera y prueba todas": (SOLO_PRIMERA, TODAS),
    "acepta http": (cambiar(FINAL, 'esquema != "https" or puerto != 443', 'esquema not in ("http", "https")'), TODAS),
    "sin tope de tamaño": (cambiar(FINAL, "MAX_BYTES = 100_000", "MAX_BYTES = 10**9"), TODAS),
    "sin tiempo total": (cambiar(FINAL, "red.reloj() - empezo > MAX_SEGUNDOS", "False"), TODAS),
    "sin la hora de inicio": (cambiar(FINAL, "red.reloj() - empezo >", "red.reloj() >"), TODAS),
    "corta páginas comunes": (cambiar(FINAL, "MAX_BYTES = 100_000", "MAX_BYTES = 20_000"), TODAS),
    "rechaza todo": (cambiar(FINAL, "    empezo = red.reloj()\n", "    raise Rechazado('no')\n"), TODAS),
    "solo las pruebas de modelo": (FINAL, PRUEBAS),
    "pruebas sin los topes": (FINAL, pruebas(P_LISTA, P_ADENTRO)),
    "pruebas sin el agente": (FINAL, pruebas(P_LISTA, P_TOPES)),
    "pruebas sin la lista": (FINAL, pruebas(P_ADENTRO, P_TOPES)),
}


def caso(datos):
    i, (nombre, (enlaces, prueba)) = datos
    return nombre, *verificar(armar(f"caso{i}", enlaces, prueba))


with ThreadPoolExecutor(3) as grupo:
    casos = list(ACEPTA.items()) + list(RECHAZA.items())
    for nombre, codigo, texto in grupo.map(caso, enumerate(casos)):
        bien = codigo == (0 if nombre in ACEPTA else 1)
        pedir(bien, f"{'acepta' if nombre in ACEPTA else 'rechaza'}: {nombre}")
        fallas = [r for r in texto.splitlines() if r.startswith("FALLA")]
        print("\n".join("      " + r[:200] for r in (fallas[:3] if bien else texto.splitlines())))

if problemas:
    print("\nPara arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo lo publicado coincide y el verificador distingue los casos.")
