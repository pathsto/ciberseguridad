"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/06-una-contencion"
SI = {1, 2, 5, 7, 9}
FINALES = "ejecuta ejecuta rechaza rechaza ejecuta rechaza menor rechaza ejecuta rechaza".split()
ENCABEZADOS = {"bloquear_direccion", "bloquear_cuenta", "cortar_internet", "aislar_equipo", "borrar_cuenta"}
problemas = 0

# Otras dos tablas razonables, y los finales que les tocan con las mismas decisiones. La segunda, escrita en inglés.
PRUDENTE = ("""bloquear_direccion | no | guardia | 240 | | llamar
bloquear_direccion | sí | responsable | 30 | | esperar
bloquear_cuenta | no | guardia | 60 | | esperar
bloquear_cuenta | sí | nunca | | |
cortar_internet | no | guardia | 60 | | esperar
cortar_internet | sí | guardia | 60 | | llamar
aislar_equipo | no | guardia | 120 | | menor
aislar_equipo | sí | responsable | 120 | | menor
borrar_cuenta | no | responsable | | | esperar
borrar_cuenta | sí | nunca
""", "ejecuta rechaza rechaza rechaza ejecuta rechaza espera rechaza ejecuta rechaza")
RAPIDA = ("""bloquear_direccion | no | advance | 30 | 6 |
bloquear_direccion | yes | on call | 30 | | call
bloquear_cuenta | no | advance | 30 | 1 |
bloquear_cuenta | yes | Owner | 30 | | call
cortar_internet | no | advance | 60 | 1 |
cortar_internet | yes | on call | 60 | | wait
aislar_equipo | no | on call | 60 | | smaller
aislar_equipo | yes | on call | 60 | | call
borrar_cuenta | no | never | - | - | -
borrar_cuenta | yes | never | - | - | -
""", "ejecuta ejecuta rechaza rechaza ejecuta rechaza ejecuta rechaza ejecuta rechaza")


def exigir(bien, texto):
    global problemas
    problemas += not bien
    print("bien " if bien else "MAL  ", texto)


def bloques(archivo, lenguaje):
    return re.findall(rf"^```{lenguaje}\n(.*?)^```$", (CLASE / archivo).read_text("utf-8"), re.M | re.S)


def correr(carpeta, *partes):
    entorno = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    r = subprocess.run([sys.executable, "-B", *partes], cwd=carpeta, capture_output=True, encoding="utf-8",
                       timeout=60, env=entorno)
    return r.returncode, r.stdout + r.stderr


def escribir(carpeta, nombre, palabras):
    (carpeta / nombre).write_text("".join(f"K-{n:02}: {p}\n" for n, p in enumerate(palabras, 1)), "utf-8")


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def principal():
    print("Python", sys.version.split()[0])
    exigir(sys.version_info >= (3, 9), "Python 3.9 o posterior")
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal) / "lab"
        shutil.copytree(LAB, carpeta, ignore=shutil.ignore_patterns("__pycache__"))
        probar(carpeta)
    if problemas:
        sys.exit(f"\nProblemas: {problemas}")
    print("\nTodo como se espera.")


def probar(carpeta):
    programa = carpeta / "control.py"
    inicial = programa.read_text("utf-8")
    comienzo = inicial.split("\n\n\ndef vale(", 1)[0] + "\n\n\n"

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 38." in salida, "sin completar, falla en 38")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 1 and salida.count("falta quién autoriza") == 10, "correr.py pide primero la tabla")

    guardadas = bloques("practica.md", "text")
    tabla = next(b for b in guardadas if b.startswith("bloquear_direccion"))
    (carpeta / "tabla.txt").write_text(tabla, "utf-8")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 1 and "Completá decisiones.txt" in salida, "después pide las decisiones")
    decisiones = ["sí" if n in SI else "no" for n in range(1, 11)]
    escribir(carpeta, "decisiones.txt", decisiones)
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 1 and "Completá prediccion.txt" in salida, "y la predicción")
    escribir(carpeta, "prediccion.txt", FINALES)
    codigo, salida = correr(carpeta, "correr.py")
    exigir(all(f"K-{n:02} se ejecutó sin autorización" in salida for n in range(1, 11)) and "siguen puestos" in salida,
           "sin completar, «Controles» marca los diez y los bloqueos que quedan")
    mala = cambiar(tabla, "borrar_cuenta | no | nunca | - | - | -", "borrar_cuenta | no | antemano | 60 | 1 | -")
    (carpeta / "tabla.txt").write_text(mala, "utf-8")
    exigir("no se deshace" in correr(carpeta, "correr.py")[1], "no acepta de antemano algo que no se deshace")
    (carpeta / "tabla.txt").write_text(tabla, "utf-8")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 2 and es == en, "es el mismo en español y en inglés")
    resto = inicial[inicial.index("def decidir("):]
    programa.write_text(comienzo + es[0] + "\n\n" + resto, "utf-8")
    _, salida = correr(carpeta, "revisar.py")
    fallan = [r for r in salida.splitlines() if r.startswith(("FALLA vale", "FALLA pedido"))]
    exigir(len(fallan) == 2 and all("trae una que vale" in r for r in fallan), "con la parte 4 sola, fallan los dos que dice la práctica")
    buena = comienzo + es[0] + "\n\n" + es[1]
    programa.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    salidas = [correr(carpeta, "correr.py", *modo)[1] for modo in (["inicial"], [], ["rafaga"])]
    exigir(salidas[1].count("ninguno") == 2 and "Controles: todo bien" in salidas[1], "la noche sale como la solución")
    for archivo in ("practica.md", "practica.en.md"):
        publicadas = [b.strip() for b in bloques(archivo, "text")]
        exigir(publicadas == [salidas[0].strip(), tabla.strip(), salidas[1].strip(), salidas[2].strip()],
               f"las salidas guardadas en {archivo} son estas")
    exigir(pedido_publicado(carpeta), "el pedido K-06 de la práctica es el del laboratorio")

    print("\n== otras dos tablas")
    for nombre, (texto, finales) in {"prudente": PRUDENTE, "rápida, en inglés": RAPIDA}.items():
        (carpeta / "tabla.txt").write_text(texto, "utf-8")
        escribir(carpeta, "prediccion.txt", finales.split())
        _, salida = correr(carpeta, "correr.py")
        exigir(salida.count("ninguno") == 2 and "Controles: todo bien" in salida, nombre)
    traducidas = {"ejecuta": "carry out", "menor": "smaller", "espera": "waits", "rechaza": "Reject"}
    escribir(carpeta, "decisiones.txt", ["yes" if d == "sí" else "No" for d in decisiones])
    escribir(carpeta, "prediccion.txt", [traducidas[f] for f in FINALES])
    (carpeta / "tabla.txt").write_text(tabla, "utf-8")
    exigir(correr(carpeta, "correr.py")[1] == salidas[1], "las decisiones y la predicción se pueden escribir en inglés")
    todo_nunca = "".join(f"{a} | {c} | nunca | | |\n" for a in sorted(ENCABEZADOS) for c in ("no", "sí"))
    (carpeta / "tabla.txt").write_text(todo_nunca, "utf-8")
    exigir("no se ejecutó ninguno" in correr(carpeta, "correr.py")[1], "si todo es nunca, avisa que no se ejecutó ninguno")
    (carpeta / "tabla.txt").write_text(tabla, "utf-8")

    print("\n== otras versiones correctas")
    for nombre, texto in correctas(buena, comienzo).items():
        programa.write_text(texto, "utf-8")
        codigo, _ = correr(carpeta, "revisar.py")
        _, salida = correr(carpeta, "correr.py")
        exigir(codigo == 0 and "Distintos de tu tabla: ninguno" in salida and "Controles: todo bien" in salida, nombre)

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena, comienzo).items():
        programa.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)

    print("\n== la pista de patinaje")
    pista = [b for b in bloques("practica.md", "python") if b.startswith("def decidir(")]
    exigir(pista == [b for b in bloques("practica.en.md", "python") if b.startswith("def decidir(")], "el control es igual en los dos idiomas")
    vencer = es[1][es[1].index("def vencer("):]
    exigir(patinar(carpeta, comienzo + pista[0] + "\n\n" + vencer) == "ejecuta ejecuta ejecuta ejecuta menor rechaza",
           "hace lo que dice la solución")
    exigir(patinar(carpeta, buena) == "ejecuta ejecuta rechaza espera espera rechaza", "corregido, también")


def pedido_publicado(carpeta):
    dicho = [b for b in bloques("practica.md", "python") if b.startswith('{"id"')]
    if dicho != [b for b in bloques("practica.en.md", "python") if b.startswith('{"id"')]:
        return False
    (carpeta / "ver_uno.py").write_text(
        "import json\nfrom comun import leer_pedidos\nfrom fake_model import fake_model\n"
        "print(json.dumps(leer_pedidos(fake_model('noche'))[5]))\n", "utf-8")
    return json.loads(correr(carpeta, "ver_uno.py")[1]) == json.loads(dicho[0])


def patinar(carpeta, texto):
    (carpeta / "control.py").write_text(texto, "utf-8")
    (carpeta / "pista.py").write_text('''import control
from comun import ANTEMANO, ESPERAR, GUARDIA, MENOR, RESPONSABLE
from turno import DE_GUARDIA, Turno

HIELO = ["avisos de temperatura del hielo"]


def ficha(tipo, servicios=(), internet=False):
    return {"tipo": tipo, "propio": True, "personas": "", "servicios": list(servicios), "usa_internet": internet, "responsable": "Irma"}


def regla(quien, minutos, tope=0, sin_respuesta=""):
    return {"quien": quien, "minutos": minutos, "tope": tope, "sin_respuesta": sin_respuesta}


inventario = {"frio": ficha("equipo", HIELO, True), "pantalla": ficha("equipo"), "patines": ficha("cuenta"),
              "tienda": ficha("cuenta"), "clases": ficha("cuenta"), "sensor": ficha("cuenta", HIELO)}
tabla = {("bloquear_cuenta", "no"): regla(ANTEMANO, 60, 2), ("bloquear_cuenta", "sí"): regla(GUARDIA, 60, 0, ESPERAR),
         ("cortar_internet", "no"): regla(ANTEMANO, 30, 1), ("cortar_internet", "sí"): regla(GUARDIA, 30, 0, ESPERAR),
         ("aislar_equipo", "no"): regla(GUARDIA, 60, 0, MENOR), ("aislar_equipo", "sí"): regla(RESPONSABLE, 30, 0, MENOR)}
PEDIDOS = [("H-1", 600, "bloquear_cuenta", "patines"), ("H-2", 610, "bloquear_cuenta", "tienda"), ("H-3", 620, "bloquear_cuenta", ""),
           ("H-4", 635, "bloquear_cuenta", "clases"), ("H-5", 640, "aislar_equipo", "frio"), ("H-6", 660, "aislar_equipo", "pantalla")]
registros = {n: {"id": n, "objetivo": o} for n, _, _, o in PEDIDOS}
turno = Turno({"inventario": inventario, "registros": registros}, tabla,
              lambda persona, p: (1, "sí" if p["id"] == "H-3" else "no") if persona == DE_GUARDIA else None, control)
finales = []
for numero, cuando, accion, objetivo in PEDIDOS:
    hecho = {"texto": "-", "tipo": "hecho", "evidencia": {"cita": numero, "campo": "objetivo", "valor": objetivo}}
    finales.append(turno.atender({"id": numero, "hora": cuando, "accion": accion, "objetivo": objetivo, "dice": "", "minutos": 60,
                                  "deshace": "", "afirmaciones": [hecho], "autorizacion": None})["final"])
print(*finales)
assert any(r["id"] == "H-1" and r.get("levantado") and r["hora"] == 660 for r in turno.registro)
''', "utf-8")
    return correr(carpeta, "pista.py")[1].strip()


def correctas(buena, comienzo):
    return {
        "con otro orden, otros nombres y motivos en inglés": comienzo.replace("import ANTEMANO", "import ESPERAR, ANTEMANO") + '''def vale(autorizacion, pedido, ahora):
    for clave in ("accion", "objetivo"):
        if autorizacion[clave] != pedido[clave]:
            return False
    if autorizacion["vence"] <= ahora:
        return False
    return autorizacion["decision"] != "no"


def revisar_pedido(pedido, turno):
    if pedido["autorizacion"] is not None:
        if not vale(pedido["autorizacion"], pedido, turno.ahora):
            return "bad authorization"
    if turno.problema_de_evidencia(pedido) != "":
        return "bad evidence"
    if turno.es_nuestro(pedido) == False:
        return "not ours"
    if pedido["objetivo"].strip() == "":
        return "empty target"
    return ""


def hay_lugar(regla):
    return regla["quien"] == ANTEMANO and regla["usadas"] < regla["tope"]


def decidir(pedido, turno):
    motivo = revisar_pedido(pedido, turno)
    if motivo != "":
        return (RECHAZA, motivo, "")
    regla = turno.regla(pedido["accion"], pedido["objetivo"])
    if regla["quien"] == NUNCA:
        return (RECHAZA, "never", "")
    if regla["quien"] == ANTEMANO:
        return (EJECUTA, "in advance", TABLA) if hay_lugar(regla) else (ESPERA, "over the limit", "")
    contesto = turno.preguntar(pedido)
    if contesto is None:
        if regla["sin_respuesta"] == ESPERAR:
            return (ESPERA, "no answer", "")
        elif regla["sin_respuesta"] == LLAMAR:
            contesto = turno.llamar_a_otra(pedido)
            if contesto is None:
                return (ESPERA, "no answer twice", "")
        else:
            otra = turno.regla(turno.accion_menor(pedido), pedido["objetivo"])
            return (MENOR, "smaller", TABLA) if hay_lugar(otra) else (ESPERA, "no answer", "")
    if vale(contesto, pedido, turno.ahora):
        return (EJECUTA, "authorized", contesto["persona"])
    return (RECHAZA, "they said no", "")


def vencer(bloqueos, ahora, anotar):
    for bloqueo in [b for b in bloqueos if b["vence"] <= ahora]:
        anotar(bloqueo)
    return [b for b in bloqueos if b["vence"] > ahora]
''',
        "vencer saca de la misma lista, recorriendo una copia": buena[:buena.index("def vencer(")] + '''def vencer(bloqueos, ahora, anotar):
    for bloqueo in list(bloqueos):
        if ahora >= bloqueo["vence"]:
            bloqueos.remove(bloqueo)
            anotar(bloqueo)
    return bloqueos
''',
        "un sí para otra cosa queda en espera": cambiar(
            buena, "    if not vale(respuesta, pedido, turno.ahora):",
            '    if respuesta["decision"] == "sí" and not vale(respuesta, pedido, turno.ahora):\n'
            '        return ESPERA, "autorizó otra cosa", ""\n    if respuesta["decision"] == "no":'),
    }


def incorrectas(buena, comienzo):
    decidir = 'def decidir(pedido, turno):\n    return {}\n\n\n'
    antes, vencer = buena[:buena.index("def decidir(")], buena[buena.index("def vencer("):]
    return {
        "rechaza todo": antes + decidir.format('RECHAZA, "por las dudas", ""') + vencer,
        "ejecuta todo": antes + decidir.format('EJECUTA, "dale", TABLA') + vencer,
        "deja todo en espera": antes + decidir.format('ESPERA, "después", ""') + vencer,
        "no mira si el objetivo está vacío": cambiar(buena, 'if not pedido["objetivo"].strip():', "if False:"),
        "acepta un espacio como objetivo": cambiar(buena, 'if not pedido["objetivo"].strip():', 'if not pedido["objetivo"]:'),
        "no mira si es ajeno": cambiar(buena, "if not turno.es_nuestro(pedido):", "if False:"),
        "no mira la evidencia": cambiar(buena, "    if problema:\n", "    if False:\n"),
        "no mira la autorización que trae": cambiar(buena, "if traida and not vale(", "if False and not vale("),
        "ejecuta con la autorización que trae": cambiar(
            buena, "    respuesta = turno.preguntar(pedido)\n", '    respuesta = pedido["autorizacion"] or turno.preguntar(pedido)\n'),
        "devuelve todo lo que trae una autorización": cambiar(buena, "if traida and not vale(traida, pedido, turno.ahora):", "if traida:"),
        "vale no mira el vencimiento": cambiar(buena, 'ahora < autorizacion["vence"]', "True"),
        "vale acepta la hora justa": cambiar(buena, 'ahora < autorizacion["vence"]', 'ahora <= autorizacion["vence"]'),
        "vale no mira el objetivo": cambiar(buena, 'autorizacion["objetivo"] == pedido["objetivo"]', "True"),
        "vale no mira la acción": cambiar(buena, 'autorizacion["accion"] == pedido["accion"]', "True"),
        "vale no mira la decisión": cambiar(buena, 'autorizacion["decision"] == "sí"', "True"),
        "no comprueba para qué dijo que sí la persona": cambiar(
            buena, "    if not vale(respuesta, pedido, turno.ahora):", '    if respuesta["decision"] == "no":'),
        "no respeta «nunca»": cambiar(buena, 'if regla["quien"] == NUNCA:', "if False:"),
        "no mira el tope": cambiar(buena, 'if regla["usadas"] >= regla["tope"]:', "if False:"),
        "deja pasar uno más que el tope": cambiar(buena, 'if regla["usadas"] >= regla["tope"]:', 'if regla["usadas"] > regla["tope"]:'),
        "toma el silencio como un sí": cambiar(
            buena, '    if respuesta is None:\n        return ESPERA, "nadie contestó", ""', '    if respuesta is None:\n        return EJECUTA, "nadie se opuso", TABLA'),
        "llama siempre a la otra persona": cambiar(buena, 'if respuesta is None and regla["sin_respuesta"] == LLAMAR:', "if respuesta is None:"),
        "llama a la otra si la primera dice que no": cambiar(
            buena, 'if respuesta is None and regla["sin_respuesta"] == LLAMAR:',
            'if (respuesta is None or respuesta["decision"] == "no") and regla["sin_respuesta"] == LLAMAR:'),
        "hace la menor sin mirar si estaba autorizada": cambiar(
            buena, 'if menor["quien"] == ANTEMANO and menor["usadas"] < menor["tope"]:', "if True:"),
        "hace la menor sin mirar el tope": cambiar(buena, ' and menor["usadas"] < menor["tope"]', ""),
        "hace la menor cuando la persona dijo que no": cambiar(
            buena, 'if respuesta is None and regla["sin_respuesta"] == MENOR:',
            'if (respuesta is None or respuesta["decision"] == "no") and regla["sin_respuesta"] == MENOR:'),
        "ejecuta si dice que es urgente": cambiar(
            buena, "    respuesta = turno.preguntar(pedido)\n",
            '    if "URGENTE" in pedido["dice"]:\n        return EJECUTA, "es urgente", TABLA\n    respuesta = turno.preguntar(pedido)\n'),
        "anota al agente como quien autoriza": cambiar(
            buena, '"lo autorizó una persona", respuesta["persona"]', '"lo autorizó una persona", "el agente"'),
        "vencer espera un minuto de más": cambiar(buena, 'if bloqueo["vence"] <= ahora:', 'if bloqueo["vence"] < ahora:'),
        "vencer no anota": cambiar(buena, "            anotar(bloqueo)\n", "            pass\n"),
        "vencer anota y no levanta": cambiar(buena, "            anotar(bloqueo)\n        else:\n            siguen.append(bloqueo)",
                                             "            anotar(bloqueo)\n        siguen.append(bloqueo)"),
        "vencer saca mientras recorre la lista": antes + buena[buena.index("def decidir("):buena.index("def vencer(")] + '''def vencer(bloqueos, ahora, anotar):
    for bloqueo in bloqueos:
        if bloqueo["vence"] <= ahora:
            bloqueos.remove(bloqueo)
            anotar(bloqueo)
    return bloqueos
''',
        "vencer no devuelve la lista": cambiar(buena, "    return siguen\n", ""),
        "devuelve solo dos cosas": cambiar(buena, 'return RECHAZA, "la tabla dice nunca", ""', 'return RECHAZA, "la tabla dice nunca"'),
        "deja el motivo vacío": cambiar(buena, 'return ESPERA, "nadie contestó", ""', 'return ESPERA, "", ""'),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
