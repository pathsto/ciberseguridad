"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import hashlib
import importlib.util
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

MAL = "no es esta"
MINUTO = 60
NO_SIRVE = (400, 404, 410)
trabajo = []  # qué hashes de clave se calcularon, con su costo


# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---

def acelerar():
    """Cambia los hashes lentos por uno rápido que anota con qué costo se los pidió."""
    def scrypt(password, *, salt, n, r, p, maxmem=0, dklen=64):
        trabajo.append(["scrypt", n, r, p])
        return hashlib.sha512(f"{n}:{r}:{p}:".encode() + salt + b":" + password).digest()[:dklen]

    def pbkdf2_hmac(hash_name, password, salt, iterations, dklen=None):
        trabajo.append(["pbkdf2", hash_name, iterations])
        return hashlib.sha256(f"{hash_name}:{iterations}:".encode() + salt + b":" + password).digest()[:dklen]
    hashlib.scrypt, hashlib.pbkdf2_hmac = scrypt, pbkdf2_hmac


def apoyo_de_la_clase():
    """El apoyo original: el de la carpeta puede tener cambios, y las pruebas usan ese."""
    archivo = Path(__file__).resolve().parent / "inicial" / "apoyo.py"
    definicion = importlib.util.spec_from_file_location("apoyo_de_la_clase", archivo)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


class Problema(Exception):
    pass


def exigir(condicion, texto):
    if not condicion:
        raise Problema(texto)


def token_de(enlace):
    hallado = re.search(r"[?&]token=([^&\s]+)", enlace)
    return hallado.group(1) if hallado else enlace.rstrip("/").rpartition("/")[2]


def revisar_aplicacion():
    apoyo = apoyo_de_la_clase()
    from taller.base import conectar
    CLAVES, NUEVA, DIRECCION = apoyo.CLAVES, apoyo.NUEVA, apoyo.DIRECCION
    renglones = []

    def nuevo():
        taller = apoyo.Taller()
        taller.app.config["TESTING"] = False  # un error de la aplicación se ve como un 500
        return taller

    def ver(taller, ruta, datos, cabeceras=None):
        """Todo lo que se puede comparar de una respuesta, y el trabajo que costó."""
        trabajo.clear()
        respuesta = taller.app.test_client().post(
            ruta, data=datos, headers={"Sec-Fetch-Site": "same-origin", **(cabeceras or {})})
        cabeceras = sorted((c, v) for c, v in respuesta.headers.items() if c != "Set-Cookie")
        return {"código": respuesta.status_code, "página": respuesta.text,
                "cabeceras": cabeceras, "hashes": list(trabajo)}

    def iguales(una, otra, cuando):
        for campo in una:
            exigir(una[campo] == otra[campo],
                   f"{cuando}, cambia {campo}: {una[campo]!r} con ana y {otra[campo]!r} con una cuenta que no existe")

    def entra(taller, nombre, clave):
        return taller.entrar(nombre, clave).codigo in (302, 303)

    def fallar(taller, veces, nombre="ana"):
        """Falla tantas veces seguidas, dejando pasar cada espera, y devuelve los códigos."""
        codigos = []
        for vez in range(veces):
            codigos.append(taller.entrar(nombre, MAL).codigo)
            if vez < veces - 1:
                taller.reloj.avanzar(1000)
        return codigos

    def enlace(taller, nombre="ana"):
        antes = len(taller.mensajes())
        taller.pedir_enlace(nombre)
        exigir(len(taller.mensajes()) == antes + 1, f"al pedir el enlace de {nombre} no se escribió un mensaje, y solo uno")
        return taller.enlace()

    def comprobar(texto, prueba):
        taller = nuevo()
        try:
            prueba(taller)
            renglones.append([True, texto])
        except Problema as problema:
            renglones.append([False, f"{texto}\n      {problema}"])
        except Exception as error:  # noqa: BLE001: cualquier corte es una falla para mostrar
            renglones.append([False, f"{texto}\n      se cortó con {type(error).__name__}: {error}"])
        finally:
            taller.cerrar()

    def con_la_buena(taller):
        for nombre, clave in CLAVES.items():
            exigir(entra(taller, nombre, clave), f"{nombre} no entra con su clave")
        navegador = taller.app.test_client()
        navegador.post("/ingresar", data={"nombre": "ana", "clave": CLAVES["ana"]}, headers={"Sec-Fetch-Site": "same-origin"})
        codigos = [navegador.get(r).status_code for r in ("/", "/reparaciones/1", "/reparaciones/2")]
        exigir(codigos == [200, 200, 404], f"con la sesión de ana, sus páginas dan {codigos}")

    def con_la_mala(taller):
        una = ver(taller, "/ingresar", {"nombre": "ana", "clave": MAL})
        for nombre in ("nadie", "D'Ávila 🔋", ""):
            iguales(una, ver(taller, "/ingresar", {"nombre": nombre, "clave": MAL}), "Con una clave equivocada")
        exigir(una["código"] == 401, f"el código es {una['código']}, y se pide 401")
        exigir(una["hashes"], "no se calculó ningún hash")

    def tres_y_espera(taller):
        for vez in (1, 2, 3):
            codigo = taller.entrar("ana", MAL).codigo
            exigir(codigo == 401, f"el fallo {vez} contesta {codigo}, y se pide 401")
        visto = taller.entrar("ana", MAL)
        exigir(visto.codigo == 429, f"el intento 4, enseguida, contesta {visto.codigo}, y se pide 429")
        exigir(visto.hashes == 0, "durante la espera se calculó un hash")

    def tambien_la_buena(taller):
        fallar(taller, 3)
        exigir(taller.entrar("ana", CLAVES["ana"]).codigo == 429, "durante la espera, la clave buena no contesta 429")
        taller.reloj.avanzar(31)
        exigir(entra(taller, "ana", CLAVES["ana"]), "31 segundos después del tercer fallo, ana no entra")

    def crece(taller):
        for veces, espera in ((3, 30), (4, 60), (5, 120), (6, 240), (7, 480), (8, 900), (15, 900)):
            otro = nuevo()
            try:
                codigos = fallar(otro, veces)
                exigir(codigos == [401] * veces, f"con {veces} fallos, esperando entre uno y otro, los códigos son {codigos}")
                otro.reloj.avanzar(espera - 1)
                exigir(otro.entrar("ana", CLAVES["ana"]).codigo == 429, f"después de {veces} fallos la espera dura menos de {espera} segundos")
                otro.reloj.avanzar(2)
                exigir(entra(otro, "ana", CLAVES["ana"]), f"después de {veces} fallos la espera dura más de {espera} segundos")
            finally:
                otro.cerrar()

    def iguales_siempre(taller):
        for vez in range(1, 13):
            una = ver(taller, "/ingresar", {"nombre": "ana", "clave": MAL})
            iguales(una, ver(taller, "/ingresar", {"nombre": "nadie", "clave": MAL}), f"En el intento {vez}")
            if vez % 3 == 0:
                taller.reloj.avanzar(70)

    def insistir(taller):
        fallar(taller, 3)
        for _ in range(5):
            taller.reloj.avanzar(5)
            taller.entrar("ana", MAL)
        taller.reloj.avanzar(6)
        exigir(entra(taller, "ana", CLAVES["ana"]), "los intentos hechos durante la espera la alargaron")

    def otra_persona(taller):
        fallar(taller, 6)
        exigir(entra(taller, "bruno", CLAVES["bruno"]), "mientras ana espera, bruno no entra")

    def desde_cero(taller):
        for _ in range(3):
            taller.entrar("ana", MAL)
            taller.entrar("ana", MAL)
            exigir(entra(taller, "ana", CLAVES["ana"]), "dos fallos, entrar y volver a fallar dos veces no empieza la cuenta de nuevo")

    def pedir(taller):
        una = ver(taller, "/recuperar", {"nombre": "ana"})
        iguales(una, ver(taller, "/recuperar", {"nombre": "nadie"}), "Al pedir el enlace")
        exigir(una["código"] == 200, f"el código es {una['código']}, y se pide 200")
        para = [m["para"] for m in taller.mensajes()]
        exigir(para == ["ana@correo.example"], f"se escribieron mensajes para {para}")
        exigir(len(taller.restablecimientos()) == 1, f"en la base hay {len(taller.restablecimientos())} filas, y tenía que haber una")

    def direccion(taller):
        exigir(enlace(taller).startswith(DIRECCION + "/"), "el enlace no empieza con la dirección del taller")
        for cabecera in ("Host", "X-Forwarded-Host"):
            taller.pedir_enlace("ana", {cabecera: "otro.example"})
            exigir(taller.enlace().startswith(DIRECCION + "/"), f"con otra cabecera {cabecera}, el mensaje lleva a {taller.enlace().split('/restablecer')[0]}")

    def al_azar(taller):
        # Mismo reloj y misma semilla de random: lo que se pueda recalcular sale repetido.
        random.seed(8)
        varios = [token_de(enlace(taller)) for _ in range(5)]
        exigir(len(set(varios)) == 5, "cinco pedidos en el mismo segundo no dan cinco tokens distintos")
        otro = nuevo()
        try:
            random.seed(8)
            repetido = token_de(enlace(otro))
        finally:
            otro.cerrar()
        exigir(repetido != varios[0], "el token se puede volver a calcular: no sale de un generador seguro")
        exigir(min(map(len, varios)) >= 22, f"el token es corto: {min(map(len, varios))} caracteres")

    def no_esta_escrito(taller):
        token = token_de(enlace(taller))
        con = conectar(taller.ruta)
        try:
            for (tabla,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall():
                for fila in con.execute(f'SELECT * FROM "{tabla}"'):
                    exigir(not any(token in str(valor) for valor in fila), f"el token está escrito en la tabla {tabla}")
        finally:
            con.close()

    def sirve(taller):
        direccion = enlace(taller)
        ruta = direccion.removeprefix(DIRECCION)
        codigos = [taller.pedir("GET", ruta).codigo for _ in range(2)]
        exigir(codigos == [200, 200], f"abrir dos veces la página del enlace da {codigos}")
        codigo = taller.restablecer(direccion, "ana", NUEVA).codigo
        exigir(codigo in (302, 303), f"guardar la clave nueva contesta {codigo}")
        exigir(entra(taller, "ana", NUEVA), "la clave nueva no entra")
        exigir(not entra(taller, "ana", CLAVES["ana"]), "la clave vieja sigue entrando")

    def no_cambia(taller, direccion, cuando):
        codigo = taller.restablecer(direccion, "ana", "una tercera clave larga").codigo
        exigir(codigo in NO_SIRVE, f"{cuando}, el enlace contesta {codigo}")
        exigir(not entra(taller, "ana", "una tercera clave larga"), f"{cuando}, el enlace cambió la clave")

    def usado(taller):
        direccion = enlace(taller)
        taller.restablecer(direccion, "ana", NUEVA)
        no_cambia(taller, direccion, "La segunda vez")
        exigir(entra(taller, "ana", NUEVA), "la clave que se eligió la primera vez dejó de servir")

    def pendientes(taller):
        primero, segundo = enlace(taller), enlace(taller)
        de_bruno = enlace(taller, "bruno")
        taller.restablecer(segundo, "ana", NUEVA)
        no_cambia(taller, primero, "Con otro enlace ya usado")
        exigir(taller.restablecer(de_bruno, "bruno", NUEVA).codigo in (302, 303), "también dejó de servir el enlace de bruno")

    def vencido(taller):
        direccion = enlace(taller)
        taller.reloj.avanzar(31 * MINUTO)
        codigo = taller.pedir("GET", direccion.removeprefix(DIRECCION)).codigo
        exigir(codigo in NO_SIRVE, f"a los 31 minutos, abrir el enlace contesta {codigo}")
        no_cambia(taller, direccion, "A los 31 minutos")
        direccion = enlace(taller)
        taller.reloj.avanzar(29 * MINUTO)
        codigo = taller.restablecer(direccion, "ana", NUEVA).codigo
        exigir(codigo in (302, 303), f"a los 29 minutos contesta {codigo}, y todavía tiene que servir")

    def de_otra(taller):
        taller.restablecer(enlace(taller), "bruno", NUEVA)
        exigir(not entra(taller, "bruno", NUEVA), "con el enlace de ana se cambió la clave de bruno")
        exigir(entra(taller, "bruno", CLAVES["bruno"]), "bruno ya no entra con su clave")

    def corta(taller):
        direccion = enlace(taller)
        codigo = taller.restablecer(direccion, "ana", "c" * 14).codigo
        exigir(codigo == 400, f"una clave de 14 caracteres contesta {codigo}, y se pide 400")
        exigir(taller.restablecer(direccion, "ana", "c" * 15).codigo in (302, 303), "una clave rechazada por corta gastó el enlace")

    def inventado(taller):
        enlace(taller)
        for token in ("", "inventado", "1-1804680000"):
            codigo = taller.restablecer(f"{DIRECCION}/restablecer?token={token}", "ana", NUEVA).codigo
            exigir(codigo in NO_SIRVE, f"con el token {token!r} contesta {codigo}")

    def despues(taller):
        navegador = taller.app.test_client()
        navegador.post("/ingresar", data={"nombre": "ana", "clave": CLAVES["ana"]}, headers={"Sec-Fetch-Site": "same-origin"})
        exigir(navegador.get("/").status_code == 200, "ana no pudo entrar")
        for _ in range(3):  # sin adelantar el reloj: la sesión también vence sola
            taller.entrar("ana", MAL)
        exigir(navegador.get("/").status_code == 200, "los fallos de otro navegador cerraron la sesión de ana")
        taller.restablecer(enlace(taller), "ana", NUEVA)
        exigir(navegador.get("/").status_code != 200, "la sesión que ya estaba abierta sigue valiendo")
        exigir(entra(taller, "ana", NUEVA), "ana cambió la clave y todavía tiene que esperar")

    comprobar("cada cuenta entra con su clave", con_la_buena)
    comprobar("una clave equivocada se ve igual exista o no la cuenta, y cuesta lo mismo", con_la_mala)
    comprobar("tres fallos contestan 401 y el cuarto intento, 429 sin calcular un hash", tres_y_espera)
    comprobar("durante la espera tampoco entra la clave buena, y después sí", tambien_la_buena)
    comprobar("la espera se duplica y no pasa de 15 minutos", crece)
    comprobar("doce intentos seguidos se ven igual exista o no la cuenta", iguales_siempre)
    comprobar("insistir durante la espera no la alarga", insistir)
    comprobar("mientras ana espera, bruno entra", otra_persona)
    comprobar("entrar bien vuelve la cuenta a cero", desde_cero)
    comprobar("pedir el enlace se ve igual, y hay un solo mensaje", pedir)
    comprobar("la dirección del enlace no sale del pedido", direccion)
    comprobar("el token es largo y no se puede recalcular", al_azar)
    comprobar("el token no está escrito en la base", no_esta_escrito)
    comprobar("un enlace nuevo sirve", sirve)
    comprobar("un enlace usado no sirve", usado)
    comprobar("al cambiar la clave, tampoco los otros enlaces de esa cuenta", pendientes)
    comprobar("un enlace sirve a los 29 minutos y no a los 31", vencido)
    comprobar("el enlace de ana no cambia la clave de bruno", de_otra)
    comprobar("una clave corta se rechaza y no gasta el enlace", corta)
    comprobar("un token inventado no sirve", inventado)
    comprobar("al cambiar la clave se cortan las sesiones y la espera", despues)
    return renglones


# --- Los cambios: cada uno rompe una sola cosa de la aplicación que recibe ---

def existe(app, nombre):
    from taller.base import conectar
    con = conectar(app.config["BASE"])
    fila = con.execute("SELECT id, clave FROM cuentas WHERE nombre = ?", (nombre,)).fetchone()
    con.close()
    return fila


def es(metodo, ruta):
    from flask import request
    return request.method == metodo and request.path == ruta


def escrito():
    from flask import request
    return request.form.get("nombre", "")


def otro_codigo(ruta):
    def cambio(app):
        @app.after_request
        def despues(respuesta):
            if es("POST", ruta) and respuesta.status_code in (200, 401) and not existe(app, escrito()):
                respuesta.status_code = 404
            return respuesta
    return cambio


def un_hash_de_mas(app):
    @app.before_request
    def antes():
        if es("POST", "/ingresar") and existe(app, escrito()):
            hashlib.scrypt(b"clave", salt=b"salt", n=2, r=1, p=1)


def crecer(fallos):
    return 0 if fallos < 3 else min(30 * 2 ** (fallos - 3), 900)


def limite(espera=crecer, de_quien=lambda app, nombre: nombre, entra_la_buena=False):
    """Apaga el límite de la aplicación, adelantándole el reloj en cada ingreso, y pone este."""
    def cambio(app):
        from flask import has_request_context, request
        from werkzeug.security import check_password_hash
        reloj, fallos, vueltas = app.config["RELOJ"], {}, [0]

        def adelantado():
            en_ingreso = has_request_context() and request.path == "/ingresar"
            return reloj() + (vueltas[0] * 10**7 if en_ingreso else 0)
        app.config["RELOJ"] = adelantado

        @app.before_request
        def antes():
            if not es("POST", "/ingresar"):
                return None
            vueltas[0] += 1
            if reloj() < fallos.get(de_quien(app, escrito()), (0, 0))[1]:
                fila = existe(app, escrito())
                if not (entra_la_buena and fila and check_password_hash(fila["clave"], request.form.get("clave", ""))):
                    return "Hay que esperar.", 429
            return None

        @app.after_request
        def despues(respuesta):
            if es("POST", "/ingresar"):
                quien = de_quien(app, escrito())
                if respuesta.status_code == 401 and quien is not None:
                    cantidad = fallos.get(quien, (0, 0))[0] + 1
                    fallos[quien] = (cantidad, reloj() + espera(cantidad))
                elif respuesta.status_code in (302, 303):
                    fallos.pop(quien, None)
            elif es("POST", "/restablecer") and respuesta.status_code in (302, 303):
                fallos.clear()
            return respuesta
    return cambio


def tocar_mensajes(cambiar):
    """Corre después de pedir un enlace, con los renglones del archivo de mensajes."""
    def cambio(app):
        @app.after_request
        def despues(respuesta):
            if es("POST", "/recuperar"):
                archivo = Path(app.config["MENSAJES"])
                renglones = archivo.read_text("utf-8").splitlines() if archivo.exists() else []
                nuevos = cambiar(app, [json.loads(r) for r in renglones])
                archivo.write_text("".join(json.dumps(m, ensure_ascii=False) + "\n" for m in nuevos), "utf-8")
            return respuesta
    return cambio


def mensaje_para_nadie(app, mensajes):
    if not existe(app, escrito()):
        mensajes.append({"para": "nadie@correo.example", "texto": "Alguien pidió un enlace."})
    return mensajes


def direccion_del_pedido(app, mensajes):
    from flask import request
    if mensajes and existe(app, escrito()):
        mensajes[-1]["texto"] = re.sub(r"https?://[^/\s]+", f"http://{request.host}", mensajes[-1]["texto"])
    return mensajes


def token_a_la_vista(app, mensajes):
    from taller.base import conectar
    if mensajes and existe(app, escrito()):
        token = token_de(re.search(r"https?://\S+", mensajes[-1]["texto"]).group())
        con = conectar(app.config["BASE"])
        con.execute("INSERT OR REPLACE INTO restablecimientos (huella, cuenta_id, vence) VALUES (?, ?, 0)",
                    (token, existe(app, escrito())["id"]))
        con.commit()
        con.close()
    return mensajes


def reloj_parado(app):
    from flask import has_request_context, request
    reloj = app.config["RELOJ"]
    app.config["RELOJ"] = lambda: 0 if has_request_context() and request.path == "/restablecer" else reloj()


def al_restablecer(hacer):
    """Guarda las filas de los enlaces antes del pedido y se las da a hacer() después."""
    def cambio(app):
        from flask import g
        from taller.base import conectar

        @app.before_request
        def antes():
            if es("POST", "/restablecer"):
                con = conectar(app.config["BASE"])
                g.enlaces = [tuple(f) for f in con.execute("SELECT * FROM restablecimientos")]
                con.close()

        @app.after_request
        def despues(respuesta):
            if es("POST", "/restablecer") and g.enlaces:
                con = conectar(app.config["BASE"])
                hacer(app, con, g.enlaces, respuesta)
                con.commit()
                con.close()
            return respuesta
    return cambio


def volver_a_servir(_app, con, enlaces, respuesta):
    if respuesta.status_code in (302, 303):
        con.execute("DELETE FROM restablecimientos")
        huecos = ", ".join("?" * len(enlaces[0]))
        con.executemany(f"INSERT INTO restablecimientos VALUES ({huecos})", enlaces)


def la_del_formulario(app, con, enlaces, respuesta):
    """Solo si el enlace es de otra cuenta. También con un 400: hay quien rechaza el nombre cambiado."""
    from flask import request
    from werkzeug.security import generate_password_hash
    fila = existe(app, escrito())
    ajena = fila and not any(fila["id"] in enlace for enlace in enlaces)
    if ajena and respuesta.status_code in (302, 303, 400) and len(request.form.get("clave", "")) >= 15:
        con.execute("UPDATE cuentas SET clave = ? WHERE nombre = ?",
                    (generate_password_hash(request.form["clave"]), escrito()))


HUECOS = {
    "codigo": ("contesta otro código si la cuenta no existe", otro_codigo("/ingresar")),
    "hash": ("calcula un hash de más si la cuenta existe", un_hash_de_mas),
    "sin": ("no pone ningún límite", limite(espera=lambda fallos: 0)),
    "solo": ("solo hace esperar a las cuentas que existen",
             limite(de_quien=lambda app, nombre: nombre if existe(app, nombre) else None)),
    "buena": ("deja entrar con la clave buena durante la espera", limite(entra_la_buena=True)),
    "fija": ("espera siempre 30 segundos", limite(espera=lambda fallos: 0 if fallos < 3 else 30)),
    "eterna": ("bloquea para siempre", limite(espera=lambda fallos: 0 if fallos < 3 else 10**12)),
    "todas": ("hace esperar también a las demás cuentas",
              limite(de_quien=lambda app, nombre: "todas" if existe(app, nombre) else nombre)),
    "pedir": ("contesta otro código al pedir el enlace de una cuenta que no existe", otro_codigo("/recuperar")),
    "nadie": ("escribe un mensaje aunque la cuenta no exista", tocar_mensajes(mensaje_para_nadie)),
    "host": ("arma el enlace con la cabecera Host", tocar_mensajes(direccion_del_pedido)),
    "claro": ("guarda el token a la vista", tocar_mensajes(token_a_la_vista)),
    "usado": ("acepta un enlace usado", al_restablecer(volver_a_servir)),
    "vencido": ("acepta un enlace vencido", reloj_parado),
    "otra": ("cambia la clave de la cuenta que dice el formulario", al_restablecer(la_del_formulario)),
}
# No rompe nada: probar.py lo usa para saber que el límite de arriba, solo, no hace fallar pruebas.
CONTROL = {"control": ("", limite())}


def romper(hueco):
    """Hace que create_app devuelva la aplicación de la carpeta con un solo cambio."""
    import taller
    original = taller.create_app

    def create_app(config=None):
        app = original(config)
        {**HUECOS, **CONTROL}[hueco][1](app)
        return app
    taller.create_app = create_app


def correr_pruebas(hueco):
    if hueco:
        romper(hueco)
    grupo = unittest.TestLoader().discover("pruebas", pattern="test*.py")
    resultado = unittest.TestResult()
    grupo.run(resultado)
    return {
        "cuantas": resultado.testsRun,
        "bien": resultado.wasSuccessful(),
        "malas": sorted({p.id().split(" ")[0] for p, _ in resultado.failures + resultado.errors}),
        "salteadas": len(resultado.skipped) + len(resultado.expectedFailures),
    }


def interno(modo, salida):
    sys.path.insert(0, str(Path.cwd()))
    acelerar()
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
    for falta in ("apoyo.py", "taller/__init__.py", "taller/cuenta.py", "pruebas"):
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
