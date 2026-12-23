"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta ni abre puertos.
"""
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

TEXTOS = ['Hola <script>document.title += " A"</script>',
          """<img src="" onerror="document.title += ' B'">""",
          "<strong>El taller se mudó</strong>", "1 < 2 & 'listo'"]
NONCE = re.compile(r"'nonce-([^']+)'")
# Lo que puede acompañar al nonce sin abrirle la puerta a otro código. Con un nonce, los
# navegadores ignoran 'unsafe-inline'.
ACOMPANAN = {"'strict-dynamic'", "'unsafe-inline'", "'report-sample'"}
# A otro sitio le mandan, a lo sumo, el origen.
SIN_RUTA = {"no-referrer", "origin", "origin-when-cross-origin", "same-origin", "strict-origin",
            "strict-origin-when-cross-origin"}
CON_RUTA = {"unsafe-url", "no-referrer-when-downgrade"}


# --- Leer una política ---

def leer_politicas(valores):
    """Una respuesta puede traer varias políticas: se aplican todas."""
    politicas = []
    for texto in ",".join(valores).split(","):
        politica = {}
        for directiva in texto.split(";"):
            palabras = directiva.split()
            if palabras:
                politica.setdefault(palabras[0].lower(), palabras[1:])  # si se repite, vale la primera
        if politica:
            politicas.append(politica)
    return politicas


def fuentes(politica, *nombres):
    """La primera directiva que esté. Si no está ninguna, None: no hay límite."""
    for nombre in nombres:
        if nombre in politica:
            return politica[nombre]
    return None


def solo_nonce(lista):
    if lista is None or not any(NONCE.fullmatch(f) for f in lista):
        return False
    resto = {f.lower() for f in lista if not NONCE.fullmatch(f)} - ACOMPANAN
    if "'strict-dynamic'" in {f.lower() for f in lista}:
        # Con esa palabra, los sitios, los esquemas y 'self' no cuentan.
        resto = {f for f in resto if f.startswith("'") and f != "'self'"}
    return not resto


def es(lista, *valores):
    return lista is not None and [f.lower() for f in lista] in [[v] for v in valores]


def limita_scripts(politica):
    bloques = fuentes(politica, "script-src-elem", "script-src", "default-src")
    atributos = fuentes(politica, "script-src-attr", "script-src", "default-src")
    todo = fuentes(politica, "script-src", "default-src")
    return (solo_nonce(bloques) and (es(atributos, "'none'") or solo_nonce(atributos))
            and (es(todo, "'none'") or solo_nonce(todo)))


REQUISITOS = {
    "script-src con nonce y sin otras fuentes": limita_scripts,
    "object-src 'none'": lambda p: es(fuentes(p, "object-src", "default-src"), "'none'"),
    "base-uri 'none'": lambda p: es(p.get("base-uri"), "'none'"),
    "frame-ancestors 'none'": lambda p: es(p.get("frame-ancestors"), "'none'", "'self'"),
}


def nonces_de(politicas):
    """Los nonces que valen para una etiqueta <script>: los que aceptan todas las políticas."""
    aceptan = [set(NONCE.findall(" ".join(lista))) for p in politicas
               if (lista := fuentes(p, "script-src-elem", "script-src", "default-src")) is not None]
    return set.intersection(*aceptan) if aceptan else set()


def faltas(respuesta):
    """Qué le falta a una respuesta."""
    politicas = leer_politicas(respuesta.headers.getlist("Content-Security-Policy"))
    if not politicas:
        malas = ["una Content-Security-Policy activa"]
    else:
        malas = [n for n, cumple in REQUISITOS.items() if not any(cumple(p) for p in politicas)]
    if respuesta.headers.get("X-Content-Type-Options", "").split(",")[0].strip().lower() != "nosniff":
        malas.append("X-Content-Type-Options: nosniff")
    valores = [v.strip().lower() for v in ",".join(respuesta.headers.getlist("Referrer-Policy")).split(",")]
    conocidos = [v for v in valores if v in SIN_RUTA | CON_RUTA]
    if not conocidos or conocidos[-1] not in SIN_RUTA:  # vale el último que el navegador conoce
        malas.append("una Referrer-Policy que no mande la ruta a otro sitio")
    return malas


def previsible(nonces):
    """Corto, o igual en casi todas las posiciones."""
    if min(map(len, nonces)) < 22:
        return True
    return sum(len(set(letras)) > 1 for letras in zip(*nonces)) < 20


class Pagina(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.scripts, self.en_linea, self.etiquetas, self.textos = [], [], [], []
        self.feed(html)
        self.close()
        self.texto = "".join(self.textos)

    def handle_starttag(self, etiqueta, atributos):
        self.etiquetas.append(etiqueta)
        if etiqueta == "script":
            self.scripts.append(dict(atributos))
        for nombre, valor in atributos:
            limpio = re.sub(r"[\x00-\x20]", "", valor or "").lower()
            if nombre.startswith("on") or limpio.startswith("javascript:"):
                self.en_linea.append(f"{etiqueta} {nombre}")

    def handle_data(self, texto):
        self.textos.append(texto)


# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---

def apoyo_de_la_clase():
    """El apoyo original: el de la carpeta puede tener cambios, y las pruebas usan ese."""
    archivo = Path(__file__).resolve().parent / "inicial" / "apoyo.py"
    definicion = importlib.util.spec_from_file_location("apoyo_de_la_clase", archivo)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def revisar_aplicacion():
    apoyo = apoyo_de_la_clase()
    renglones = []

    def anotar(bien, texto, detalle=""):
        renglones.append([bool(bien), texto, "" if bien else str(detalle)])

    taller = apoyo.Taller()
    try:
        ana, nadie = taller.cliente("ana"), taller.app.test_client()
        comentar = "/reparaciones/1/comentarios"
        limpia = Pagina(ana.get("/reparaciones/1").text)
        recorrido = [
            ("ingresar", 200, nadie.get("/ingresar")),
            ("la lista", 200, ana.get("/")),
            ("la lista, sin cuenta", 303, nadie.get("/")),
            ("una reparación", 200, ana.get("/reparaciones/1")),
            ("la página nueva", 200, ana.get("/reparaciones/nueva")),
            ("el resumen", 200, ana.get("/resumen")),
            ("un archivo", 200, ana.get("/static/costo.js")),
            ("un comentario vacío", 400, ana.post(comentar, data={"texto": ""})),
            ("un pedido de otro sitio", 403,
             ana.post(comentar, data={"texto": "x"}, headers={"Sec-Fetch-Site": "cross-site"})),
            ("una dirección que no existe", 404, ana.get("/no-existe")),
            ("una reparación ajena", 404, ana.get("/reparaciones/2")),
            ("un método que no va", 405, ana.delete("/ingresar")),
        ]
        entraron = [ana.post(comentar, data={"texto": t}).status_code for t in TEXTOS]
        con_textos = Pagina(ana.get("/reparaciones/1").text)
        taller.romper()
        recorrido.append(("una falla del servidor", 500, ana.get("/reparaciones/1")))
    finally:
        taller.cerrar()

    for nombre, codigo, respuesta in recorrido:
        anotar(respuesta.status_code == codigo, f"{nombre} contesta {codigo}", respuesta.status_code)
        malas = faltas(respuesta)
        anotar(not malas, f"{nombre}: trae las cabeceras", "falta " + "; ".join(malas))

    nonces = [min(nonces_de(leer_politicas(r.headers.getlist("Content-Security-Policy"))), default="")
              for _, _, r in recorrido]
    anotar(len(set(nonces)) == len(nonces), "el nonce cambia en cada respuesta", "hay repetidos o faltan")
    anotar(not previsible(nonces), "el nonce no se puede adivinar",
           "es corto o casi igual siempre: hacen falta 16 bytes al azar")

    for nombre, _, respuesta in recorrido:
        if nombre not in ("una reparación", "la página nueva", "la lista", "ingresar"):
            continue
        pagina = Pagina(respuesta.text)
        validos = nonces_de(leer_politicas(respuesta.headers.getlist("Content-Security-Policy")))
        sin = [s for s in pagina.scripts if s.get("nonce") not in validos]
        anotar(not sin, f"{nombre}: cada script lleva el nonce de su cabecera", sin)
        anotar(not pagina.en_linea, f"{nombre}: sin código en atributos", pagina.en_linea)
        if nombre in ("una reparación", "la página nueva"):
            anotar(pagina.scripts, f"{nombre}: conserva sus scripts", "no queda ninguno")

    anotar(set(entraron) == {303}, "los comentarios con signos se guardan", entraron)
    anotar(con_textos.etiquetas.count("li") == len(TEXTOS)
           and [e for e in con_textos.etiquetas if e != "li"] == [e for e in limpia.etiquetas if e != "li"],
           "un comentario no agrega etiquetas a la página", "el texto ajeno se lee como HTML")
    anotar(all(t in con_textos.texto for t in TEXTOS), "los comentarios se ven como se escribieron",
           "falta alguno, o cambió")

    otro = apoyo.Taller()
    try:
        otro.app.add_url_rule("/ajeno", "ajeno", lambda: "<script>ajeno</script>")
        crudo = Pagina(otro.app.test_client().get("/ajeno").text)
        anotar(crudo.scripts == [{}], "el nonce no se agrega solo a cualquier script",
               "un script que no está en tus plantillas también lo recibe")
    finally:
        otro.cerrar()
    return renglones


# Cada cambio rompe una sola cosa de lo que sale de la aplicación que recibe.
def sin(cabecera, codigo):
    return lambda ruta, estado, cabeceras, cuerpo: (
        [(n, v) for n, v in cabeceras if estado != codigo or n.lower() != cabecera], cuerpo)


def en_politicas(cabeceras, cambio):
    return [(n, cambio(v) if n.lower().startswith("content-security-policy") else v) for n, v in cabeceras]


def solo_aviso(ruta, estado, cabeceras, cuerpo):
    return [(n + "-Report-Only" if n.lower() == "content-security-policy" else n, v)
            for n, v in cabeceras], cuerpo


def sin_marco(ruta, estado, cabeceras, cuerpo):
    return en_politicas(cabeceras, lambda v: re.sub(r"(?i)frame-ancestors[^;,]*;?", "", v)), cuerpo


def los_nonces(cabeceras):
    return {x for n, v in cabeceras if n.lower().startswith("content-security-policy")
            for x in NONCE.findall(v)}


def nonce_fijo(ruta, estado, cabeceras, cuerpo):
    for valor in los_nonces(cabeceras):
        fijo = "A" * len(valor)
        cabeceras = en_politicas(cabeceras, lambda v, x=valor, f=fijo: v.replace(x, f))
        cuerpo = cuerpo.replace(valor.encode(), fijo.encode())
    return cabeceras, cuerpo


def otro_nonce(ruta, estado, cabeceras, cuerpo):
    for valor in los_nonces(cabeceras):
        cuerpo = cuerpo.replace(valor.encode(), b"B" * len(valor))
    return cabeceras, cuerpo


def sin_escape(ruta, estado, cabeceras, cuerpo):
    if re.fullmatch(r"/reparaciones/\d+", ruta):
        for signo, letra in ((b"&lt;", b"<"), (b"&gt;", b">"), (b"&#34;", b'"'), (b"&#39;", b"'")):
            cuerpo = cuerpo.replace(signo, letra)
    return cabeceras, cuerpo


HUECOS = {
    "csp404": ("no manda la política en el 404", sin("content-security-policy", 404)),
    "nosniff500": ("no manda nosniff en el 500", sin("x-content-type-options", 500)),
    "referrer200": ("no manda Referrer-Policy en el 200", sin("referrer-policy", 200)),
    "aviso": ("manda la política en solo aviso", solo_aviso),
    "marco": ("no manda frame-ancestors", sin_marco),
    "fijo": ("repite el nonce", nonce_fijo),
    "otro": ("pone en la página otro nonce", otro_nonce),
    "escape": ("muestra los comentarios sin escape", sin_escape),
}


def romper(hueco):
    """Hace que create_app devuelva la aplicación de la carpeta con un solo cambio en lo que sale."""
    import taller
    original, cambio = taller.create_app, HUECOS[hueco][1]

    def create_app(config=None):
        app = original(config)
        adentro = app.wsgi_app

        def afuera(entorno, start_response):
            visto = {}

            def guardar(estado, cabeceras, exc_info=None):
                visto.update(estado=estado, cabeceras=cabeceras)
                return lambda _: None
            partes = adentro(entorno, guardar)
            try:
                cuerpo = b"".join(partes)
            finally:
                if hasattr(partes, "close"):
                    partes.close()
            cabeceras, cuerpo = cambio(entorno["PATH_INFO"], int(visto["estado"][:3]),
                                       visto["cabeceras"], cuerpo)
            cabeceras = [(n, v) for n, v in cabeceras if n.lower() != "content-length"]
            start_response(visto["estado"], [*cabeceras, ("Content-Length", str(len(cuerpo)))])
            return [cuerpo]
        app.wsgi_app = afuera
        return app
    taller.create_app = create_app


def correr_pruebas(hueco):
    if hueco:
        romper(hueco)
    grupo = unittest.TestLoader().discover("pruebas", pattern="test*.py")
    resultado = unittest.TestResult()
    grupo.run(resultado)
    malas = resultado.failures + resultado.errors
    return {
        "cuantas": resultado.testsRun,
        "bien": resultado.wasSuccessful(),
        "malas": sorted({p.id().split(" ")[0] for p, _ in malas}),
        "salteadas": len(resultado.skipped) + len(resultado.expectedFailures),
    }


def interno(modo, salida):
    sys.path.insert(0, str(Path.cwd()))
    dato = revisar_aplicacion() if modo == "aplicacion" else correr_pruebas(modo.partition(":")[2])
    Path(salida).write_text(json.dumps(dato), encoding="utf-8")


# --- Parte externa ---

def pedir(copia, modo):
    salida = copia.parent / "resultado.json"
    salida.unlink(missing_ok=True)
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
    for falta in ("apoyo.py", "recorrer.py", "taller/__init__.py", "taller/cabeceras.py", "pruebas"):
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

        print("== La aplicación")
        renglones, motivo = pedir(copia, "aplicacion")
        if renglones is None:
            decir(False, "no se pudo usar la aplicación:\n" + motivo)
        else:
            for bien, texto, detalle in renglones:
                decir(bien, texto if bien else f"{texto} ({detalle})")

        print("== Tus pruebas")
        entera, motivo = pedir(copia, "pruebas:")
        if entera is None:
            decir(False, "no se pudieron correr:\n" + motivo)
        elif not entera["bien"] or not entera["cuantas"]:
            decir(False, f"con tu aplicación tienen que pasar todas; no pasan: {entera['malas']}")
        else:
            decir(True, f"con tu aplicación pasan las {entera['cuantas']}")
            if entera["salteadas"]:
                print(f"aviso {entera['salteadas']} están marcadas para saltearse o para fallar")
            for hueco, (texto, _) in HUECOS.items():
                rota, motivo = pedir(copia, "pruebas:" + hueco)
                if rota is None:
                    decir(False, f"si la aplicación {texto}: no se pudieron correr\n{motivo}")
                else:
                    decir(not rota["bien"], f"si la aplicación {texto}, " + (
                        "falla al menos una" if not rota["bien"] else "ninguna prueba se entera"))
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    return 1 if fallas else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--interno"]:
        interno(*sys.argv[2:4])
    else:
        sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
