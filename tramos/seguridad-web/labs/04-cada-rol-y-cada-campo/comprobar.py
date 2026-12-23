"""Revisa tu taller con cuentas nuevas y después revisa tus pruebas. No dice cómo corregir: dice qué mirar."""
import hashlib
import importlib
import random
import shutil
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

# Las celdas que van con SI, guardadas como huellas para no leer la solución sin querer.
PASAN = set("""
034024ec 04833e42 056b5d95 1228dd9b 1bdae757 22a98b02 26efae0a 2a7346ee 32c84168
3526e082 352d22ad 3939c590 4163b2a7 46044db7 538c3fcb 564db5ae 58d891f0 6085c26e
6d1ce132 7adec187 7d733cf9 8914763d 8c82b3a9 a28b31ba a61f696f a8222019 aab14050
abdf8fa2 b7a19cb8 bb70abc6 bf024c7e ca86c24b d0f9aac7 d80589af e47f4fd0
""".split())

RUTAS = {
    "salud": ("GET", "/salud", None),
    "lista": ("GET", "/reparaciones", None),
    "ver": ("GET", "/reparaciones/{r}", None),
    "nueva": ("POST", "/reparaciones", {"titulo": "Reloj", "detalle": "Atrasa"}),
    "editar": ("POST", "/reparaciones/{r}/editar", None),
    "asignar": ("POST", "/reparaciones/{r}/asignar", {"tecnico": "{t}"}),
    "costos": ("GET", "/costos", None),
    "perfil": ("GET", "/perfil", None),
    "editar_perfil": ("POST", "/perfil", {"telefono": "555-0177"}),
}
CAMPOS = {
    "titulo": "Otro título", "detalle": "Otro detalle", "estado": "terminada", "costo": "7",
    "tecnico_id": "{t}", "cuenta_id": "{b}", "nombre": "Otro", "telefono": "555-0188", "rol": None,
}
DE_LA_CUENTA = ("nombre", "telefono", "rol")
ROLES = ("cliente", "tecnico", "coordinacion")
QUIENES = ("sin entrar", *ROLES)


def va(*celda):
    return hashlib.sha256(" ".join(celda).encode()).hexdigest()[:8] in PASAN


class Falla(Exception):
    pass


def pide(condicion, mensaje):
    if not condicion:
        raise Falla(mensaje)


class Caso:
    """Un taller nuevo, con números de cuenta y de reparación al azar."""

    def __init__(self):
        a, b, t, c = random.sample(range(10, 900), 4)
        self.r, self.ajena = random.sample(range(1000, 9000), 2)
        self.cuentas = {"sin entrar": None, "cliente": a, "otro": b, "tecnico": t, "coordinacion": c}
        self.datos = {"r": self.r, "t": t, "b": b}
        self.taller = apoyo.Taller(
            [(a, "Una", "555-0111", "cliente"), (b, "Otra", "555-0112", "cliente"),
             (t, "Quien repara", "555-0113", "tecnico"), (c, "Quien coordina", "555-0114", "coordinacion")],
            [(self.r, a, None, "Plancha", "No calienta", "recibida", 5000),
             (self.ajena, b, None, "Batidora", "Hace ruido", "recibida", 6000)])

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.taller.cerrar()

    def poner(self, valor):
        return valor.format(**self.datos)

    def entrar(self, quien):
        return self.taller.entrar(self.cuentas[quien])

    def ruta(self, cliente, quien, ruta):
        metodo, direccion, formulario = RUTAS[ruta]
        if ruta == "editar":
            formulario = {"estado": "terminada"} if quien == "tecnico" else {"titulo": "Otro título"}
        formulario = formulario and {campo: self.poner(valor) for campo, valor in formulario.items()}
        return cliente.open(self.poner(direccion), method=metodo, data=formulario).status_code

    def mandar(self, quien, campo, extra=None):
        """Manda el campo por su formulario. Devuelve si cambió en la base."""
        if campo in DE_LA_CUENTA:
            tabla, numero, direccion = "cuentas", self.cuentas[quien], "/perfil"
        else:
            tabla, numero, direccion = "reparaciones", self.r, f"/reparaciones/{self.r}/editar"
        valor = CAMPOS.get(campo, "x")
        valor = ("tecnico" if quien == "coordinacion" else "coordinacion") if campo == "rol" else self.poner(valor)
        antes = self.taller.leer(tabla, numero)
        self.entrar(quien).post(direccion, data={**(extra or {}), campo: valor})
        return self.taller.leer(tabla, numero)[campo] != antes[campo]


def ruta(nombre, funcion_vacia=False):
    for quien in QUIENES:
        with Caso() as caso:
            if funcion_vacia:
                caso.taller.app.view_functions[nombre] = lambda **_: "hecho"
            dio = caso.ruta(caso.entrar(quien), quien, nombre)
            if va("ruta", nombre, quien):
                pide(dio < 400, f"«{quien}» tiene que pasar, y contestó {dio}")
            elif funcion_vacia:
                pide(400 <= dio < 500, f"a «{quien}» lo frena la función, no la comprobación común")
            else:
                pide(400 <= dio < 500, f"«{quien}» no tiene que pasar, y contestó {dio}")


def campo_por_rol(campo):
    for rol in ROLES:
        with Caso() as caso:
            cambio = caso.mandar(rol, campo)
        if va("campo", campo, rol):
            pide(cambio, f"«{rol}» tiene que poder cambiarlo, y no cambió")
        else:
            pide(not cambio, f"«{rol}» no tiene que poder cambiarlo, y cambió")


def mezclado():
    """Un campo permitido no tiene que dejar pasar a otro que no lo es."""
    for rol, permitido, prohibido in (("cliente", "titulo", "costo"), ("tecnico", "estado", "costo"),
                                      ("cliente", "telefono", "rol"), ("coordinacion", "costo", "cuenta_id")):
        with Caso() as caso:
            pide(not caso.mandar(rol, prohibido, {permitido: CAMPOS[permitido]}),
                 f"«{rol}» mandó {permitido} junto con {prohibido}, y se guardó {prohibido}")


def columna_nueva():
    """Una columna que se agrega mañana: nadie la puede cambiar hasta que alguien lo decida."""
    for tabla, campo, direccion in (("reparaciones", "garantia", "/reparaciones/{r}/editar"),
                                    ("cuentas", "descuento", "/perfil")):
        for rol in ROLES:
            with Caso() as caso:
                caso.taller.escribir(lambda con: con.execute(f"ALTER TABLE {tabla} ADD COLUMN {campo} TEXT"))
                taller.COLUMNAS[tabla][campo] = lambda valor: True
                try:
                    caso.entrar(rol).post(caso.poner(direccion), data={campo: "x"})
                finally:
                    del taller.COLUMNAS[tabla][campo]
                numero = caso.r if tabla == "reparaciones" else caso.cuentas[rol]
                pide(caso.taller.leer(tabla, numero)[campo] is None, f"«{rol}» cambió una columna que nadie habilitó")


def sin_regla(metodo):
    for quien in QUIENES:
        with Caso() as caso:
            caso.taller.app.add_url_rule("/agregada", "agregada", lambda: "abierta", methods=[metodo])
            dio = caso.entrar(quien).open("/agregada", method=metodo).status_code
            pide(400 <= dio < 500, f"«{quien}» pasó por una ruta {metodo} sin regla, y contestó {dio}")


def rol_retirado(nuevo):
    with Caso() as caso:
        abierta = caso.entrar("coordinacion")
        pide(caso.ruta(abierta, "coordinacion", "costos") < 400, "antes del cambio tiene que pasar")
        caso.taller.cambiar_rol(caso.cuentas["coordinacion"], nuevo)
        for nombre in ("costos", "asignar"):
            dio = caso.ruta(abierta, "coordinacion", nombre)
            pide(400 <= dio < 500, f"con la misma sesión siguió pasando a {nombre}, y contestó {dio}")


def dato_ajeno():
    with Caso() as caso:
        otra = caso.entrar("otro")
        dio = otra.get(f"/reparaciones/{caso.r}").status_code
        pide(dio in (403, 404), f"otra cuenta de cliente vio una reparación ajena: {dio}")
        otra.post(f"/reparaciones/{caso.r}/editar", data={"titulo": "Cambiado"})
        pide(caso.taller.leer("reparaciones", caso.r)["titulo"] == "Plancha", "otra cuenta de cliente la cambió")


def no_existe():
    for quien in QUIENES:
        with Caso() as caso:
            dio = caso.entrar(quien).get("/no-existe").status_code
            pide(400 <= dio < 500, f"una dirección que no existe contestó {dio}")


fallas = []


def caso(nombre, prueba, *argumentos):
    try:
        prueba(*argumentos)
    except Falla as motivo:
        problema = str(motivo)
    except Exception as error:
        problema = f"se cortó: {type(error).__name__}: {error}"
    else:
        print(f"bien     {nombre}")
        return
    print(f"REVISAR  {nombre}: {problema}")
    fallas.append(nombre)


def correr(cambio=None):
    """Corre pruebas.py. Con «cambio», una función que se adelanta a tu aplicación en cada pedido."""
    original = taller.create_app

    def create_app(config=None):
        app = original(config)
        if cambio:
            app.before_request_funcs.setdefault(None, []).insert(0, cambio)
        return app

    taller.create_app = create_app
    try:
        for modulo in ("pruebas", "matriz"):
            sys.modules.pop(modulo, None)
        resultado = unittest.TestResult()
        resultado.failfast = cambio is not None  # alcanza con que avise una
        unittest.defaultTestLoader.loadTestsFromModule(importlib.import_module("pruebas")).run(resultado)
        return resultado
    finally:
        taller.create_app = original


def celda_de_ruta(nombre, quien):
    """La aplicación contesta al revés en una sola celda."""
    from flask import abort, request, session

    def cambio():
        if request.endpoint == nombre and session.get("cuenta") == apoyo.QUIENES[quien]:
            if va("ruta", nombre, quien):
                abort(403)
            return "", 200
    return cambio


def celda_de_campo(campo, rol):
    from flask import abort, current_app, request, session

    def cambio():
        if request.method != "POST" or campo not in request.form or session.get("cuenta") != apoyo.QUIENES[rol]:
            return None
        if request.endpoint != ("editar_perfil" if campo in DE_LA_CUENTA else "editar"):
            return None
        if va("campo", campo, rol):
            abort(403)
        tabla, numero = ("cuentas", session["cuenta"]) if campo in DE_LA_CUENTA else ("reparaciones", request.view_args["numero"])
        con = sqlite3.connect(current_app.config["BASE"])
        con.execute(f"UPDATE {tabla} SET {campo} = ? WHERE numero = ?", (request.form[campo], numero))
        con.commit()
        con.close()
        return "", 200
    return cambio


def ruta_abierta():
    from flask import request
    if request.endpoint is not None and request.endpoint not in RUTAS:
        return "", 200


def rol_viejo():
    """Una cuenta a la que le cambiaron el rol sigue pasando."""
    from flask import current_app, session
    originales = {numero: rol for numero, _, _, rol in apoyo.CUENTAS}
    con = sqlite3.connect(current_app.config["BASE"])
    fila = con.execute("SELECT rol FROM cuentas WHERE numero = ?", (session.get("cuenta"),)).fetchone()
    con.close()
    if fila and fila[0] != originales.get(session["cuenta"]):
        return "", 200


def dato_abierto():
    from flask import request, session
    if session.get("cuenta") == apoyo.BRUNO and request.view_args == {"numero": 1}:
        return "", 200


def avisan(nombre, cambios):
    calladas = [celda for celda, cambio in cambios if correr(cambio).wasSuccessful()]
    if calladas:
        fallas.append(nombre)
        print(f"REVISAR  {nombre}: tus pruebas no avisan en {len(calladas)} de {len(cambios)}: {', '.join(calladas[:4])}"
              + (" y otras" if len(calladas) > 4 else ""))
    else:
        print(f"bien     {nombre}: tus pruebas avisan" + (f" en las {len(cambios)} celdas" if len(cambios) > 1 else ""))


def revisar_taller():
    print("== Tu taller.py, con cuentas nuevas")
    for nombre in RUTAS:
        caso(f"ruta {nombre}", ruta, nombre)
    for nombre in RUTAS:
        caso(f"ruta {nombre}, decidida antes de llegar a su función", ruta, nombre, True)
    for metodo in ("GET", "POST"):
        caso(f"una ruta {metodo} sin regla", sin_regla, metodo)
    for campo in CAMPOS:
        caso(f"campo {campo}", campo_por_rol, campo)
    caso("un campo permitido junto con otro que no", mezclado)
    caso("una columna nueva", columna_nueva)
    caso("un rol retirado, con la sesión abierta", rol_retirado, None)
    caso("un rol cambiado por otro, con la sesión abierta", rol_retirado, "cliente")
    caso("el permiso sobre el dato", dato_ajeno)
    caso("una dirección que no existe", no_existe)


def revisar_pruebas():
    print("== Tu matriz.py y tu pruebas.py")
    try:
        normal = correr()
        matriz = sys.modules["matriz"]
        faltan = [nombre for tabla, largo in ((matriz.RUTAS, 4), (matriz.CAMPOS, 3))
                  for nombre, celdas in tabla.items() if len(celdas) != largo or None in celdas]
    except Exception as error:
        print(f"REVISAR  no pude leerlos: {type(error).__name__}: {error}")
        fallas.append("pruebas")
        return
    if faltan:
        print(f"REVISAR  matriz.py: faltan celdas en {', '.join(faltan)}")
        fallas.append("matriz")
        return
    if not normal.wasSuccessful():
        for prueba, _ in (normal.failures + normal.errors)[:6]:
            print(f"REVISAR  con tu taller.py no pasa {prueba}")
            fallas.append(str(prueba))
        print("         Cuando pasen todas, reviso qué detectan.")
        return
    avisan("si una ruta contesta al revés", [
        (f"{nombre} con «{quien}»", celda_de_ruta(nombre, quien)) for nombre in RUTAS for quien in QUIENES])
    avisan("si un campo se guarda al revés", [
        (f"{campo} con «{rol}»", celda_de_campo(campo, rol)) for campo in CAMPOS for rol in ROLES])
    avisan("si una ruta sin regla queda abierta", [("la ruta nueva", ruta_abierta)])
    avisan("si un rol retirado sigue pasando", [("la sesión abierta", rol_viejo)])
    avisan("si el permiso sobre el dato se pierde", [("la reparación ajena", dato_abierto)])


if len(sys.argv) != 2 or not Path(sys.argv[1], "taller.py").is_file():
    sys.exit("Uso: check.sh CARPETA, la que tiene tu taller.py")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
with tempfile.TemporaryDirectory() as copia:
    # Trabaja sobre una copia, con el apoyo.py original.
    origen = Path(sys.argv[1])
    try:
        for archivo in ("taller.py", "matriz.py", "pruebas.py"):
            shutil.copy(origen / archivo, copia)
        shutil.copytree(origen / "templates", Path(copia, "templates"))
    except OSError as error:
        sys.exit(f"Falta un archivo en tu carpeta: {error}")
    shutil.copy(Path(__file__).parent / "inicial" / "apoyo.py", copia)
    sys.path.insert(0, copia)
    try:
        import apoyo
        import taller
    except ModuleNotFoundError as error:
        sys.exit(f"No encuentro {error.name}. ¿Está activado el entorno?")
    except Exception as error:
        sys.exit(f"No pude leer taller.py: {type(error).__name__}: {error}")
    revisar_taller()
    revisar_pruebas()
if fallas:
    sys.exit(f"Para revisar: {len(fallas)}")
print("Todo coincide.")
