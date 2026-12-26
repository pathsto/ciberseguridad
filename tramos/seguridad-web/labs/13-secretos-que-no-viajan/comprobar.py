"""Comprueba la carpeta de trabajo: el servicio, el repositorio, el detector, la aplicación y las pruebas.

Uso: comprobar.py [carpeta]. La aplicación y las pruebas corren en una copia temporal.
Nunca muestra una clave.
"""
import importlib.util
import json
import logging
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True  # no deja archivos en la carpeta del laboratorio
LAB = Path(__file__).resolve().parent
CLAVE = re.compile("tlr_[A-Za-z0-9]{32}")
EJEMPLO = "tlr_CAMBIAR_ESTA_CLAVE"
NOMBRES = ("AVISOS", "TURNOS", "REPUESTOS")
ESCAPADAS = ("avisos", "respaldo", "turnos", "repuestos")


def cargar(ruta, nombre):
    definicion = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


# --- Parte interna: corre en otro proceso, dentro de la copia ---

def revisar_detector():
    sospechosa = cargar(Path.cwd().parent / "detector.py", "detector_propio").sospechosa
    clave = "tlr_" + "a1B2" * 8
    renglones = []
    for texto in (f'CLAVE = "{clave}"', f"AVISOS={clave}", f'const CLAVE = "{clave}";', f"pedido tipo=x clave={clave}"):
        renglones.append([bool(sospechosa(texto)), "el detector marca una clave del servicio en: "
                          + texto.replace(clave, "tlr_…"), "que no"])
    comunes = ("", "<h1>Reparaciones</h1>", "def lista():", "from datetime import date")
    marcados = [t for t in comunes if sospechosa(t)]
    renglones.append([not marcados, "el detector no marca renglones comunes", marcados])
    return renglones


class Hoja(logging.Handler):
    """Junta todo lo que la aplicación anota."""

    def __init__(self):
        super().__init__(logging.NOTSET)
        self.renglones = []

    def emit(self, hecho):
        self.renglones.append(logging.Formatter().format(hecho))


def revisar_aplicacion():
    apoyo = cargar(LAB / "inicial" / "plantilla" / "apoyo.py", "apoyo_original")
    renglones = []

    def anotar(bien, texto, detalle=""):
        renglones.append([bool(bien), texto, CLAVE.sub("tlr_…", str(detalle))])

    hoja = Hoja()
    logging.getLogger().addHandler(hoja)
    logging.getLogger().setLevel(logging.DEBUG)
    logging.getLogger("taller").setLevel(logging.DEBUG)
    taller = apoyo.Taller()
    try:
        ana, tomas, nadie = taller.cliente("ana"), taller.cliente("tomas"), taller.app.test_client()
        recorrido = []

        def pedir(cliente, ruta, metodo="GET", **datos):
            respuesta = cliente.open(ruta, method=metodo, buffered=True, **datos)
            recorrido.append((f"{metodo} {ruta}", respuesta.status_code, f"{respuesta.headers}{respuesta.text}"))
            return respuesta

        r = pedir(tomas, "/reparaciones/1/avisar", "POST")
        anotar(r.status_code == 303, "avisar anda con la clave de claves.env", r.status_code)
        r = pedir(ana, "/turnos")
        anotar(r.status_code == 200 and r.is_json and r.json == ["9:00", "11:30", "16:00"],
               "/turnos le da los horarios a un cliente, como una lista en JSON", (r.status_code, r.text[:80]))
        r = pedir(nadie, "/turnos")
        anotar(r.status_code in (302, 303, 401, 403), "/turnos no contesta sin haber entrado", r.status_code)
        hoja.renglones.clear()
        r = pedir(tomas, "/repuestos/pantalla")
        anotar(r.status_code == 200 and "21000" in r.text, "el precio de un repuesto anda", r.status_code)
        anotado = "\n".join(hoja.renglones)
        anotar("pantalla" in anotado, "el registro sigue diciendo qué repuesto se pidió", anotado)
        for cliente, rutas in ((nadie, ("/ingresar", "/")),
                               (ana, ("/", "/reparaciones/1", "/reparaciones/nueva", "/resumen", "/no-existe",
                                      "/static/turnos.js", "/static/costo.js", "/static/reparacion.js",
                                      "/repuestos/pantalla")),
                               (tomas, ("/", "/reparaciones/1", "/repuestos/no-existe"))):
            for ruta in rutas:
                pedir(cliente, ruta)
        guion = next(t for n, _, t in recorrido if n == "GET /static/turnos.js")
        anotar("servicio.invalid" not in guion and "/turnos" in guion,
               "turnos.js le pide los horarios al taller y no al servicio")
        for nombre in ("avisos", "turnos", "repuestos"):
            taller.servicio.revocar(nombre)
        codigos = [pedir(tomas, "/reparaciones/1/avisar", "POST").status_code, pedir(ana, "/turnos").status_code,
                   pedir(tomas, "/repuestos/pantalla").status_code]
        anotar(codigos == [502] * 3, "con las claves revocadas, los tres pedidos dan 502", codigos)

        def trae(texto):
            # También la mitad de una clave es demasiado.
            return CLAVE.search(texto) or any(c[:20] in texto or c[-16:] in texto for c in taller.claves.values())
        con_clave = [n for n, _, t in recorrido if trae(t)]
        anotar(not con_clave, f"ninguna de las {len(recorrido)} respuestas del recorrido trae una clave", con_clave)
        anotar(not trae("\n".join(hoja.renglones)), "el registro no trae ninguna clave")
    finally:
        taller.cerrar()

    def arranca(claves=None):
        """None si arrancó; si no, lo que dijo al cortarse."""
        otro = apoyo.Taller()
        try:
            if claves is None:
                otro.archivo.unlink()
                apoyo.create_app({"BASE": otro.ruta, "CLAVES": str(otro.archivo), "SERVICIO": otro.servicio})
            else:
                otro.arrancar({n: claves.get(n, otro.claves[n]) for n in NOMBRES if claves.get(n, "") is not None})
        except (Exception, SystemExit) as error:
            return f"{type(error).__name__}: {error}"
        finally:
            otro.cerrar()
        return None

    anotar(arranca({}) is None, "con las tres claves puestas, arranca")
    for texto, valor in (("si falta", None), ("si está vacía", ""), ("si es la del ejemplo", EJEMPLO)):
        for nombre in NOMBRES:
            dijo = arranca({nombre: valor})
            anotar(dijo is not None and nombre in dijo.upper(),
                   f"{texto} {nombre}, no arranca y dice cuál es", dijo or "arrancó")
    anotar(arranca() is not None, "sin el archivo de claves, no arranca")
    return renglones


# Cada cambio agrega una falla a la aplicación que recibe. Alguna prueba tiene que notarla.
HUECOS = {
    "guion": "manda una clave en turnos.js",
    "pagina": "manda una clave en la página para cargar una reparación",
    "error": "muestra una clave en la página de error del servicio",
    "cabecera": "manda una clave en una cabecera",
    "registro": "anota la clave al pedir un repuesto",
    "falta": "arranca aunque falte una clave",
    "ejemplo": "arranca con la clave del ejemplo",
}


def romper(hueco):
    import taller
    from flask import request
    original = taller.create_app

    def create_app(config=None):
        texto = Path(config["CLAVES"]).read_text("utf-8") if Path(config["CLAVES"]).exists() else ""
        try:
            app = original(config)
        except (Exception, SystemExit):
            con_ejemplo = EJEMPLO in texto
            if (hueco == "ejemplo" and con_ejemplo) or (hueco == "falta" and not con_ejemplo):
                return None
            raise
        clave = "tlr_" + "Z9y8" * 8
        # La clave de ese taller: una prueba del registro puede buscar esa y no la forma.
        propia = re.search(r"^\s*REPUESTOS\s*=\s*(\S+)", texto, re.M)

        @app.after_request
        def falla(respuesta):
            donde = {"guion": request.path == "/static/turnos.js", "pagina": request.path == "/reparaciones/nueva",
                     "error": respuesta.status_code == 502}
            if donde.get(hueco):
                respuesta.direct_passthrough = False
                respuesta.set_data(respuesta.get_data() + f"\n<!-- {clave} -->\n".encode())
            if hueco == "cabecera":
                respuesta.headers["X-Servicio"] = clave
            if hueco == "registro" and request.path.startswith("/repuestos/"):
                logging.getLogger("taller").warning("clave=%s", propia[1] if propia else clave)
            return respuesta
        return app
    taller.create_app = create_app


def correr_pruebas(hueco):
    if hueco:
        romper(hueco)
    grupo = unittest.TestLoader().discover("pruebas", pattern="test*.py")
    resultado = unittest.TestResult()
    grupo.run(resultado)
    malas = resultado.failures + resultado.errors
    return {"cuantas": resultado.testsRun, "bien": resultado.wasSuccessful(),
            "malas": sorted({p.id().split(" ")[0] for p, _ in malas}),
            "salteadas": len(resultado.skipped) + len(resultado.expectedFailures)}


def interno(modo, salida):
    sys.path.insert(0, str(Path.cwd()))
    sys.path.insert(1, str(LAB / "inicial"))  # el servicio simulado, tal como viene
    parte, _, hueco = modo.partition(":")
    dato = {"detector": revisar_detector, "aplicacion": revisar_aplicacion}.get(
        parte, lambda: correr_pruebas(hueco))()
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
        return None, CLAVE.sub("tlr_…", proceso.stderr.strip()) or "se cortó sin decir por qué"
    return json.loads(salida.read_text(encoding="utf-8")), ""


def git(repo, *args):
    proceso = subprocess.run(["git", *args], cwd=repo, capture_output=True)
    return proceso.stdout.decode("utf-8", errors="replace") if proceso.returncode == 0 else None


def main(carpeta):
    for hoja in (sys.stdout, sys.stderr):
        hoja.reconfigure(encoding="utf-8", errors="replace")
    carpeta = Path(carpeta).resolve()
    repo = carpeta / "repo"
    for falta in ("servicio.json", "detector.py", "repo/.git", "repo/taller/__init__.py", "repo/pruebas"):
        if not (carpeta / falta).exists():
            print(f"No encuentro {falta} en {carpeta}. ¿Es tu carpeta taller13? ¿Corriste preparar.py?")
            return 2
    if git(repo, "rev-parse", "HEAD") is None:
        print("No puedo leer el repositorio con git.")
        return 2
    fallas = 0

    def decir(bien, texto):
        nonlocal fallas
        fallas += not bien
        print("bien " if bien else "FALLA", texto)

    print("== El servicio")
    servicio = cargar(LAB / "inicial" / "servicio.py", "servicio_original").Servicio(carpeta / "servicio.json")
    for nombre in ESCAPADAS:
        viejas = [c for c in servicio.claves if c["nombre"] == nombre]
        decir(bool(viejas) and not viejas[0]["vale"], f"la clave «{nombre}», que se escapó, está revocada")
    archivo = repo / "claves.env"
    puestas = {}
    if archivo.exists():
        for renglon in archivo.read_text("utf-8", errors="replace").splitlines():
            nombre, _, valor = renglon.partition("=")
            puestas[nombre.strip()] = valor.strip()
    for nombre in NOMBRES:
        dato = servicio.cual(puestas.get(nombre, ""))
        decir(bool(dato) and dato["vale"] and dato["para"] == nombre.lower() and dato["nombre"] not in ESCAPADAS,
              f"en claves.env, {nombre} es una clave nueva que el servicio acepta")

    print("== El repositorio")
    seguidos = (git(repo, "ls-files", "-z") or "").split("\0")[:-1]
    decir("claves.env" not in seguidos and git(repo, "check-ignore", "claves.env") is not None,
          "Git ignora claves.env")
    con_clave = [n for n in seguidos if (repo / n).is_file()
                 and any(servicio.cual(c) for c in CLAVE.findall((repo / n).read_text("utf-8", errors="replace")))]
    decir(not con_clave, "ningún archivo de la versión de hoy trae una clave del servicio"
          + (f": {', '.join(con_clave)}" if con_clave else ""))
    cambios = git(repo, "status", "--porcelain")
    decir(cambios == "", "los cambios están guardados en un commit" + (f". Falta:\n{cambios}" if cambios else ""))
    historia = git(repo, "log", "--all", "-m", "-p", "--text", "--no-textconv", "--no-ext-diff", "--format=%B") or ""
    nuevas = [c for c in set(CLAVE.findall(historia)) if (servicio.cual(c) or {}).get("vale")]
    decir(not nuevas, "la historia no tiene ninguna clave que todavía valga")
    hojas = [a for a in sorted((repo / "registro").rglob("*")) if a.is_file()]
    decir(any("repuestos tipo=pantalla" in a.read_text("utf-8", errors="replace") for a in hojas),
          "el registro guardado conserva los pedidos anteriores")
    viejas = [str(a.relative_to(repo)) for a in hojas
              if any(servicio.cual(c) for c in CLAVE.findall(a.read_text("utf-8", errors="replace")))]
    decir(not viejas, "el registro guardado ya no trae claves" + (f": {', '.join(viejas)}" if viejas else ""))

    with tempfile.TemporaryDirectory() as tmp:
        copia = Path(tmp) / "repo"
        copia.mkdir()
        for nombre in ("taller", "pruebas"):
            shutil.copytree(repo / nombre, copia / nombre, ignore=shutil.ignore_patterns("__pycache__", "*.db"))
        for suelto in [*repo.glob("*.py"), *repo.glob("*.ejemplo.env")]:
            shutil.copy(suelto, copia)
        shutil.copy(carpeta / "detector.py", tmp)
        shutil.copy(LAB / "inicial" / "servicio.py", tmp)

        def mostrar(titulo, modo):
            print("== " + titulo)
            renglones, motivo = pedir(copia, modo)
            if renglones is None:
                return decir(False, "se cortó:\n" + motivo)
            for bien, texto, detalle in renglones:
                decir(bien, texto if bien or not detalle else f"{texto}. Dio: {detalle}")

        mostrar("Tu detector", "detector")
        if importlib.util.find_spec("flask") is None:
            decir(False, "no encuentro Flask: activá el entorno virtual para revisar la aplicación y las pruebas")
        else:
            mostrar("La aplicación", "aplicacion")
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
