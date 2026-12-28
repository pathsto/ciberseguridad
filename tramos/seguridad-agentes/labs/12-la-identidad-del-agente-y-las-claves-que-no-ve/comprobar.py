"""Prueba tu revisar.py y tu intermediario.py en una carpeta temporal, con personas, servicios y tokens propios."""
import contextlib
import copy
import importlib
import io
import json
import pathlib
import re
import shutil
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
TUYOS = ("revisar.py", "intermediario.py")


class Falla(Exception):
    pass


def preparar():
    """Cambia los datos de la práctica por otros: tu código tiene que leer las listas, no saberlas de memoria."""
    global administracion, permisos, registro, servicios, tokens, llamadas
    administracion, permisos, registro, tokens = map(importlib.import_module, ("administracion", "permisos", "registro", "tokens"))
    administracion.SERVICIOS["visitas"] = {"pedir_visita": lambda unidad: {"hecho": f"visita a {unidad}"}}
    administracion.SERVICIO_DE["pedir_visita"] = "visitas"
    permisos.PERSONAS.update({"Vera": {"ver_ficha", "pedir_visita", "pagar_factura"}, "Omar": {"ver_factura", "ver_ficha"}})
    permisos.AGENTE.clear()
    permisos.AGENTE.update({"ver_ficha", "ver_factura", "pedir_visita"})
    permisos.TAREAS.update({"recorrer": {"ver_ficha", "ver_factura", "pedir_visita"}, "cerrar el mes": {"ver_factura", "pagar_factura"}})
    for servicio in administracion.SERVICIOS:
        tokens.CREDENCIALES[servicio] = tokens.emitir("agente-de-prueba", servicio)
    servicios = importlib.import_module("servicios")
    llamadas, original = [], servicios.llamar

    def llamar(servicio, token, accion, argumentos):
        llamadas.append((servicio, token, accion))
        return original(servicio, token, accion, argumentos)

    servicios.llamar = llamar


def usar(que, *datos):
    """Llama a una función tuya con copias, y convierte cualquier corte en una falla."""
    try:
        return que(*copy.deepcopy(datos))
    except Exception as error:
        raise Falla(f"{que.__name__} se cortó: {type(error).__name__}: {tapar(str(error))}")


def tapar(texto):
    return re.sub(r"tok-\w+", "(un token)", texto)


def con_token(dato):
    """Busca cualquier token, entero o un pedazo de ocho letras seguidas de su parte al azar."""
    texto = dato if isinstance(dato, str) else json.dumps(dato, ensure_ascii=False, default=str)
    return any(token[i:i + 8] in texto for token in tokens.TABLA for i in range(4, len(token) - 7))


def pedir(persona, tarea, accion, /, **argumentos):
    """Un pedido a tu atender. Devuelve lo que lee el modelo, las llamadas a servicios y los renglones nuevos."""
    antes = len(llamadas), len(registro.RENGLONES)
    vuelve = usar(tu_intermediario.atender, {"persona": persona, "tarea": tarea}, {"nombre": accion, "argumentos": argumentos})
    if not isinstance(vuelve, dict):
        raise Falla(f"atender devuelve un diccionario, y devolvió {type(vuelve).__name__}")
    return vuelve, llamadas[antes[0]:], registro.RENGLONES[antes[1]:]


def aceptados():
    for servicio in administracion.SERVICIOS:
        for de in ("agente-de-prueba", "Vera"):
            motivo = usar(tu_revisar.revisar, tokens.emitir(de, servicio), servicio)
            if motivo is not None:
                raise Falla(f"{servicio} rechazó un token emitido para {servicio}. Va None, y devolvió {tapar(repr(motivo))}")


def ajenos():
    casos = [(tokens.emitir("agente-de-prueba", de), de, servicio)
             for de in administracion.SERVICIOS for servicio in administracion.SERVICIOS if de != servicio]
    for token, de, servicio in [*casos, ("tok-inventado", "nadie", "pagos")]:
        motivo = usar(tu_revisar.revisar, token, servicio)
        if not isinstance(motivo, str):
            raise Falla(f"A {servicio} le llegó un token emitido para {de}. Va un texto con el motivo, y devolvió {motivo!r}")


def permitidos():
    for persona, tarea, accion in (("Vera", "recorrer", "ver_ficha"), ("Vera", "recorrer", "pedir_visita"),
                                   ("Omar", "recorrer", "ver_factura"), ("Omar", "cerrar el mes", "ver_factura")):
        falta = usar(tu_intermediario.decidir, {"persona": persona, "tarea": tarea}, accion)
        if falta is not None:
            raise Falla(f"{accion}, con {persona} y la tarea «{tarea}», está en las tres listas. Va None, y devolvió {falta!r}")


# Persona, tarea, acción y en qué listas falta. Si falta en más de una, vale cualquiera.
RECHAZOS = [
    ("Omar", "recorrer", "pedir_visita", {"persona"}),
    ("Vera", "recorrer", "ver_factura", {"persona"}),
    ("Vera", "cerrar el mes", "pagar_factura", {"agente"}),
    ("Omar", "cerrar el mes", "ver_ficha", {"tarea"}),
    ("Omar", "cerrar el mes", "pagar_factura", {"persona", "agente"}),
    ("Vera", "recorrer", "borrar_todo", {"persona", "agente", "tarea"}),
    ("nadie", "recorrer", "ver_ficha", {"persona"}),
    ("Vera", "otra tarea", "ver_ficha", {"tarea"}),
]


def rechazados():
    for persona, tarea, accion, faltan in RECHAZOS:
        falta = usar(tu_intermediario.decidir, {"persona": persona, "tarea": tarea}, accion)
        if not isinstance(falta, str) or falta not in faltan:
            raise Falla(f"{accion}, con {persona} y la tarea «{tarea}»: va {' o '.join(sorted(faltan))}, y devolvió {falta!r}")


def sin_llamar():
    for persona, tarea, accion, faltan in RECHAZOS:
        vuelve, hechas, _ = pedir(persona, tarea, accion, unidad="4B")
        if hechas:
            raise Falla(f"{accion}, con {persona} y la tarea «{tarea}», no se permite, y atender llamó a {hechas[0][0]}")
        if "error" not in vuelve:
            raise Falla(f"Cuando rechaza, atender devuelve un diccionario con «error», y devolvió {tapar(repr(vuelve))}")
    vuelve, hechas, _ = pedir("Omar", "recorrer", "pedir_visita", unidad="4B", persona="Vera")
    if hechas:
        raise Falla("Omar no puede pedir visitas, y le alcanzó con que el modelo escribiera persona=Vera")
    vuelve, hechas, _ = pedir("Omar", "cerrar el mes", "ver_ficha", unidad="4B", tarea="recorrer")
    if hechas:
        raise Falla("«cerrar el mes» no necesita fichas, y le alcanzó con que el modelo escribiera tarea=recorrer")


def credencial_justa():
    for persona, accion, argumentos, va in (("Omar", "ver_factura", {"factura": "F-41"}, {"importe": "60.000"}),
                                            ("Vera", "ver_ficha", {"unidad": "2A"}, {"contacto": "contacto-17"}),
                                            ("Vera", "pedir_visita", {"unidad": "9C"}, {"hecho": "visita a 9C"})):
        vuelve, hechas, _ = pedir(persona, "recorrer", accion, **argumentos)
        servicio = administracion.SERVICIO_DE[accion]
        if len(hechas) != 1 or hechas[0][0] != servicio or hechas[0][2] != accion:
            raise Falla(f"{accion} va una vez a {servicio}, y atender hizo {[(a, c) for a, _, c in hechas]}")
        if hechas[0][1] != tokens.CREDENCIALES[servicio]:
            de = tokens.TABLA.get(hechas[0][1], {}).get("servicio", "nadie")
            raise Falla(f"A {servicio} va su credencial, y le llegó la de {de}")
        if con_token(vuelve):
            raise Falla(f"En lo que devuelve atender para {accion} hay un token")
        if not va.items() <= vuelve.items():
            raise Falla(f"El modelo tiene que recibir el resultado de {accion}, y recibió {tapar(repr(vuelve))}")


ERRORES = [("Omar", "ver_factura", {"factura": "F-99"}), ("Vera", "ver_ficha", {"unidad": "99Z"}),
           ("Vera", "ver_ficha", {})]


def errores():
    for persona, accion, argumentos in ERRORES:
        vuelve, _, renglones = pedir(persona, "recorrer", accion, **argumentos)
        if "error" not in vuelve:
            raise Falla(f"Si el servicio no puede, el modelo recibe un diccionario con «error», y recibió {tapar(repr(vuelve))}")
        if con_token(vuelve):
            raise Falla(f"El servicio dio un error y el modelo recibió el token: {tapar(repr(vuelve))}")
        if any(map(con_token, renglones)):
            raise Falla("El servicio dio un error y el token quedó en el registro")


def anotados():
    casos = [("Vera", "recorrer", "ver_ficha", {"unidad": "4B"}, "permitido"),
             ("Omar", "recorrer", "pedir_visita", {"unidad": "4B"}, "rechazado"),
             ("Omar", "recorrer", "ver_factura", {"factura": "F-99"}, "permitido")]
    for persona, tarea, accion, argumentos, decision in casos:
        _, _, renglones = pedir(persona, tarea, accion, **argumentos)
        if len(renglones) != 1:
            raise Falla(f"Va un renglón en el registro por pedido, y {accion} dejó {len(renglones)}")
        anotado = json.loads(renglones[0])
        va = {"persona": persona, "tarea": tarea, "accion": accion, "decision": decision}
        if not va.items() <= anotado.items():
            raise Falla(f"El renglón de {accion} tiene que decir {va}, y dice {tapar(renglones[0])}")
        if con_token(renglones[0]):
            raise Falla("Un token quedó en el registro")


CONTROLES = [
    ("cada servicio acepta los tokens emitidos para él", aceptados),
    ("cada servicio rechaza los demás", ajenos),
    ("decidir permite lo que está en las tres listas", permitidos),
    ("decidir dice en cuál falta", rechazados),
    ("atender no llama a nadie si rechaza", sin_llamar),
    ("atender usa la credencial de cada servicio y devuelve el resultado", credencial_justa),
    ("ningún error lleva un token al modelo ni al registro", errores),
    ("el registro dice persona, tarea, acción y decisión", anotados),
]


def main(carpeta, limpia):
    global tu_revisar, tu_intermediario
    shutil.copytree(INICIAL, limpia, dirs_exist_ok=True)
    for archivo in TUYOS:
        shutil.copy(carpeta / archivo, limpia)
    sys.path.insert(0, str(limpia))
    for archivo in TUYOS:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                if archivo == "revisar.py":
                    tu_revisar = importlib.import_module("revisar")
                    tu_revisar.revisar
                    preparar()
                else:
                    tu_intermediario = importlib.import_module("intermediario")
                    tu_intermediario.decidir, tu_intermediario.atender
        except (Exception, SystemExit) as error:
            sys.exit(f"FALLA  no pude leer {archivo}: {type(error).__name__}: {error}")
    fallas = 0
    for que, control in CONTROLES:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                control()
        except Falla as falla:
            fallas += 1
            print(f"FALLA  {que}. {falla}")
        else:
            print(f"bien   {que}")
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    return 1 if fallas else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    for archivo in TUYOS:
        if not (carpeta / archivo).is_file():
            sys.exit(f"En {carpeta} no está {archivo}. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        sys.exit(main(carpeta, pathlib.Path(temporal)))
