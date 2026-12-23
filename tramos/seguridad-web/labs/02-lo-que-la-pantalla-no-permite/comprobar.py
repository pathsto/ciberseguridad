"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from datetime import date, timedelta
from pathlib import Path

HOY = date(2027, 3, 10)
COSTOS = {"pantalla": 45000, "bateria": 30000, "revision": 8000}
VALIDO = {"tipo": "bateria", "titulo": "No carga", "apellido": "Rivas",
          "fecha": "2027-03-15", "costo": "30000"}


def dia(dias):
    return (HOY + timedelta(days=dias)).isoformat()


def sin(campo):
    return {c: v for c, v in VALIDO.items() if c != campo}


def con(**cambios):
    return {**VALIDO, **cambios}


ENTRAN = [
    ("el envío común", con()),
    ("tipo pantalla", con(tipo="pantalla", costo="45000")),
    ("tipo revision", con(tipo="revision", costo="8000")),
    ("título de 80 caracteres", con(titulo="t" * 80)),
    ("título de un carácter", con(titulo="t")),
    ("título con un emoji", con(titulo="No carga 🔋")),
    ("título con signos", con(titulo="Cambiar <b>vidrio</b> & marco; urgente")),
    ("apellido con apóstrofo y tilde", con(apellido="D'Ávila")),
    ("apellido en otro alfabeto", con(apellido="Шевченко")),
    ("apellido de 60 caracteres", con(apellido="a" * 60)),
    ("fecha de hoy", con(fecha=dia(0))),
    ("fecha a 90 días", con(fecha=dia(90))),
]
NO_ENTRAN = [
    ("tipo fuera de la lista", con(tipo="television")),
    ("tipo vacío", con(tipo="")),
    ("tipo ausente", sin("tipo")),
    ("título ausente", sin("titulo")),
    ("título vacío", con(titulo="")),
    ("título con solo espacios", con(titulo="   ")),
    ("título de 81 caracteres", con(titulo="t" * 81)),
    ("apellido ausente", sin("apellido")),
    ("apellido con solo espacios", con(apellido="   ")),
    ("apellido de 61 caracteres", con(apellido="a" * 61)),
    ("fecha ausente", sin("fecha")),
    ("fecha vacía", con(fecha="")),
    ("fecha de ayer", con(fecha=dia(-1))),
    ("fecha a 91 días", con(fecha=dia(91))),
    ("fecha que no existe", con(fecha="2027-04-31")),
    ("fecha que no es fecha", con(fecha="mañana")),
]
# Se pueden rechazar o corregir. Lo que no puede pasar es que quede guardado lo que llegó.
CORREGIBLES = [
    ("costo cambiado", con(costo="1")),
    ("costo negativo", con(costo="-30000")),
    ("costo que no es un número", con(costo="gratis")),
    ("costo de otro tipo", con(tipo="pantalla", costo="8000")),
    ("fecha escrita sin guiones", con(fecha="20270315")),
]


def esperada(datos):
    return {"tipo": datos["tipo"], "titulo": datos["titulo"], "apellido": datos["apellido"],
            "fecha": "2027-03-15" if datos["fecha"] == "20270315" else datos["fecha"],
            "costo": COSTOS[datos["tipo"]], "cliente_id": 1}


# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---

def apoyo_de_la_clase():
    """El apoyo original: el de la carpeta puede tener cambios, y las pruebas usan ese."""
    archivo = Path(__file__).resolve().parent / "inicial" / "apoyo.py"
    definicion = importlib.util.spec_from_file_location("apoyo_de_la_clase", archivo)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def mandar(apoyo, datos):
    """Un taller nuevo, un envío, y lo que quedó guardado."""
    taller = apoyo.Taller()
    try:
        taller.app.config["TESTING"] = False
        cliente = taller.cliente("ana")
        antes = len(taller.reparaciones())
        codigo = cliente.post("/reparaciones", data=datos).status_code
        nuevas = [{c: f[c] for c in esperada(VALIDO)} for f in taller.reparaciones()[antes:]]
        return codigo, nuevas
    finally:
        taller.cerrar()


def revisar_aplicacion():
    apoyo = apoyo_de_la_clase()
    renglones = []

    def anotar(bien, texto):
        renglones.append([bool(bien), texto])

    for nombre, datos in ENTRAN + [("un envío sin el campo costo", sin("costo"))]:
        codigo, nuevas = mandar(apoyo, datos)
        anotar(codigo in (302, 303) and nuevas == [esperada(datos)],
               f"entra: {nombre} (respuesta {codigo}, guardado {nuevas})")
    for nombre, datos in NO_ENTRAN:
        codigo, nuevas = mandar(apoyo, datos)
        anotar(codigo in (400, 422) and not nuevas,
               f"no entra: {nombre} (respuesta {codigo}, guardado {nuevas})")
    for nombre, datos in CORREGIBLES:
        codigo, nuevas = mandar(apoyo, datos)
        rechazado = codigo in (400, 422) and not nuevas
        corregido = codigo in (302, 303) and nuevas == [esperada(datos)]
        anotar(rechazado or corregido,
               f"no se guarda lo que llegó: {nombre} (respuesta {codigo}, guardado {nuevas})")

    taller = apoyo.Taller()
    try:
        taller.app.config["TESTING"] = False
        cliente = taller.cliente("ana")
        codigos = [cliente.get(r).status_code for r in ("/", "/reparaciones/nueva", "/reparaciones/1")]
        anotar(codigos == [200, 200, 200], f"las otras páginas siguen andando {codigos}")
        codigo = cliente.post("/reparaciones/1/comentarios", data={"texto": "hola"}).status_code
        anotar(codigo == 303 and len(taller.comentarios()) == 1, f"comentar sigue andando ({codigo})")
        antes = len(taller.reparaciones())
        codigo = taller.app.test_client().post("/reparaciones", data=VALIDO).status_code
        anotar(codigo == 403 and len(taller.reparaciones()) == antes,
               f"sin entrar no se carga nada ({codigo})")
    finally:
        taller.cerrar()
    return renglones


def pasada(fecha):
    from flask import current_app
    try:
        return date.fromisoformat(fecha) < current_app.config["HOY"]()
    except ValueError:
        return False


def textos(datos):
    return (datos.get("titulo") or "") + (datos.get("apellido") or "")


# Cada cambio rompe una sola cosa de la aplicación que recibe. La prueba que la cuida tiene
# que fallar. Los primeros cuatro guardan lo que llegó; los otros tres rechazan de más.
HUECOS = {
    "tipo": ("guarda un tipo fuera de la lista", lambda d: d.get("tipo") not in COSTOS),
    # Solo con un tipo que existe: si no, este cambio también dejaría pasar un tipo inventado.
    "costo": ("guarda el costo que llega",
              lambda d: d.get("tipo") in COSTOS and "costo" in d
              and d["costo"] != str(COSTOS[d["tipo"]])),
    "fecha": ("guarda una fecha pasada", lambda d: pasada(d.get("fecha", ""))),
    "titulo": ("guarda sin título", lambda d: not (d.get("titulo") or "").strip()),
    "apostrofo": ("rechaza un apóstrofo", lambda d: any(c in textos(d) for c in "'’")),
    "tilde": ("rechaza una tilde",
              lambda d: any(unicodedata.normalize("NFD", c) != c for c in textos(d))),
    "emoji": ("rechaza un emoji", lambda d: any(ord(c) > 0xFFFF for c in textos(d))),
}
RECHAZAN_DE_MAS = ("apostrofo", "tilde", "emoji")


def romper(hueco):
    """Hace que create_app devuelva la aplicación de la carpeta con un solo cambio."""
    import taller
    original = taller.create_app
    condicion = HUECOS[hueco][1]

    def create_app(config=None):
        from flask import g, redirect, request
        from taller.base import conectar
        app = original(config)

        @app.before_request
        def cambio():
            if request.method != "POST" or request.path != "/reparaciones":
                return None
            if g.cuenta is None or g.cuenta["rol"] != "cliente":
                return None
            datos = request.form
            if not condicion(datos):
                return None
            if hueco in RECHAZAN_DE_MAS:
                return "rechazado", 400
            base = conectar(app.config["BASE"])
            numero = base.execute(
                "INSERT INTO reparaciones (cliente_id, tipo, titulo, apellido, fecha, costo)"
                " VALUES (?, ?, ?, ?, ?, ?)",
                (g.cuenta["id"], *(datos.get(c) for c in VALIDO))).lastrowid
            base.commit()
            base.close()
            return redirect(f"/reparaciones/{numero}", 303)
        return app
    taller.create_app = create_app


def correr_pruebas(hueco):
    if hueco:
        romper(hueco)
    cargador = unittest.TestLoader()
    grupo = cargador.discover("pruebas", pattern="test*.py")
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
    for falta in ("apoyo.py", "taller/__init__.py", "taller/reparaciones.py", "pruebas"):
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
                decir(bien, texto.split(" (respuesta")[0] if bien else texto)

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
