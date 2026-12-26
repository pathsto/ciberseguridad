"""Comprueba las partes 1 a 4: la aplicación, el buscador y las pruebas. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parent
TITULO = "Vidrio partido"  # el de la reparación 1, que es de Ana

# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---


def apoyo_original():
    """El apoyo.py del laboratorio, por si el de la carpeta cambió. Usa el taller de la carpeta."""
    definicion = importlib.util.spec_from_file_location("apoyo_original", LAB / "inicial" / "apoyo.py")
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def permisos(PNG):
    """Por ruta: cuentas que pueden, cuentas que no, y los datos del pedido."""
    todos = (("ana", "tomas", "carla"), ("bruno", "teo"))
    return {
        "reparaciones.ver": (*todos, {}),
        "reparaciones.comprobante": (*todos, {}),
        "reparaciones.comentar": (*todos, {"texto": "Hola"}),
        "reparaciones.garantia": (("ana",), ("bruno",), {}),
        "reparaciones.editar": (("ana",), ("bruno",), {"titulo": "Otro"}),
        "reparaciones.cancelar": (("ana",), ("bruno",), {}),
        "reparaciones.cambiar_estado": (("tomas",), ("teo",), {"estado": "terminada"}),
        "reparaciones.asignar": (("carla",), (), {"persona": "teo"}),
        "fotos.subir": (("ana",), ("bruno",), {"foto": PNG}),
        "fotos.mostrar": (*todos, {}),
        "facturas.ver": (("ana",), ("bruno",), {}),
    }


def revisar_aplicacion():
    apoyo = apoyo_original()
    renglones = []

    def anotar(bien, texto, detalle=""):
        renglones.append([bool(bien), texto, str(detalle)])

    def pedir(ruta, cuenta, datos):
        """Un taller nuevo por pedido: el código, el texto y si cambió algo en la base."""
        taller = apoyo.Taller()
        try:
            taller.pedir("fotos.subir", "ana", 1, {"foto": apoyo.PNG})
            antes = taller.guardado()
            respuesta = taller.pedir(ruta, cuenta, 1, datos)
            return respuesta.status_code, respuesta.data.decode("utf-8", "replace"), taller.guardado() != antes
        finally:
            taller.cerrar()

    taller = apoyo.Taller()
    rutas = taller.rutas()
    taller.cerrar()
    escriben = {"comentar", "editar", "cancelar", "cambiar_estado", "asignar"}
    for ruta, (pueden, ajenas, datos) in permisos(apoyo.PNG).items():
        if ruta not in rutas:
            if ruta == "facturas.ver":
                continue
            anotar(False, f"falta la ruta {ruta}")
            continue
        for cuenta in pueden:
            codigo, _, cambio = pedir(ruta, cuenta, datos)
            anotar(codigo < 400 and cambio == (ruta.split(".")[1] in escriben),
                   f"{ruta}: {cuenta}, que puede, sigue pudiendo", codigo)
        for cuenta in ajenas:
            codigo, texto, cambio = pedir(ruta, cuenta, datos)
            anotar(codigo == 404 and TITULO not in texto and not cambio,
                   f"{ruta}: {cuenta} recibe 404 y no cambia nada", (codigo, "cambió la base" if cambio else ""))
    for cuenta, numeros, estan in (("ana", "1,3", True), ("tomas", "1,2", True), ("carla", "1,2,3", True),
                                   ("bruno", "1", False), ("bruno", "2,1", False), ("teo", "1", False)):
        codigo, texto, _ = pedir("listados.exportar", cuenta, {"numeros": numeros})
        if estan:
            anotar(codigo == 200 and TITULO in texto and len(texto.split()) >= len(numeros.split(",")),
                   f"listados.exportar: {cuenta} exporta {numeros}", codigo)
        else:
            anotar(codigo < 500 and TITULO not in texto,
                   f"listados.exportar: {cuenta} pide {numeros} y no recibe la de Ana", codigo)
    return {"renglones": renglones, "factura": "facturas.ver" in rutas}


# Cada cambio rompe una sola cosa en la aplicación que recibe. Alguna prueba tiene que fallar.
HUECOS = {
    "comprobante": "muestra el comprobante sin mirar de quién es",
    "comentar": "deja comentar sin mirar de quién es",
    "cancelar": "deja cancelar sin mirar de quién es",
    "tarde": "cancela primero y mira de quién es después: contesta 404, pero ya cambió",
    "foto": "muestra la foto sin mirar de quién es",
    "exportar": "exporta sin mirar de quién es",
    "resumen": "resume las reparaciones de todos",
    "cerrada": "niega el comprobante también a su dueña",
    "factura": "muestra la factura sin mirar de quién es",
    "nueva": "suma una ruta con número que no mira de quién es",
    "ultimas": "suma una ruta sin número que muestra lo de todos",
    "archivo": "suma un archivo con la misma causa y todavía no lo registra",
}
SIN_REGISTRAR = '''"""Lo escribió otra persona del equipo."""
from flask import Blueprint

from .base import abierta
from .ingreso import permitir

rutas = Blueprint("presupuestos", __name__)


@rutas.get("/reparaciones/<int:numero>/presupuesto")
@permitir("cliente")
def presupuesto(numero):
    return str(abierta().execute("SELECT costo FROM reparaciones WHERE id = ?", (numero,)).fetchone()[0])
'''


def romper(hueco):
    """Cambia una ruta de cada aplicación que se arme de acá en adelante."""
    import taller
    from flask import abort, redirect, request
    from taller.base import abierta
    from taller.ingreso import permitir
    from taller.reparaciones import buscar_permitida

    def fila(numero):
        hallada = abierta().execute("SELECT * FROM reparaciones WHERE id = ?", (numero,)).fetchone()
        return hallada or abort(404)

    def mostrar(numero):
        return f"Reparación {numero}: {fila(numero)['titulo']}\n"

    def comentar(numero):
        fila(numero)
        abierta().execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, 1, ?)",
                          (numero, request.form.get("texto", "x")))
        abierta().commit()
        return redirect(f"/reparaciones/{numero}", 303)

    def cancelar(numero):
        fila(numero)
        abierta().execute("UPDATE reparaciones SET estado = 'cancelada' WHERE id = ?", (numero,))
        abierta().commit()
        return redirect(f"/reparaciones/{numero}", 303)

    def tarde(numero):
        respuesta = cancelar(numero)
        buscar_permitida(numero)
        return respuesta

    def foto(numero):
        guardada = abierta().execute("SELECT datos FROM fotos WHERE reparacion_id = ?", (numero,)).fetchone()
        return (guardada["datos"], 200, {"Content-Type": "image/png"}) if guardada else abort(404)

    def exportar():
        return "".join(mostrar(int(n)) for n in request.args.get("numeros", "").split(",") if n.isdigit())

    def todas():
        return "".join(mostrar(n) for n in (1, 2, 3))

    def cerrada(numero):
        abort(404)

    def factura(numero):
        hallada = abierta().execute("SELECT total FROM facturas WHERE reparacion_id = ?", (numero,)).fetchone()
        return f"Total: {hallada['total']}" if hallada else abort(404)

    personas = permitir("cliente", "tecnico", "coordinacion")
    reemplazos = {
        "comprobante": ("reparaciones.comprobante", personas(mostrar)),
        "comentar": ("reparaciones.comentar", personas(comentar)),
        "cancelar": ("reparaciones.cancelar", permitir("cliente")(cancelar)),
        "tarde": ("reparaciones.cancelar", permitir("cliente")(tarde)),
        "foto": ("fotos.mostrar", personas(foto)),
        "exportar": ("listados.exportar", personas(exportar)),
        "resumen": ("listados.resumen", personas(todas)),
        "cerrada": ("reparaciones.comprobante", personas(cerrada)),
        "factura": ("facturas.ver", permitir("cliente")(factura)),
    }
    original = taller.create_app

    def create_app(config=None):
        app = original(config)
        if hueco in reemplazos:
            ruta, vista = reemplazos[hueco]
            app.view_functions[ruta] = vista
        elif hueco == "nueva":
            app.add_url_rule("/reparaciones/<int:numero>/presupuesto", "presupuesto", permitir("cliente")(mostrar))
        elif hueco == "ultimas":
            app.add_url_rule("/ultimas", "ultimas", permitir("cliente")(todas))
        return app
    taller.create_app = create_app


def correr_pruebas(hueco):
    if hueco == "archivo":
        Path("taller/presupuestos.py").write_text(SIN_REGISTRAR, encoding="utf-8")
    elif hueco:
        romper(hueco)
    resultado = unittest.TestResult()
    unittest.TestLoader().discover("pruebas", pattern="test*.py").run(resultado)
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

MUESTRA = '''from flask import Blueprint
rutas = Blueprint("muestra", __name__)

@rutas.get("/a/<int:numero>")
@permitir("cliente")
def descubierta(numero):
    return consultar(numero)

@rutas.post("/b/<int:numero>")
def comentada(numero):
    # Falta buscar_permitida(numero)
    return "usa buscar_permitida(numero)"

@rutas.get("/c/<int:numero>")
def cuidada(numero):
    return pagina(buscar_permitida(numero))

@rutas.post("/d/<int:numero>")
def adentro(numero):
    if request.form:
        with abierta() as con:
            buscar_permitida(numero)
    return "listo"

def ayudante(numero):
    return consultar(numero)

@rutas.get("/e")
def general():
    return "hola"
'''


def pedir(copia, modo):
    """Corre este mismo programa adentro de una copia nueva y lee lo que dejó."""
    with tempfile.TemporaryDirectory() as tmp:
        propia = Path(tmp) / "copia"
        shutil.copytree(copia, propia)
        salida = Path(tmp) / "resultado.json"
        try:
            proceso = subprocess.run(
                [sys.executable, "-I", str(Path(__file__).resolve()), "--interno", modo, str(salida)],
                cwd=propia, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=180)
        except subprocess.TimeoutExpired:
            return None, "tardó más de tres minutos"
        if not salida.exists():
            return None, (proceso.stderr.strip() or "se cortó sin decir por qué")
        return json.loads(salida.read_text(encoding="utf-8")), ""


def buscar(copia, carpeta):
    """Lo que escribe el buscador sobre una carpeta."""
    try:
        proceso = subprocess.run([sys.executable, "-X", "utf8", "buscador.py", str(carpeta)], cwd=copia, text=True,
                                 capture_output=True, encoding="utf-8", errors="replace", timeout=60)
    except subprocess.TimeoutExpired:
        return "", "tardó más de un minuto"
    return proceso.stdout, proceso.stderr.strip()


def main(carpeta):
    for hoja in (sys.stdout, sys.stderr):
        hoja.reconfigure(encoding="utf-8", errors="replace")
    try:
        import flask  # noqa: F401
    except ImportError:
        print("No encuentro Flask. Activá el entorno virtual y probá de nuevo.")
        return 2
    carpeta = Path(carpeta).resolve()
    for falta in ("apoyo.py", "matriz.py", "buscador.py", "taller/reparaciones.py", "pruebas"):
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
            shutil.copytree(carpeta / nombre, copia / nombre, ignore=shutil.ignore_patterns("__pycache__", "*.db"))
        for archivo in carpeta.glob("*.py"):
            shutil.copy(archivo, copia)

        print("== La aplicación")
        dato, motivo = pedir(copia, "aplicacion")
        factura = bool(dato and dato["factura"])
        if dato is None:
            decir(False, "no se pudo usar la aplicación:\n" + motivo)
        else:
            for bien, texto, detalle in dato["renglones"]:
                decir(bien, texto if bien else f"{texto}. Dio {detalle}")
            if not factura:
                print("aviso todavía no está la factura, que llega en la parte 4")

        print("== El buscador")
        muestra = Path(tmp) / "muestra"
        muestra.mkdir()
        (muestra / "muestra.py").write_text(MUESTRA, encoding="utf-8")
        salida, error = buscar(copia, muestra)
        if error:
            decir(False, "se cortó con una muestra:\n" + error)
        for nombre, marca, que in (
                ("descubierta", True, "una ruta con número que no llama a buscar_permitida"),
                ("comentada", True, "una que solo la nombra en un comentario y en un texto"),
                ("cuidada", False, "una que la llama"), ("adentro", False, "una que la llama adentro de un if"),
                ("ayudante", False, "una función que no es una ruta"), ("general", False, "una ruta sin número")):
            decir((nombre in salida) == marca, ("marca " if marca else "no marca ") + que)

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
            for hueco, texto in HUECOS.items():
                if hueco == "factura" and not factura:
                    continue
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
