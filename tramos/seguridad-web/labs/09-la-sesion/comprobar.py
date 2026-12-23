"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import hashlib
import importlib.util
import json
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SIN_USO = 30 * 60
TOTAL = 8 * 3600


# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---

def apoyo_de_la_clase():
    """El apoyo original: el de la carpeta puede tener cambios, y las pruebas usan ese."""
    archivo = Path(__file__).resolve().parent / "inicial" / "apoyo.py"
    definicion = importlib.util.spec_from_file_location("apoyo_de_la_clase", archivo)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def atributos(renglon):
    """El nombre de la cookie y sus atributos, en minúsculas. Un Set-Cookie por renglón."""
    par, *resto = (parte.strip() for parte in renglon.split(";"))
    pares = (parte.partition("=") for parte in resto)
    return par.partition("=")[0], {n.strip().lower(): v.strip().lower() for n, _, v in pares}


def falta_en_cookie(renglon):
    """Qué le falta a una cookie de producción."""
    nombre, puestos = atributos(renglon)
    falta = []
    if not nombre.startswith("__Host-"):
        falta.append("el prefijo __Host- en el nombre")
    if "secure" not in puestos:
        falta.append("Secure")
    if "httponly" not in puestos:
        falta.append("HttpOnly")
    if puestos.get("samesite") not in ("lax", "strict"):
        falta.append("SameSite, en Lax o en Strict")
    if puestos.get("path") != "/":
        falta.append("Path=/")
    if "domain" in puestos:
        falta.append("sacarle Domain")
    return falta


def revisar_aplicacion():
    apoyo = apoyo_de_la_clase()
    minuto, hora = apoyo.MINUTO, apoyo.HORA
    renglones = []

    def anotar(bien, texto):
        renglones.append([bool(bien), texto])

    def revisar(titulo, funcion, **config):
        taller = apoyo.Taller(**config)
        try:
            funcion(taller)
        except Exception as error:  # una respuesta inesperada no tiene que esconder lo demás
            anotar(False, f"{titulo}: se cortó con {type(error).__name__}: {error}")
        finally:
            taller.cerrar()

    def nacer(taller):
        ana = taller.navegador()
        ana.pedir("GET", "/reparaciones/1")
        copia = ana.copiar()
        llego = ana.ingresar("ana").location
        anotar(llego == "/reparaciones/1" and ana.adentro(),
               "quien entra sigue adentro y llega a la página que quería")
        anotar(not copia.adentro(), "al entrar: la cookie de antes no sirve")
        anotar(ana.copiar().adentro(), "una copia de la cookie de ahora sirve mientras dura la sesión")
        copia = ana.copiar()
        ana.ingresar("bruno")
        anotar(ana.adentro() and not copia.adentro(),
               "al entrar con otra cuenta en el mismo navegador, la sesión anterior termina")

    def entrar_tarde(taller):
        ana = taller.navegador()
        ana.pedir("GET", "/reparaciones/1")
        for _ in range(23):
            taller.reloj.adelantar(20 * minuto)
            ana.pedir("GET", "/ingresar")
        ana.ingresar("ana")
        taller.reloj.adelantar(25 * minuto)
        anotar(ana.adentro(), "las 8 horas se cuentan desde que entró, no desde la visita sin cuenta")

    def guardar(taller):
        ana = taller.navegador("ana")
        guardado = str(taller.sesiones())
        anotar(taller.sesiones() and not any(v in guardado for v in ana.cookies.values()),
               "en la base hay sesiones, y no el identificador")

    def quedarse_quieta(taller):
        ana = taller.navegador("ana")
        taller.reloj.adelantar(29 * minuto)
        anotar(ana.adentro(), "con 29 minutos sin uso, sigue adentro")
        taller.reloj.adelantar(31 * minuto)
        anotar(not ana.adentro(), "con 31 minutos sin uso, no entra")
        ana.ingresar("ana")
        anotar(ana.adentro(), "después de vencer, puede volver a entrar")

    def usar_seguido(taller):
        ana = taller.navegador("ana")
        siempre = True
        for _ in range(23):
            taller.reloj.adelantar(20 * minuto)
            siempre = ana.adentro() and siempre
        anotar(siempre, "con uso cada 20 minutos, sigue adentro a las 7 horas y 40")
        taller.reloj.adelantar(21 * minuto)
        anotar(not ana.adentro(), "a las 8 horas y 1 minuto no entra, aunque haya uso")

    def salir(taller):
        ana, telefono, bruno = (taller.navegador(c) for c in ("ana", "ana", "bruno"))
        copia = ana.copiar()
        ana.salir()
        anotar(not ana.cookies, "al salir: la respuesta borra la cookie del navegador")
        anotar(not copia.adentro(), "al salir: la copia no sirve")
        anotar(telefono.adentro() and bruno.adentro(),
               "al salir: siguen abiertos el otro navegador de Ana y el de Bruno")

    def cambiar(taller):
        ana, telefono, bruno = (taller.navegador(c) for c in ("ana", "ana", "bruno"))
        copia = ana.copiar()
        ana.pedir("POST", "/clave", actual="no es esta", nueva=apoyo.CLAVE_NUEVA)
        anotar(ana.adentro() and telefono.adentro(),
               "si la contraseña actual está mal, no se cierra ninguna sesión")
        ana.cambiar_clave("ana")
        anotar(ana.adentro(), "al cambiar la contraseña: quien la cambió sigue adentro")
        anotar(not copia.adentro(), "al cambiar la contraseña: la copia de ese navegador no sirve")
        anotar(not telefono.adentro(), "al cambiar la contraseña: se cierra el otro navegador de Ana")
        anotar(bruno.adentro(), "al cambiar la contraseña: la sesión de Bruno sigue")
        nuevo = taller.navegador()
        nuevo.ingresar("ana")
        vieja = nuevo.adentro()
        nuevo.ingresar("ana", apoyo.CLAVE_NUEVA)
        anotar(nuevo.adentro() and not vieja, "la contraseña nueva entra y la vieja no")

    def produccion(taller):
        ana = taller.navegador("ana")
        ana.cambiar_clave("ana")
        ana.salir()
        falta = sorted({f for renglon in ana.recibidas for f in falta_en_cookie(renglon)})
        anotar(ana.recibidas and not falta,
               "configuración de producción: la cookie lleva sus atributos, también al borrarla"
               + (f" (falta: {', '.join(falta)})" if falta else ""))

    def local(taller):
        ana = taller.navegador("ana")
        entro = ana.adentro()
        ana.salir()
        vistas = [atributos(renglon) for renglon in ana.recibidas]
        anotar(entro and vistas and all(n == "sesion" and "secure" not in p for n, p in vistas),
               "configuración local: se entra con una cookie sin Secure y sin prefijo")
        anotar(vistas and all("httponly" in p and p.get("samesite") in ("lax", "strict")
                              for _, p in vistas),
               "configuración local: conserva HttpOnly y SameSite")

    revisar("entrar", nacer)
    revisar("entrar tarde", entrar_tarde)
    revisar("la tabla", guardar)
    revisar("sin uso", quedarse_quieta)
    revisar("tiempo total", usar_seguido)
    revisar("salir", salir)
    revisar("cambiar la contraseña", cambiar)
    revisar("producción", produccion)
    revisar("local", local, COOKIE_NOMBRE="sesion", COOKIE_SEGURA=False)
    return renglones


# Cada cambio rompe una sola cosa de la aplicación que recibe. La prueba que la cuida tiene
# que fallar. «vence_antes», «salir_todos» y «clave_afuera» cierran de más.
HUECOS = {
    "entrar": "deja viva la cookie de antes de entrar",
    "sin_uso": "no vence por falta de uso",
    "total": "no vence por tiempo total",
    "salir": "no corta la sesión al salir",
    "clave_otros": "al cambiar la contraseña deja abiertos los otros navegadores",
    "clave_copia": "al cambiar la contraseña deja viva la copia de ese navegador",
    "vence_antes": "vence a los 10 minutos sin uso",
    "salir_todos": "al salir cierra todos los navegadores de la cuenta",
    "clave_afuera": "al cambiar la contraseña deja afuera a quien la cambió",
    "httponly": "manda la cookie sin HttpOnly",
    "secure": "manda la cookie sin Secure",
    "samesite": "manda la cookie sin SameSite",
    "prefijo": "manda la cookie sin el prefijo __Host-",
}
ATRIBUTOS = ("httponly", "secure", "samesite")


def con_hueco(app, hueco):
    """Una capa por fuera de la aplicación, que deshace una sola regla en la base o en la cookie."""
    adentro = app.wsgi_app
    prefijo = "__Host-"

    def consultar(consulta, *valores):
        con = sqlite3.connect(app.config["BASE"])
        con.row_factory = sqlite3.Row
        filas = [dict(f) for f in con.execute(consulta, valores).fetchall()]
        con.commit()
        con.close()
        return filas

    def reponer(fila):
        consultar("INSERT INTO sesiones (huella, cuenta_id, destino, creada, usada)"
                  " VALUES (?, ?, ?, ?, ?)",
                  *(fila[c] for c in ("huella", "cuenta_id", "destino", "creada", "usada")))

    def cookie(renglon):
        nombre, *resto = renglon.split(";")
        if hueco in ATRIBUTOS:
            resto = [r for r in resto if r.split("=")[0].strip().lower() != hueco]
        elif hueco == "prefijo":
            nombre = nombre.removeprefix(prefijo)
        return ";".join([nombre, *resto])

    def wsgi(environ, start_response):
        nombre = app.config["COOKIE_NOMBRE"]
        recibidas = dict(c.strip().partition("=")[::2] for c in environ.get("HTTP_COOKIE", "").split(";"))
        if hueco == "prefijo" and environ.get("HTTP_COOKIE"):
            recibidas = {nombre if n == nombre.removeprefix(prefijo) else n: v for n, v in recibidas.items()}
            environ["HTTP_COOKIE"] = "; ".join(f"{n}={v}" for n, v in recibidas.items())
        marca = hashlib.sha256(recibidas.get(nombre, "").encode()).hexdigest()
        ahora = app.config["AHORA"]()
        pedido = environ["REQUEST_METHOD"], environ["PATH_INFO"]
        if hueco == "sin_uso":
            consultar("UPDATE sesiones SET usada = ? WHERE huella = ? AND usada < ?",
                      ahora, marca, ahora - SIN_USO + 1)
        elif hueco == "total":
            consultar("UPDATE sesiones SET creada = ? WHERE huella = ? AND creada < ?",
                      ahora, marca, ahora - TOTAL + 1)
        elif hueco == "vence_antes":
            consultar("DELETE FROM sesiones WHERE huella = ? AND usada < ?", marca, ahora - 600)
        antes = {f["huella"]: f for f in consultar("SELECT * FROM sesiones")}
        visto = {}

        def anotar(estado, cabeceras, *resto):
            visto["bien"] = estado.startswith("30")
            cabeceras = [(n, cookie(v) if n.lower() == "set-cookie" else v) for n, v in cabeceras]
            return start_response(estado, cabeceras, *resto)

        salida = adentro(environ, anotar)
        if not visto.get("bien"):
            return salida
        ahora_hay = {f["huella"]: f for f in consultar("SELECT * FROM sesiones")}
        nuevas = [f for h, f in ahora_hay.items() if h not in antes]
        borradas = [f for h, f in antes.items() if h not in ahora_hay]
        if pedido == ("POST", "/ingresar") and hueco == "entrar":
            for fila in borradas:
                if fila["huella"] == marca and nuevas:
                    reponer({**fila, "cuenta_id": nuevas[0]["cuenta_id"]})
        elif pedido == ("POST", "/salir") and hueco == "salir":
            for fila in borradas:
                reponer(fila)
        elif pedido == ("POST", "/salir") and hueco == "salir_todos" and marca in antes:
            consultar("DELETE FROM sesiones WHERE cuenta_id = ?", antes[marca]["cuenta_id"])
        elif pedido == ("POST", "/clave") and hueco in ("clave_otros", "clave_copia"):
            for fila in borradas:
                if (fila["huella"] == marca) == (hueco == "clave_copia"):
                    reponer(fila)
        elif pedido == ("POST", "/clave") and hueco == "clave_afuera":
            for fila in nuevas:
                consultar("DELETE FROM sesiones WHERE huella = ?", fila["huella"])
        return salida
    return wsgi


def romper(hueco):
    """Hace que create_app devuelva la aplicación de la carpeta con un solo cambio."""
    import taller
    original = taller.create_app

    def create_app(config=None):
        app = original(config)
        app.wsgi_app = con_hueco(app, hueco)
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
    for falta in ("apoyo.py", "taller/__init__.py", "taller/sesion_tabla.py", "pruebas"):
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
