"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import hashlib
import importlib.util
import io
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qsl, urlencode

SEGUROS = ("GET", "HEAD", "OPTIONS")
NUEVO = "nuevo@example.org"


# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---

def apoyo_de_la_clase():
    """El apoyo original: el de la carpeta puede tener cambios, y las pruebas usan ese."""
    archivo = Path(__file__).resolve().parent / "inicial" / "apoyo.py"
    definicion = importlib.util.spec_from_file_location("apoyo_de_la_clase", archivo)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def consultar(ruta, consulta, *valores):
    con = sqlite3.connect(ruta)
    con.row_factory = sqlite3.Row
    filas = [dict(f) for f in con.execute(consulta, valores).fetchall()]
    con.commit()
    con.close()
    return filas


def revisar_aplicacion():
    apoyo = apoyo_de_la_clase()
    propia, taller_url = apoyo.PROPIA, apoyo.TALLER
    renglones = []

    def anotar(bien, texto):
        renglones.append([bool(bien), texto])

    def revisar(titulo, funcion):
        taller = apoyo.Taller()
        try:
            funcion(taller)
        except Exception as error:  # una respuesta inesperada no tiene que esconder lo demás
            anotar(False, f"{titulo}: se cortó con {type(error).__name__}: {error}")
        finally:
            taller.cerrar()

    def cambia(taller, navegador, desde, ocultos, quien="ana"):
        """Manda un correo nuevo. ¿Quedó en la base? Después lo deja como estaba."""
        antes = taller.guardado(quien, "correo")
        navegador.pedir("POST", "/correo", desde, **{**ocultos, "correo": NUEVO})
        cambio = taller.guardado(quien, "correo") != antes
        consultar(taller.ruta, "UPDATE cuentas SET correo = ? WHERE nombre = ?", antes, quien)
        return cambio

    def uso_normal(taller):
        ana = taller.navegador("ana")
        anotar(ana.cookies, "se puede ingresar")
        anotar(cambia(taller, ana, propia, ana.ocultos("/correo")),
               "el formulario del correo sigue funcionando")
        formulario = re.search(r'''<form[^>]*action=["']?/avisos["' >].*?</form>''', ana.pedir("GET", "/cuenta").get_data(as_text=True), re.S)
        anotar(formulario and re.search(r"""value=["']?no\b|>\s*no\s*<""", formulario[0]),
               "«Mi cuenta» tiene un formulario para dejar de recibir avisos")
        for valor in ("no", "si"):
            ana.pedir("POST", "/avisos", **{**ana.ocultos("/avisos"), "recibir": valor})
            if taller.guardado("ana", "avisos") != valor:
                anotar(False, "el formulario de los avisos funciona, con POST")
                break
        else:
            anotar(True, "el formulario de los avisos funciona, con POST")
        ana.pedir("POST", "/salir", **ana.ocultos("/salir"))
        anotar(not ana.cookies and ana.pedir("GET", "/cuenta").status_code != 200, "«Salir» sigue funcionando")

    def lecturas(taller):
        ana = taller.navegador("ana")

        def foto():
            return [consultar(taller.ruta, f"SELECT * FROM {t} ORDER BY 1") for t in ("cuentas", "reparaciones")] \
                + consultar(taller.ruta, "SELECT huella, cuenta_id, token FROM sesiones ORDER BY huella")
        cambiaron = set()
        reglas = sorted({re.sub(r"<[^>]+>", "1", r.rule) for r in taller.app.url_map.iter_rules()
                         if r.endpoint != "static"} | {"/avisos"})
        for ruta in reglas:
            for metodo in ("GET", "HEAD"):
                for recibir in ("no", "si"):
                    antes = foto()
                    ana.pedir(metodo, f"{ruta}?recibir={recibir}&correo={NUEVO}")
                    if foto() != antes:
                        cambiaron.add(ruta)
        anotar(not cambiaron, "ningún GET cambia datos"
               + (f" (cambia: {', '.join(sorted(cambiaron))})" if cambiaron else ""))

    def origen(taller):
        ana = taller.navegador("ana")
        ocultos = ana.ocultos("/correo")
        casos = {
            "desde el mismo sitio y otro origen, con el token correcto": apoyo.MISMO_SITIO,
            "desde otro sitio, con el token correcto": apoyo.OTRO_SITIO,
            "con Sec-Fetch-Site: none, con el token correcto": {"Sec-Fetch-Site": "none"},
            "sin Sec-Fetch-Site y con Origin ajeno": {"Origin": apoyo.MISMO_SITIO["Origin"]},
            "sin Sec-Fetch-Site y con un Origin que empieza igual": {"Origin": taller_url + ".example.org"},
            "sin Sec-Fetch-Site y con Origin: null": {"Origin": "null"},
            "sin ninguna de las dos cabeceras": {},
        }
        for caso, desde in casos.items():
            anotar(not cambia(taller, ana, desde, ocultos), "no cambia el correo: " + caso)
        anotar(cambia(taller, ana, {"Origin": taller_url}, ocultos),
               "sin Sec-Fetch-Site y con el Origin del taller, el formulario funciona")
        for desde in (apoyo.MISMO_SITIO, apoyo.OTRO_SITIO):
            ana.pedir("POST", "/avisos", desde, **{**ana.ocultos("/avisos"), "recibir": "no"})
            ana.pedir("POST", "/salir", desde, **ana.ocultos("/salir"))
        anotar(taller.guardado("ana", "avisos") == "si" and ana.pedir("GET", "/cuenta").status_code == 200,
               "otra página tampoco cambia los avisos ni cierra la sesión")
        otro = taller.navegador()
        otro.ingresar("bruno", apoyo.OTRO_SITIO)
        otro.ingresar("bruno", apoyo.MISMO_SITIO)
        anotar(not otro.cookies, "otra página no puede mandar el formulario de ingreso")

    def token(taller):
        ana, telefono, bruno = (taller.navegador(c) for c in ("ana", "ana", "bruno"))
        bueno = ana.ocultos("/correo")
        if not any(bueno.values()):
            anotar(False, "el formulario del correo lleva un token")
            return
        anotar(True, "el formulario del correo lleva un token")
        valores = [str(v) for v in bueno.values()]
        anotar(not any(v in valores for v in ana.cookies.values()), "el token no es el identificador de la sesión")
        mal = {n: v[:-1] + ("A" if v[-1:] != "A" else "B") for n, v in bueno.items()}
        casos = {
            "sin token": {},
            "con el token vacío": dict.fromkeys(bueno, ""),
            "con el token cambiado en una letra": mal,
            "con el token de Bruno": bruno.ocultos("/correo"),
            "con el token de Ana en otro navegador": telefono.ocultos("/correo"),
        }
        for caso, ocultos in casos.items():
            anotar(not cambia(taller, ana, propia, ocultos), "no cambia el correo: " + caso)
        ana.pedir("POST", "/salir", **ana.ocultos("/salir"))
        ana.ingresar("ana")
        anotar(ana.cookies and not cambia(taller, ana, propia, bueno),
               "no cambia el correo: con el token de antes de salir y volver a entrar")
        ana.pedir("POST", "/avisos", recibir="no")
        ana.pedir("POST", "/salir")
        anotar(taller.guardado("ana", "avisos") == "si" and ana.pedir("GET", "/cuenta").status_code == 200,
               "los avisos y «Salir» también piden el token")

    def sesion_de_antes(taller):
        ana = taller.navegador("ana")
        consultar(taller.ruta, "UPDATE sesiones SET token = ''")
        nombres = ana.ocultos("/correo")
        anotar(not cambia(taller, ana, propia, {})
               and not cambia(taller, ana, propia, dict.fromkeys([*nombres, "token"], "")),
               "no cambia el correo: una sesión con el token vacío")

    revisar("uso normal", uso_normal)
    revisar("lecturas", lecturas)
    revisar("origen", origen)
    revisar("token", token)
    revisar("sesión de antes", sesion_de_antes)
    return renglones


# Cada cambio rompe una sola cosa de la aplicación que recibe. La prueba que la cuida tiene
# que fallar. Los dos últimos rechazan de más.
HUECOS = {
    "get": "cambia los avisos con un GET",
    "mismo_sitio": "acepta pedidos del mismo sitio y otro origen",
    "otro_sitio": "acepta pedidos de otro sitio",
    "origin": "acepta un Origin ajeno cuando falta Sec-Fetch-Site",
    "ninguna": "acepta un pedido sin ninguna de las dos cabeceras",
    "sin_token": "acepta el correo sin token",
    "token_viejo": "acepta un token de otra sesión de la misma cuenta",
    "token_ajeno": "acepta el token de otra cuenta",
    "avisos": "no revisa el formulario de los avisos",
    "exige_sec": "rechaza su propio formulario cuando falta Sec-Fetch-Site",
    "avisos_rotos": "rechaza su propio formulario de los avisos",
}


def con_hueco(app, hueco, apoyo):
    """Una capa por fuera de la aplicación, que deshace una sola regla."""
    from werkzeug.test import EnvironBuilder, run_wsgi_app
    adentro = app.wsgi_app
    vistos = {}  # cada token que salió, y de qué cuenta es

    def cuenta_de(environ):
        recibidas = dict(c.strip().partition("=")[::2] for c in environ.get("HTTP_COOKIE", "").split(";"))
        marca = hashlib.sha256(recibidas.get(app.config["COOKIE_NOMBRE"], "").encode()).hexdigest()
        filas = consultar(app.config["BASE"], "SELECT cuenta_id FROM sesiones WHERE huella = ?", marca)
        return filas[0]["cuenta_id"] if filas else None

    def anotar_tokens(html, cuenta):
        for ocultos in apoyo.Formularios(html).ocultos.values():
            for valor in ocultos.values():
                vistos.setdefault(valor, cuenta)

    def correctos(environ, ruta):
        """Los campos ocultos que la aplicación pone hoy en ese formulario."""
        pedido = EnvironBuilder("/cuenta", base_url=apoyo.TALLER, headers={"Cookie": environ.get("HTTP_COOKIE", "")})
        cuerpo, *_ = run_wsgi_app(adentro, pedido.get_environ())
        todos = apoyo.Formularios(b"".join(cuerpo).decode()).ocultos
        return {n: v for n, v in todos.get(ruta, {}).items() if n not in ("recibir", "correo")}

    def completar(environ, ruta):
        """Pone el token correcto cuando el que llegó es del tipo que este hueco deja pasar."""
        largo = int(environ.get("CONTENT_LENGTH") or 0)
        cuerpo = environ["wsgi.input"].read(largo)
        campos = dict(parse_qsl(cuerpo.decode(), keep_blank_values=True))
        cuenta = cuenta_de(environ)
        for nombre, bueno in correctos(environ, ruta).items():
            trajo = campos.get(nombre, "")
            conocido = trajo != bueno and trajo in vistos
            if (hueco == "avisos" or (hueco == "sin_token" and not trajo)
                    or (hueco == "token_viejo" and conocido and vistos[trajo] == cuenta)
                    or (hueco == "token_ajeno" and conocido and vistos[trajo] != cuenta)):
                campos[nombre] = bueno
        nuevo = urlencode(campos).encode()
        environ.update({"wsgi.input": io.BytesIO(nuevo), "CONTENT_LENGTH": str(len(nuevo)),
                        "CONTENT_TYPE": "application/x-www-form-urlencoded"})

    def wsgi(environ, start_response):
        ruta, sitio, origen = environ["PATH_INFO"], environ.get("HTTP_SEC_FETCH_SITE"), environ.get("HTTP_ORIGIN")
        propio = {"HTTP_SEC_FETCH_SITE": "same-origin", "HTTP_ORIGIN": apoyo.TALLER}
        ajeno = {"HTTP_SEC_FETCH_SITE": "cross-site", "HTTP_ORIGIN": "http://localhost:8019"}
        for fila in consultar(app.config["BASE"], "SELECT token, cuenta_id FROM sesiones"):
            if fila["token"]:
                vistos.setdefault(fila["token"], fila["cuenta_id"])
        cuenta = cuenta_de(environ)
        if environ["REQUEST_METHOD"] not in SEGUROS:
            if ((hueco == "mismo_sitio" and sitio == "same-site")
                    or (hueco == "otro_sitio" and sitio == "cross-site")
                    or (hueco == "origin" and sitio is None and origen not in (None, apoyo.TALLER))
                    or (hueco == "ninguna" and sitio is None and origen is None)
                    or (hueco == "avisos" and ruta == "/avisos")):
                environ.update(propio)
            elif ((hueco == "exige_sec" and sitio is None and origen == apoyo.TALLER)
                    or (hueco == "avisos_rotos" and ruta == "/avisos")):
                environ.update(ajeno)
            if (hueco == "avisos" and ruta == "/avisos") or (
                    hueco in ("sin_token", "token_viejo", "token_ajeno") and ruta == "/correo"):
                completar(environ, ruta)
        elif hueco == "get" and ruta == "/avisos" and cuenta is not None:
            recibir = dict(parse_qsl(environ.get("QUERY_STRING", ""))).get("recibir")
            if recibir in ("si", "no"):
                consultar(app.config["BASE"], "UPDATE cuentas SET avisos = ? WHERE id = ?", recibir, cuenta)
        salida = adentro(environ, start_response)
        try:
            partes = list(salida)
        finally:
            if hasattr(salida, "close"):
                salida.close()
        anotar_tokens(b"".join(partes).decode("utf-8", "replace"), cuenta)
        return partes
    return wsgi


def romper(hueco):
    """Hace que create_app devuelva la aplicación de la carpeta con un solo cambio."""
    import taller
    apoyo = apoyo_de_la_clase()
    original = taller.create_app

    def create_app(config=None):
        app = original(config)
        app.wsgi_app = con_hueco(app, hueco, apoyo)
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
    salida = copia.parent / f"{modo.replace(':', '-')}.json"  # uno por modo: corren a la vez
    try:
        proceso = subprocess.run(
            [sys.executable, "-I", str(Path(__file__).resolve()), "--interno", modo, str(salida)],
            cwd=copia, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
    except subprocess.TimeoutExpired:
        return None, "tardó más de tres minutos"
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
    for falta in ("apoyo.py", "taller/__init__.py", "taller/proteccion.py", "pruebas"):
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
            for bien, texto in renglones:
                decir(bien, texto)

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
            with ThreadPoolExecutor(4) as grupo:
                vistas = list(grupo.map(lambda hueco: pedir(copia, "pruebas:" + hueco), HUECOS))
            for texto, (rota, motivo) in zip(HUECOS.values(), vistas):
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
