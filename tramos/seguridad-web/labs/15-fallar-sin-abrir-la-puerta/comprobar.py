"""Comprueba la aplicación y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja sobre una copia temporal y con bases propias: no toca tu carpeta.
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

LAB = Path(__file__).resolve().parent
CAMPOS = ("hora", "actor", "a_nombre_de", "accion", "objeto", "resultado", "referencia")
PERSONAS = ("ana", "bruno", "tomas", "carla")
# Lo que una página de error no tiene que mostrar.
INTERNOS = ("Traceback", "SELECT ", "INSERT ", "UPDATE ", ".py", "sqlite3", "constraint failed",
            "no such table", "falla de prueba", "OperationalError", "IntegrityError")

# --- Parte interna: corre en otro proceso, dentro de la copia de la carpeta ---


def cargar(ruta, nombre):
    """Un archivo original del laboratorio, con otro nombre para no pisar el de la carpeta."""
    definicion = importlib.util.spec_from_file_location(nombre, LAB / "inicial" / ruta)
    modulo = importlib.util.module_from_spec(definicion)
    definicion.loader.exec_module(modulo)
    return modulo


def cuando(evento):
    """La hora de un evento, si está escrita en UTC. Si no, None."""
    try:
        hora = datetime.fromisoformat(evento["hora"].replace("Z", "+00:00"))
    except (KeyError, ValueError, AttributeError):
        return None
    return hora if hora.utcoffset() == timedelta(0) else None


def revisar_aplicacion():
    apoyo = cargar("apoyo.py", "apoyo_original")
    renglones = []

    def anotar(bien, texto, detalle=""):
        renglones.append([bool(bien), texto, str(detalle)])

    def revisar(nombre, accion):
        """Un taller nuevo para cada parte. Si algo se corta, queda dicho y se sigue."""
        taller = apoyo.Taller()
        try:
            accion(taller)
        except Exception as error:
            anotar(False, f"{nombre}: no se pudo terminar de revisar", f"{type(error).__name__}: {error}")
        finally:
            taller.cerrar()

    def eventos(taller, **datos):
        return [e for e in taller.eventos() if all(e.get(k) == v for k, v in datos.items())]

    def permiso(valor):
        def accion(taller):
            taller.en_la_base("UPDATE reparaciones SET autorizadas = ? WHERE id = 4", (valor,))
            ana = taller.cliente("ana")
            r = ana.get("/reparaciones/4")
            anotar(r.status_code >= 400 and "No carga de noche" not in r.text,
                   f"permiso: con autorizadas = {valor!r}, Ana no ve la 4", r.status_code)
            r = ana.get("/")
            anotar(r.status_code == 200 and apoyo.numeros(r) == [1, 2, 3, 5],
                   f"permiso: con autorizadas = {valor!r}, Ana sigue viendo las suyas en la lista",
                   (r.status_code, apoyo.numeros(r)))
            r = ana.get("/resumen")
            anotar(r.status_code == 200 and "No carga de noche" not in r.text,
                   f"permiso: con autorizadas = {valor!r}, el agente tampoco se la cuenta", r.status_code)
        return accion

    for valor in ("", "5", "[1", "null", "Ana"):
        revisar("permiso", permiso(valor))

    def permiso_comun(taller):
        ana, bruno, carla = (taller.cliente(n) for n in ("ana", "bruno", "carla"))
        r = ana.get("/reparaciones/2").status_code, bruno.get("/reparaciones/2").status_code
        anotar(r == (200, 200), "permiso: la 2 la ven Bruno y Ana, que está autorizada", r)
        r = bruno.get("/reparaciones/1").status_code
        anotar(r == 404, "permiso: Bruno sigue sin ver la 1", r)
        taller.en_la_base("UPDATE reparaciones SET autorizadas = '[]' WHERE id = 4")
        r = apoyo.numeros(carla.get("/")), apoyo.numeros(bruno.get("/"))
        anotar(r == ([1, 2, 3, 4, 5], [2, 4]), "permiso: con los datos sanos, cada lista sale completa", r)
    revisar("permiso", permiso_comun)

    def permiso_anotado(taller):
        taller.cliente("ana").get("/reparaciones/4")
        suyos = eventos(taller, objeto="reparacion:4", resultado="error")
        anotar(suyos, "permiso: que la comprobación falló queda anotado como error", taller.registro())
        anotar(len({e.get("referencia") for e in taller.eventos()}) == 1,
               "registro: los eventos de un mismo pedido llevan la misma referencia", taller.registro())
    revisar("permiso", permiso_anotado)

    ROTURAS = {
        "no quedan baterías": (3, None),
        "falla el estado": (1, "UPDATE ON reparaciones"),
        "falla el comentario": (1, "INSERT ON comentarios"),
        "falla el repuesto": (1, "UPDATE ON repuestos"),
    }

    def operacion(nombre, numero, momento):
        def accion(taller):
            if momento:
                taller.en_la_base(f"CREATE TRIGGER rotura BEFORE {momento}"
                                  " BEGIN SELECT RAISE(ABORT, 'falla de prueba'); END")
            tomas, antes = taller.cliente("tomas"), taller.como_quedo(numero)
            r = tomas.post(f"/reparaciones/{numero}/terminar")
            anotar(taller.como_quedo(numero) == antes, f"operación: si {nombre}, no queda nada a medias",
                   taller.como_quedo(numero))
            anotar(r.status_code >= 400, f"operación: si {nombre}, la respuesta avisa", r.status_code)
            propios = eventos(taller, actor="tomas")
            anotar(propios and all(e.get("resultado") != "hecho" for e in propios if e.get("accion") != "ver"),
                   f"operación: si {nombre}, el registro lo cuenta y no dice que se hizo", taller.registro())
            if momento:
                taller.en_la_base("DROP TRIGGER rotura")
                r = tomas.post(f"/reparaciones/{numero}/terminar").status_code
                anotar((r, taller.como_quedo(numero)) == (303, ("terminada", 1, {"pantalla": 1, "bateria": 0})),
                       f"operación: después de «{nombre}», se puede terminar", (r, taller.como_quedo(numero)))
        return accion

    for nombre, (numero, momento) in ROTURAS.items():
        revisar("operación", operacion(nombre, numero, momento))

    def sin_repuesto(taller):
        r = taller.cliente("tomas").post("/reparaciones/2/terminar").status_code, taller.como_quedo(2)
        anotar(r == (303, ("terminada", 1, {"pantalla": 2, "bateria": 0})),
               "operación: una revisión se termina sin gastar repuestos", r)
    revisar("operación", sin_repuesto)

    def pagina(taller):
        ana, tomas = taller.cliente("ana"), taller.cliente("tomas")
        respuestas = {"terminar sin baterías": tomas.post("/reparaciones/3/terminar")}
        taller.en_la_base("DROP TABLE comentarios")
        respuestas["ver una reparación sin la tabla de comentarios"] = ana.get(
            "/reparaciones/1?nota=palabra-privada")
        vistas = []
        for nombre, r in respuestas.items():
            visto = [i for i in (*INTERNOS, taller.temporal.name) if i in r.text]
            anotar(r.status_code >= 400 and not visto, f"página: al {nombre}, no muestra nada interno",
                   (r.status_code, visto))
            if r.status_code < 500:
                continue  # un rechazo previsto, con su propio mensaje: no necesita referencia
            suyas = {e.get("referencia") for e in eventos(taller, resultado="error")
                     if e.get("referencia") and str(e["referencia"]) in r.text}
            anotar(len(suyas) == 1, f"página: al {nombre}, trae la referencia de su evento", suyas)
            vistas.extend(suyas)
            suyo = [e for e in eventos(taller, resultado="error") if e.get("referencia") in suyas]
            anotar(suyo and any("IntegrityError" in str(e) or "OperationalError" in str(e) for e in suyo),
                   f"registro: al {nombre}, el evento dice qué excepción fue", suyo)
        anotar(len(vistas) == len(set(vistas)), "página: cada falla tiene su propia referencia", vistas)
        anotar("palabra-privada" not in taller.registro(),
               "registro: lo que va después del ? en la dirección no se anota", taller.registro())
        r = ana.get("/nada").status_code, ana.post("/reparaciones/1/terminar").status_code
        anotar(r == (404, 403), "página: un 404 y un 403 siguen siendo 404 y 403", r)
    revisar("página", pagina)

    def registro(taller):
        mala = "bulon-gris-20"
        taller.visita().post("/ingresar", data={"nombre": "ana", "clave": mala})
        visita = taller.visita()
        visita.post("/ingresar", data={"nombre": "ana", "clave": apoyo.CLAVE})
        sesion = visita.get_cookie("sesion").value
        anotar(visita.get("/reparaciones/1").status_code == 200, "registro: con la clave se entra")
        visita.get("/resumen")
        taller.cliente("bruno").get("/reparaciones/1")
        taller.cliente("tomas").post("/reparaciones/1/terminar")
        todos = taller.eventos()
        anotar(len(todos) >= 6 and all(isinstance(e, dict) for e in todos),
               "registro: cada renglón es un objeto JSON", taller.registro())
        faltan = {c for e in todos for c in CAMPOS if c not in e}
        anotar(not faltan, "registro: todos los eventos tienen los siete campos", sorted(faltan))
        ahora = datetime.now(timezone.utc)
        raras = [e.get("hora") for e in todos
                 if cuando(e) is None or abs(ahora - cuando(e)) > timedelta(minutes=2)]
        anotar(not raras, "registro: la hora es la de ahora y está en UTC", raras)

        def hay(texto, **datos):
            anotar(eventos(taller, **datos), f"registro: {texto}", taller.registro())
        hay("Ana ve la 1", actor="ana", accion="ver", objeto="reparacion:1", resultado="hecho")
        hay("a Bruno se le niega la 1", actor="bruno", objeto="reparacion:1", resultado="negado")
        hay("Tomás termina la 1", actor="tomas", accion="terminar", objeto="reparacion:1", resultado="hecho")
        hay("el agente resume a nombre de Ana", actor="agente", a_nombre_de="ana", accion="resumir")
        hay("lo que el agente no pudo comprobar también figura a nombre de Ana",
            actor="agente", a_nombre_de="ana", objeto="reparacion:4", resultado="error")
        propias = [e for e in todos if e.get("actor") in PERSONAS and e.get("a_nombre_de") not in (None, e["actor"])]
        anotar(not propias, "registro: quien actúa por su cuenta no figura a nombre de otra persona", propias)
        fallido = eventos(taller, accion="ingresar", resultado="negado")
        anotar(fallido and all(e.get("actor") not in PERSONAS and "ana" in str(e.get("objeto")) for e in fallido),
               "registro: si la clave está mal, no dice que fue Ana; dice con qué cuenta se probó", fallido)
        for que, valor in (("la clave", apoyo.CLAVE), ("la clave mal escrita", mala), ("la sesión", sesion)):
            anotar(valor not in taller.registro(), f"registro: no aparece {que}", taller.registro())
        anotar(len({e.get("referencia") for e in todos}) >= 6,
               "registro: pedidos distintos llevan referencias distintas", taller.registro())
    revisar("registro", registro)

    def nombres(taller):
        cantidades = []
        for nombre in ("nadie", "ana\n10/03 09:00 carla salir cuenta:carla", "ana\r\ncarla", 'a"b\\c', "Zoë 🔧",
                       '", "actor": "carla'):
            antes = len(taller.eventos())
            taller.visita().post("/ingresar", data={"nombre": nombre, "clave": "x"})
            cantidades.append(len(taller.eventos()) - antes)
        anotar(cantidades[0] >= 1 and len(set(cantidades)) == 1,
               "registro: un nombre con saltos de línea o comillas no agrega ni rompe eventos", cantidades)
        anotar(not eventos(taller, actor="carla"), "registro: ningún nombre escrito pasa por quien actuó",
               taller.registro())
    revisar("registro", nombres)
    return renglones


# Cada cambio rompe una sola cosa de la aplicación que recibe. Alguna prueba tiene que fallar.
HUECOS = {
    "abre": "deja pasar cuando la comprobación del permiso falla",
    "calla": "niega y no anota que la comprobación falló",
    "mitad": "guarda la operación de a pedazos",
    "detalle": "muestra la consulta y la ruta en la página de error",
    "referencia": "muestra una referencia que no es la del evento",
    "campos": "no anota qué se hizo ni sobre qué",
    "hora": "anota la hora local, sin decir de qué zona es",
    "salto": "agrega un evento cuando el nombre trae un salto de línea",
    "clave": "anota la clave que se escribió",
    "cookie": "anota la cookie de la sesión",
    "agente": "anota lo que hace el agente como si lo hiciera la persona",
}


def romper(hueco):
    import taller.errores
    import taller.registro
    import taller.reparaciones
    from flask import current_app, request

    def cambiar(modulo, nombre, nueva):
        """Reemplaza una función en su archivo y en los que ya la importaron."""
        vieja = getattr(modulo, nombre)
        for otro in [m for n, m in sys.modules.items() if n.split(".")[0] == "taller"]:
            if getattr(otro, nombre, None) is vieja:
                setattr(otro, nombre, nueva)

    if hueco == "abre":
        cambiar(taller.permisos, "puede_ver", cargar("taller/permisos.py", "permisos_originales").puede_ver)
    elif hueco == "calla":
        def puede_ver(cuenta, reparacion):
            if cuenta["rol"] == "coordinacion" or cuenta["id"] in (reparacion["cliente_id"], reparacion["tecnico_id"]):
                return True
            try:
                return cuenta["id"] in json.loads(reparacion["autorizadas"])
            except Exception:
                return False
        cambiar(taller.permisos, "puede_ver", puede_ver)
    elif hueco == "mitad":
        cambiar(taller.trabajo, "terminar", cargar("taller/trabajo.py", "trabajo_original").terminar)
    elif hueco == "detalle":
        suya = taller.errores.preparar
        carpeta = Path(taller.__file__).parent

        def agregar(respuesta):
            if respuesta.status_code >= 500:
                respuesta.set_data(respuesta.get_data(as_text=True) + (
                    "<pre>Traceback (most recent call last):\n"
                    f"  File {carpeta / 'reparaciones.py'}, line 36, in pagina\n"
                    "    SELECT cuentas.nombre, texto FROM comentarios WHERE reparacion_id = ?\n"
                    f"  File {carpeta / 'trabajo.py'}, line 14, in terminar\n"
                    "    UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?\n"
                    "sqlite3.IntegrityError: CHECK constraint failed: cantidad >= 0</pre>"))
            return respuesta

        def preparar(app):
            suya(app)
            app.after_request(agregar)
        cambiar(taller.errores, "preparar", preparar)
    else:
        def retocar(evento):
            """Los renglones que quedan en lugar de ese."""
            datos = [evento]
            if hueco == "referencia":
                evento["referencia"] = "0" * 12
            elif hueco == "campos":
                del evento["accion"], evento["objeto"]
            elif hueco == "hora":
                evento["hora"] = datetime.now().isoformat(timespec="seconds")
            elif hueco == "salto" and "\n" in request.form.get("nombre", ""):
                datos.append({**evento, "actor": "carla"})
            elif hueco == "clave" and "clave" in request.form:
                evento["detalle"] = request.form["clave"]
            elif hueco == "cookie" and "sesion" in request.cookies:
                evento["detalle"] = request.cookies["sesion"]
            elif hueco == "agente" and evento["actor"] == "agente":
                evento.update(actor=evento["a_nombre_de"], a_nombre_de=None)
            return "".join(json.dumps(d) + "\n" for d in datos)

        suya = taller.registro.anotar

        def anotar(*datos, **mas):
            archivo = Path(current_app.config["REGISTRO"])
            antes = archivo.read_text("utf-8") if archivo.exists() else ""
            suya(*datos, **mas)
            nuevos = archivo.read_text("utf-8")[len(antes):].split("\n")[:-1]
            archivo.write_text(antes + "".join(retocar(json.loads(r)) for r in nuevos), "utf-8")
        cambiar(taller.registro, "anotar", anotar)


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
    # Una hora local distinta de UTC: si no, en una máquina en UTC no se nota la diferencia.
    os.environ["TZ"] = "ART3"
    if hasattr(time, "tzset"):
        time.tzset()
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
    for falta in ("apoyo.py", "taller/permisos.py", "taller/registro.py", "pruebas"):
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
                decir(bien, texto if bien else f"{texto}. Dio {detalle}")

        print("== Tus pruebas")
        entera, motivo = pedir(copia, "pruebas:")
        if entera is None:
            decir(False, "no se pudieron correr:\n" + motivo)
        elif not entera["bien"] or not entera["cuantas"]:
            decir(False, f"con tu aplicación tienen que pasar todas; no pasan: {entera['malas']}")
        elif renglones is None or not all(r[0] for r in renglones):
            print("aviso primero corregí la aplicación: después se mira qué notan tus pruebas")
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
