# Prueba tu taller.py con archivos nuevos, y después prueba tus pruebas.
# No dice cómo corregir nada: dice qué caso revisar.
import importlib
import io
import secrets
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

from flask import abort, make_response, request

import datos
from generar import PAGINA, pdf

try:
    import sin_arreglo
    import taller
except Exception as error:
    sys.exit(f"No pude leer taller.py: {type(error).__name__}: {error}")

DUENA, OTRA = 71, 72
SUYA, DE_OTRA, NO_EXISTE = 310, 311, 999
JPG = b"\xff\xd8\xff\xe0"
FIRMAS = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff", b"%PDF-")


def foto(**medidas):
    """Un PNG de un color distinto cada vez."""
    return datos.imagen(*secrets.token_bytes(3), **medidas)


GRANDE = {"lado": 795, "nivel": 0}  # 1.900.000 bytes, casi justos
ENORME = {"lado": 1000, "nivel": 0}  # 3.000.000


class Falla(Exception):
    pass


def pide(condicion, mensaje):
    if not condicion:
        raise Falla(mensaje)


class Taller:
    """Una aplicación con una carpeta nueva, para un solo caso."""

    def __init__(self, carpeta):
        self.carpeta = Path(carpeta) / "app"
        self.carpeta.mkdir()
        datos.crear(self.carpeta, [(DUENA, "Dueña"), (OTRA, "Otra")], [(SUYA, DUENA, "Una"), (DE_OTRA, OTRA, "Dos")])
        self.app = taller.create_app({"TESTING": True, "CARPETA": str(self.carpeta)})

    def cliente(self, cuenta):
        cliente = self.app.test_client()
        if cuenta is not None:
            with cliente.session_transaction() as sesion:
                sesion["cuenta"] = cuenta
        return cliente

    def estado(self):
        """Todo lo que hay en el disco, también afuera de la carpeta de la aplicación, y las filas anotadas."""
        base = sqlite3.connect(self.carpeta / "taller.db")
        filas = base.execute("SELECT COUNT(*) FROM archivos").fetchone()[0]
        base.close()
        return datos.en_disco(self.carpeta.parent), filas

    def subir(self, nombre, contenido, tipo="image/png", cuenta=DUENA, reparacion=SUYA):
        return self.cliente(cuenta).post(f"/reparaciones/{reparacion}/archivos",
                                         data={"archivo": (io.BytesIO(contenido), nombre, tipo)})

    def pedir(self, subida, cuenta=DUENA):
        return self.cliente(cuenta).get(f"/archivos/{subida.get_json()['archivo']}", buffered=True)

    def entra(self, *argumentos, **otros):
        """Sube algo que se tiene que aceptar y devuelve la respuesta de la subida."""
        subida = self.subir(*argumentos, **otros)
        pide(subida.status_code == 201, f"contestó {subida.status_code} a un archivo que se acepta")
        return subida

    def no_entra(self, *argumentos, codigos=range(400, 500), **otros):
        """Sube algo que no se acepta: el código tiene que decirlo y no tiene que quedar nada."""
        antes = self.estado()
        codigo = self.subir(*argumentos, **otros).status_code
        pide(codigo in codigos, f"contestó {codigo}")
        pide(self.estado() == antes, f"contestó {codigo} y guardó algo igual")

    def publico(self):
        return {ruta: datos_ for ruta, datos_ in self.estado()[0].items() if not ruta.startswith("app/archivos/")}


def ida_y_vuelta(t, nombre, contenido, dice, tipos, descarga):
    vuelta = t.pedir(t.entra(nombre, contenido, dice))
    pide(vuelta.status_code == 200, f"al devolverlo contestó {vuelta.status_code}")
    pide(vuelta.data == contenido, "no volvió igual")
    pide(vuelta.mimetype in tipos, f"volvió como {vuelta.mimetype}")
    pide(vuelta.headers.get("X-Content-Type-Options") == "nosniff", "volvió sin nosniff")
    se_descarga = vuelta.headers.get("Content-Disposition", "").startswith("attachment")
    pide(se_descarga == descarga, "tendría que descargarse" if descarga else "tendría que verse, no descargarse")


def tipo_declarado(t):
    """Vale rechazarlo o devolverlo con el tipo de verdad."""
    for dice in ("text/html", "image/svg+xml"):
        subida = t.subir("vale.png", foto(), dice)
        if subida.status_code == 201:
            tipo = t.pedir(subida).mimetype
            pide(tipo == "image/png", f"volvió como {tipo}")
        else:
            pide(400 <= subida.status_code < 500, f"contestó {subida.status_code}")


def nombre_raro(t, nombre):
    """Vale rechazarlo o guardarlo en otro lugar. Lo público no cambia."""
    antes, contenido = t.publico(), foto()
    subida = t.subir(nombre, contenido)
    pide(t.publico() == antes, "cambió o apareció un archivo fuera de archivos/")
    if subida.status_code == 201:
        pide(t.pedir(subida).data == contenido, "no volvió igual")
    else:
        pide(400 <= subida.status_code < 500, f"contestó {subida.status_code}")


def donde_queda(t):
    antes, marca = t.estado()[0], "marca" + secrets.token_hex(4)
    contenido = foto()
    t.entra(marca + ".png", contenido)
    nuevos = {ruta for ruta, dice in t.estado()[0].items() if antes.get(ruta) != dice}
    pide(len(nuevos) == 1, f"aparecieron {len(nuevos)} archivos")
    pide(not any(marca in ruta for ruta in nuevos), "en el disco lleva el nombre que llegó")
    pide(all(ruta.startswith("app/archivos/") for ruta in nuevos), "no quedó en archivos/")


def mismo_nombre(t):
    uno, dos, tres = foto(), foto(), foto()
    subidas = [(t.entra("igual.png", uno), DUENA, uno), (t.entra("igual.png", dos), DUENA, dos),
               (t.entra("igual.png", tres, cuenta=OTRA, reparacion=DE_OTRA), OTRA, tres)]
    for subida, cuenta, contenido in subidas:
        pide(t.pedir(subida, cuenta).data == contenido, "uno tapó a otro")


def tamano(t):
    t.no_entra("enorme.png", foto(**ENORME))
    t.entra("mediana.png", foto(**GRANDE))


def cupo_de_archivos(t):
    for _ in range(10):
        t.entra("una.png", foto())
    t.no_entra("una.png", foto())
    t.entra("una.png", foto(), cuenta=OTRA, reparacion=DE_OTRA)


def cupo_de_bytes(t):
    for _ in range(2):
        t.entra("una.png", foto(**GRANDE))
    t.no_entra("una.png", foto(**GRANDE))
    t.entra("chica.png", foto())


def devolver_ajena(t):
    contenido = foto()
    subida = t.entra("mia.png", contenido)
    vuelta = t.pedir(subida, OTRA)
    pide(vuelta.status_code in (403, 404) and contenido not in vuelta.data, f"a otra cuenta le contestó {vuelta.status_code}")
    vuelta = t.pedir(subida, None)
    pide(vuelta.status_code == 401, f"sin entrar contestó {vuelta.status_code}")
    pide(t.cliente(DUENA).get("/archivos/999", buffered=True).status_code in (403, 404), "un número que no existe")


def lo_publico(t):
    t.entra("mia.png", foto())
    logo = t.cliente(None).get("/publico/logo.png", buffered=True)
    pide(logo.status_code == 200 and logo.data == datos.LOGO, "el logo ya no se ve")


fallas = []


def caso(nombre, prueba, *argumentos, **otros):
    with tempfile.TemporaryDirectory() as carpeta:
        try:
            prueba(Taller(carpeta), *argumentos, **otros)
        except Falla as motivo:
            problema = str(motivo)
        except Exception as error:
            problema = f"se cortó: {type(error).__name__}: {error}"
        else:
            print("bien    ", nombre)
            return
    print("REVISAR ", f"{nombre}: {problema}")
    fallas.append(nombre)


print("== Tu taller.py, con archivos nuevos")
PNG, PDF = ("image/png",), ("application/pdf", "application/octet-stream")
caso("una foto .png", ida_y_vuelta, "radio.png", foto(), "image/png", PNG, False)
caso("una foto .JPG, en mayúsculas", ida_y_vuelta, "IMG_0001.JPG", JPG + foto(), "image/jpeg", ("image/jpeg",), False)
caso("una foto .jpeg", ida_y_vuelta, "patio.jpeg", JPG + foto(), "image/jpeg", ("image/jpeg",), False)
caso("un .pdf", ida_y_vuelta, "presupuesto.pdf", pdf(), "application/pdf", PDF, True)
for que, nombre, contenido, dice in (
        ("un texto llamado .png", "notas.png", b"solo texto", "image/png"),
        ("una página llamada .png", "frente.png", PAGINA, "text/html"),
        ("una página .html que dice ser image/png", "frente.html", PAGINA, "image/png"),
        ("los bytes de una foto con nombre .html", "frente.html", foto(), "image/png"),
        ("los bytes de una foto con nombre .png.html", "frente.png.html", foto(), "image/png"),
        ("los bytes de un PNG con nombre .pdf", "hoja.pdf", foto(), "application/pdf"),
        ("los bytes de una foto sin extensión", "frente", foto(), "image/png"),
        ("la firma de un PNG en el medio y no al principio", "corrida.png", b"hola" + foto(), "image/png"),
        ("un archivo vacío", "nada.png", b"", "image/png")):
    caso(f"no entra: {que}", Taller.no_entra, nombre, contenido, dice)
caso("una foto que dice ser otra cosa", tipo_declarado)
for nombre in ("../logo.png", "../../logo.png", "logo.png", "../../../afuera.png", "fotos/a.png", "a" * 300 + ".png"):
    caso(f"el nombre {nombre if len(nombre) < 30 else 'de 304 letras'}", nombre_raro, nombre)
caso("el nombre y el lugar en el disco", donde_queda)
caso("tres archivos con el mismo nombre", mismo_nombre)
caso("el tamaño máximo", tamano)
caso("el cupo de 10 archivos", cupo_de_archivos)
caso("el cupo de 5.000.000 de bytes", cupo_de_bytes)
caso("subir a una reparación ajena", Taller.no_entra, "mia.png", foto(), reparacion=DE_OTRA, codigos=(403, 404))
caso("subir a una reparación que no existe", Taller.no_entra, "mia.png", foto(), reparacion=NO_EXISTE)
caso("subir sin haber entrado", Taller.no_entra, "mia.png", foto(), cuenta=None, codigos=(401,))
caso("devolver solo a la cuenta dueña", devolver_ajena)
caso("lo público sigue igual", lo_publico)

print("== Tus pruebas.py")


# Cada cambio vuelve a abrir una sola falla en tu aplicación, para ver si tus pruebas se enteran.
def llego():
    archivo = request.files.get("archivo")
    if archivo is None:
        return "", b""
    contenido = archivo.read()
    archivo.seek(0)
    return archivo.filename, contenido


def es_suya(reparacion):
    return sin_arreglo.reparacion_de(sin_arreglo.cuenta_actual(), reparacion) is not None


def lleno():
    usado = sin_arreglo.usado_por(sin_arreglo.cuenta_actual())
    return (usado["archivos"] >= sin_arreglo.CUPO_ARCHIVOS
            or usado["bytes"] + len(llego()[1]) > sin_arreglo.CUPO_BYTES)


def permitido():
    return llego()[1].startswith(FIRMAS)


def enorme():
    return (request.content_length or 0) > sin_arreglo.MAXIMO_POR_PEDIDO


def subir_si(condicion):
    def cambiar(app):
        original = app.view_functions["subir"]
        app.view_functions["subir"] = lambda numero: (
            sin_arreglo.subir(numero) if condicion(numero) else original(numero))
    return cambiar


def guarda_con_su_nombre(condicion):
    """El tipo lo decide el servidor, pero el nombre y la carpeta son los de antes."""
    def cambiar(app):
        original = app.view_functions["subir"]

        def subir(numero):
            if enorme() or not es_suya(numero) or not permitido() or lleno() or not condicion(llego()[0]):
                return original(numero)
            nombre, contenido = llego()
            tipo = next(t for t, firma in sin_arreglo.PERMITIDOS.values() if contenido.startswith(firma))
            guardado = "publica/fotos/" + nombre
            sin_arreglo.lugar(guardado).write_bytes(contenido)
            return {"archivo": sin_arreglo.anotar(
                numero, sin_arreglo.cuenta_actual(), nombre, tipo, len(contenido), guardado)}, 201
        app.view_functions["subir"] = subir
    return cambiar


def acepta_enorme(app):
    original = app.view_functions["subir"]

    def subir(numero):
        if not enorme():
            return original(numero)
        request.max_content_length = 10 ** 9
        return sin_arreglo.subir(numero)
    app.view_functions["subir"] = subir


def niega_y_guarda(app):
    original = app.view_functions["subir"]

    def subir(numero):
        if enorme() or permitido():
            return original(numero)
        sin_arreglo.subir(numero)
        abort(415)
    app.view_functions["subir"] = subir


def devuelve_a_cualquiera(app):
    original = app.view_functions["devolver"]

    def devolver(numero):
        fila = sin_arreglo.base().execute(
            "SELECT r.cuenta_id FROM archivos a JOIN reparaciones r ON r.numero = a.reparacion WHERE a.numero = ?",
            (numero,)).fetchone()
        if fila is None or fila["cuenta_id"] == sin_arreglo.cuenta_actual():
            return original(numero)
        return sin_arreglo.devolver(numero)
    app.view_functions["devolver"] = devolver


def al_final(cambio):
    """Cambia la respuesta después de todo lo que hace la aplicación."""
    def cambiar(app):
        def ultimo(respuesta):
            if request.endpoint == "devolver" and respuesta.status_code == 200:
                cambio(respuesta)
            return respuesta
        app.after_request_funcs.setdefault(None, []).insert(0, ultimo)
    return cambiar


def tipo_que_dijo(app):
    """Vuelve a mandar el tipo que dijo quien subió el archivo."""
    dichos, original, devuelve = {}, app.view_functions["subir"], app.view_functions["devolver"]

    def subir(numero):
        dice = None if enorme() else request.files["archivo"].mimetype
        respuesta = make_response(original(numero))
        if respuesta.status_code == 201:
            dichos[respuesta.get_json()["archivo"]] = dice
        return respuesta

    def devolver(numero):
        respuesta = make_response(devuelve(numero))
        if respuesta.status_code == 200:
            respuesta.mimetype = dichos[numero]
        return respuesta
    app.view_functions.update(subir=subir, devolver=devolver)


def cerrar(nombre):
    def cambiar(app):
        app.view_functions[nombre] = lambda numero: abort(404)
    return cambiar


CAMBIOS = [
    ("acepta un archivo para una reparación ajena", subir_si(lambda n: not enorme() and not es_suya(n))),
    ("acepta algo que no empieza como una foto ni un PDF", subir_si(lambda n: not enorme() and not permitido())),
    ("contesta que no a un texto y lo guarda igual", niega_y_guarda),
    ("guarda con el nombre que llegó cuando trae «../»", guarda_con_su_nombre(lambda nombre: ".." in nombre)),
    ("guarda con el nombre que llegó cuando es un nombre común",
     guarda_con_su_nombre(lambda nombre: ".." not in nombre)),
    ("acepta un pedido de más de 2.000.000 de bytes", acepta_enorme),
    ("no mira el cupo", subir_si(lambda n: not enorme() and es_suya(n) and permitido() and lleno())),
    ("devuelve un archivo a otra cuenta", devuelve_a_cualquiera),
    ("devuelve el tipo que dijo quien lo subió", tipo_que_dijo),
    ("no manda nosniff", al_final(lambda r: r.headers.pop("X-Content-Type-Options", None))),
    ("muestra el PDF en lugar de descargarlo", al_final(lambda r: r.headers.pop("Content-Disposition", None))),
    ("no recibe ningún archivo", cerrar("subir")),
    ("no devuelve ningún archivo", cerrar("devolver")),
]


def correr_pruebas(cambiar=None):
    """Corre pruebas.py. Con «cambiar», tu aplicación queda con una falla."""
    original = taller.create_app

    def create_app(config=None):
        app = original(config)
        if cambiar:
            cambiar(app)
        return app

    taller.create_app = create_app
    try:
        sys.modules.pop("pruebas", None)
        modulo = importlib.import_module("pruebas")
        resultado = unittest.TestResult()
        unittest.defaultTestLoader.loadTestsFromModule(modulo).run(resultado)
        return resultado
    finally:
        taller.create_app = original


try:
    normal = correr_pruebas()
except Exception as error:
    print("REVISAR ", f"no pude leer pruebas.py: {type(error).__name__}: {error}")
    fallas.append("pruebas.py")
else:
    if not normal.wasSuccessful():
        for prueba, _ in normal.failures + normal.errors:
            print("REVISAR ", f"con tu taller.py no pasa {prueba}")
        print("         Cuando pasen todas, reviso qué detectan.")
        fallas.append("pruebas.py")
    else:
        if not {"subir", "devolver"} <= set(taller.create_app({}).view_functions):
            sys.exit("Les cambiaste el nombre a subir o a devolver en taller.py. Volvé a ponerles el que tenían.")
        with tempfile.TemporaryDirectory() as carpeta:
            if Taller(carpeta).subir("vale.png", foto(), "text/html").status_code != 201:
                # Si rechazás una foto que dice ser otra cosa, no hay un tipo equivocado que devolver.
                CAMBIOS = [(que, cambiar) for que, cambiar in CAMBIOS if cambiar is not tipo_que_dijo]
        for que, cambiar in CAMBIOS:
            if correr_pruebas(cambiar).wasSuccessful():
                print("REVISAR ", f"si {que}, tus pruebas no avisan")
                fallas.append(que)
            else:
                print("bien    ", f"si {que}, tus pruebas avisan")

if fallas:
    sys.exit(f"Casos para revisar: {len(fallas)}")
print("Todo coincide.")
