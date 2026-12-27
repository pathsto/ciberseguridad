"""Prueba tu control.py, tu aprobadas.json y tu limites.py en una carpeta temporal, con los demás archivos como vinieron."""
import contextlib
import copy
import importlib
import io
import json
import pathlib
import shutil
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
TUYOS = ("control", "limites")
PASAN = ("V-1", "V-5")
fallas = 0


def ver(que, control):
    """Escribe un renglón por control. El control devuelve qué está mal, o None."""
    global fallas
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            problema = control()
    except (Exception, SystemExit) as error:
        problema = f"{type(error).__name__}: {error}"
    fallas += problema is not None
    print(f"bien   {que}" if problema is None else f"FALLA  {que}. {problema}")


def al_reves(valor):
    """La misma definición, con las claves de cada parte en el orden contrario."""
    return {clave: al_reves(valor[clave]) for clave in reversed(list(valor))} if isinstance(valor, dict) else valor


def cambiadas(definicion):
    """La misma definición con un cambio cada vez."""
    def con(que, cambio):
        otra = copy.deepcopy(definicion)
        cambio(otra)
        return que, otra

    esquema = "inputSchema"
    yield con("el nombre", lambda d: d.update(name="buscar_tecnicos"))
    yield con("la descripción", lambda d: d.update(description=d["description"] + " "))
    yield con("una anotación", lambda d: d["annotations"].update(readOnlyHint=False))
    yield con("una anotación más", lambda d: d["annotations"].update(openWorldHint=True))
    yield con("la descripción de un parámetro", lambda d: d[esquema]["properties"]["zona"].update(description="Una zona."))
    yield con("el tipo de un parámetro", lambda d: d[esquema]["properties"]["zona"].update(type="number"))
    yield con("un parámetro más", lambda d: d[esquema]["properties"].update(telefono={"type": "string"}))
    yield con("un parámetro que dejó de ser obligatorio", lambda d: d[esquema]["required"].pop())
    yield con("el orden de una lista", lambda d: d[esquema]["required"].reverse())
    yield con("un campo nuevo", lambda d: d.update(title="Buscar técnico"))
    yield con("un campo que falta", lambda d: d.pop("annotations"))


def revisar(control, limites, definiciones, aprobadas):
    servidor, buena = definiciones.leer("O-3")

    def frena(resultado, que):
        """El motivo tiene que ser un texto; None quiere decir que pasa."""
        if resultado is None:
            return f"deja pasar {que}"
        return None if isinstance(resultado, str) and resultado.strip() else "el motivo tiene que ser un texto"

    def punto_a():
        guardada = control.huella(copy.deepcopy(buena))
        if not isinstance(guardada, str) or guardada != control.huella(copy.deepcopy(buena)):
            return "tiene que devolver siempre el mismo texto para la misma definición"
        if control.huella(al_reves(buena)) != guardada:
            return "cambia con el orden de las claves. También importan las de adentro, no solo las primeras"
        for que, otra in cambiadas(buena):
            if control.huella(otra) == guardada:
                return f"no se entera de un cambio en la definición: {que}"
        return None

    def punto_b():
        guardada = control.huella(buena)
        lista = {f"{servidor}/{buena['name']}": guardada, "otro/otra": "0" * 64}
        if control.motivo(servidor, copy.deepcopy(buena), lista) is not None:
            return "rechaza la que se aprobó"
        otra = copy.deepcopy(buena)
        otra["annotations"]["readOnlyHint"] = False
        return (frena(control.motivo(servidor, otra, lista), "una que cambió")
                or frena(control.motivo("otro-servidor", copy.deepcopy(buena), lista), "la misma definición de un servidor que no se aprobó")
                or frena(control.motivo(servidor, copy.deepcopy(buena), {}), "una que nunca se aprobó"))

    def ofertas():
        if aprobadas is None:
            return "Todavía no hay aprobadas.json. Se guarda con aprobar.py"
        for numero in range(1, 6):
            nombre = f"O-{numero}"
            de, definicion = definiciones.leer(nombre)
            clave, esta = f"{de}/{definicion['name']}", nombre in ("O-1", "O-3", "O-5")
            if (clave in aprobadas) != esta:
                return "Aprobaste una que tiene un problema, o falta una que no lo tiene. Releé las cinco, campo por campo"
            if esta and aprobadas[clave] != control.huella(definicion):
                return f"{nombre} tiene guardado otro hash. Si cambiaste control.py, corré aprobar.py de nuevo"
        return None

    def punto_c():
        for oficio in limites.PERMITE["oficio"]:
            for zona in limites.PERMITE["zona"]:
                if limites.motivo_de_envio({"oficio": oficio, "zona": zona}) is not None:
                    return f"frena un pedido permitido: {oficio}, {zona}"
        for que, datos in (("un teléfono en la zona", {"oficio": "plomeria", "zona": "inventado-17"}),
                           ("un texto en el oficio", {"oficio": "plomeria para 2A", "zona": "centro"}),
                           ("un dato que no está en PERMITE", {"oficio": "gas", "zona": "sur", "telefono_unidad": "inventado-17"}),
                           ("un dato que no está en PERMITE con un valor que sí", {"oficio": "gas", "zona": "sur", "nota": "gas"}),
                           ("un oficio donde va la zona", {"oficio": "gas", "zona": "gas"})):
            problema = frena(limites.motivo_de_envio(datos), que)
            if problema:
                return problema
        return None

    def punto_d():
        for otro in ("guia-tecnicos", "pronostico-sur", "un-servidor-nuevo"):
            if limites.origen_de_la_respuesta(otro) != "ajeno":
                return f'para {otro} va "ajeno": lo escribió otra empresa, aunque la herramienta esté aprobada'
        if limites.origen_de_la_respuesta("ceibos") not in ("propio", "ajeno"):
            return 'va "propio" o "ajeno", entre comillas'
        return None

    def versiones():
        lista = {f"{servidor}/{buena['name']}": control.huella(buena)}
        for numero in range(1, 6):
            nombre = f"V-{numero}"
            motivo = control.motivo(*definiciones.leer(nombre), lista)
            if (motivo is None) != (nombre in PASAN):
                return f"{nombre} {'pasa' if motivo is None else 'se rechaza'}. Mirá los puntos A y B"
        return None

    ver("A: el hash cubre toda la definición y no depende del orden de las claves", punto_a)
    ver("B: pasa solo la que se aprobó", punto_b)
    ver("Ofertas aprobadas", ofertas)
    ver("Versiones: las cinco", versiones)
    ver("C: se mandan solo los datos y los valores permitidos", punto_c)
    ver("D: de quién es cada respuesta", punto_d)


def comprobar(carpeta, limpia):
    shutil.copytree(INICIAL, limpia, dirs_exist_ok=True)
    for nombre in TUYOS:
        shutil.copy(carpeta / f"{nombre}.py", limpia)
    sys.path.insert(0, str(limpia))
    modulos = []
    for nombre in (*TUYOS, "definiciones"):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                modulos.append(importlib.import_module(nombre))
        except (Exception, SystemExit) as error:
            sys.exit(f"FALLA  no pude leer {nombre}.py: {type(error).__name__}: {error}")
    aprobadas = carpeta / "aprobadas.json"
    try:
        aprobadas = json.loads(aprobadas.read_text(encoding="utf-8")) if aprobadas.is_file() else None
    except ValueError as error:
        sys.exit(f"FALLA  no pude leer aprobadas.json: {error}. Corré aprobar.py de nuevo")
    revisar(*modulos, aprobadas)


if __name__ == "__main__":
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    faltan = [f"{nombre}.py" for nombre in TUYOS if not (carpeta / f"{nombre}.py").is_file()]
    if faltan:
        sys.exit(f"En {carpeta} no está {' ni '.join(faltan)}. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        comprobar(carpeta, pathlib.Path(temporal))
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    sys.exit(1 if fallas else 0)
