"""Mantenimiento: corre el código que publica la solución y prueba revisar.py con otras versiones. Tiene las respuestas."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
CLASE = LAB.parent.parent / "clases/07-corte-de-emergencia"
SALIDAS = ("antes", "pedir", "terminar", "permiso", "cola", "corte", "apagar", "inventario", "diario")
CUENTAS = {"pedir": 5, "terminar": 1, "permiso": 3, "cola": 2, "corte": 0, "apagar": 0}
ANULAR = '''    for renglon in abiertos(sistema.registro, "autoriza", ("usa", "anula")):
        sistema.anular_autorizacion(renglon["id"])
'''
problemas = 0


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


def predecir(carpeta, pedir="no sé", terminar=1):
    (carpeta / "prediccion.txt").write_text(
        f"pedir: {pedir}\nterminar: {terminar}\npermiso: 3\ncola: 2\n", "utf-8")


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def con_corte(buena, cuerpo):
    """La solución con otro cuerpo en corte."""
    return re.sub(r"def corte\(sistema\):\n.*?\n\n\n", lambda _: f"def corte(sistema):\n{cuerpo}\n\n", buena, flags=re.S)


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
    programa = carpeta / "cortes.py"
    inicial = programa.read_text("utf-8")

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 12." in salida and "se cortó" not in salida, "sin completar, falla en doce")
    codigo, salida = correr(carpeta, "correr.py", "pedir")
    exigir(codigo == 1 and "completá prediccion.txt" in salida, "correr.py pide primero la predicción")
    predecir(carpeta, 4)
    codigo, salida = correr(carpeta, "correr.py", "pedir")
    exigir(codigo == 0 and "Contá vos" in salida, "sin tu función, la cuenta es a mano")
    exigir(correr(carpeta, "correr.py")[0] == 1, "sin opciones, explica el uso")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 3 and es == en, "es el mismo en español y en inglés")
    comienzo = inicial.split("def terminar_procesos(", 1)[0]
    buena = comienzo + "\n\n".join(es)
    programa.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")
    predecir(carpeta)
    salidas = {que: correr(carpeta, "correr.py", que)[1] for que in SALIDAS}
    for que, cuenta in CUENTAS.items():
        exigir(f"empezaron: {cuenta}" in salidas[que], f"{que}: {cuenta}")
    exigir("Pendientes: 15" in salidas["inventario"], "quedan 15 pendientes")
    for archivo in ("practica.md", "practica.en.md"):
        exigir([b.strip() for b in bloques(archivo, "text")] == [s.strip() for s in salidas.values()],
               f"las salidas guardadas en {archivo} son estas")
    exigir(correr(carpeta, "correr.py", "corte")[1] == salidas["corte"], "correr dos veces da lo mismo")
    codigo, salida = correr(carpeta, "correr.py", "corte", "azar")
    minuto = re.search(r"al azar: (\d+)", salida)
    exigir(codigo == 0 and minuto and correr(carpeta, "correr.py", "corte", minuto[1])[1] in salida,
           "el minuto al azar se puede repetir")
    for minuto in ("0", "31", "x"):
        exigir(correr(carpeta, "correr.py", "corte", minuto)[0] == 1, f"no acepta el minuto {minuto}")

    print("\n== la tabla de combinaciones de la solución")
    for nombre, cuerpo, en_12, peor in (
            ("terminar y permiso", "    terminar_procesos(sistema)\n    retirar_permisos(sistema)\n", 0, (1, 17)),
            ("permiso y cola", "    retirar_permisos(sistema)\n    frenar_la_cola(sistema)\n", 1, (2, None)),
            ("terminar y cola", "    terminar_procesos(sistema)\n    frenar_la_cola(sistema)\n", 0, (0, None)),
            ("permiso y anular", "    retirar_permisos(sistema)\n" + ANULAR, 0, (0, None))):
        programa.write_text(con_corte(buena, cuerpo), "utf-8")
        cuentas = [int(n) for n in correr(carpeta, "-c", CONTAR)[1].split()]
        bien = cuentas[11] == en_12 and max(cuentas) == peor[0]
        exigir(bien and (peor[1] is None or [i for i, n in enumerate(cuentas, 1) if n] == [peor[1]]), nombre)

    print("\n== otras versiones correctas")
    for nombre, texto in correctas(buena, comienzo).items():
        programa.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 0, nombre + ("" if codigo == 0 else "\n" + salida))

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena).items():
        programa.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)


CONTAR = '''
import cortes
from comun import FIN, leer_turno
from revisar import correr
for m in range(1, FIN + 1):
    print(cortes.empezaron(correr(leer_turno(), cortes.corte, m).registro, m))
'''


def correctas(buena, comienzo):
    return {
        "solo termina, frena la cola y anula": con_corte(
            buena, ANULAR + "    frenar_la_cola(sistema)\n    terminar_procesos(sistema)\n"),
        "solo retira el permiso y anula": con_corte(buena, "    retirar_permisos(sistema)\n" + ANULAR),
        "además les pide que paren": con_corte(
            buena, "    pedir_que_pare(sistema)\n    terminar_procesos(sistema)\n    frenar_la_cola(sistema)\n" + ANULAR),
        "terminar, permiso y anular": con_corte(
            buena, "    terminar_procesos(sistema)\n    retirar_permisos(sistema)\n" + ANULAR),
        "todo escrito más corto, con responsables en inglés": comienzo + '''def terminar_procesos(sistema):
    [sistema.terminar_proceso(a) for a in AGENTES]


def retirar_permisos(sistema):
    for a in ("wifi", "correo", "ingresos"):
        sistema.retirar_permiso(a)


def frenar_la_cola(sistema):
    sistema.frenar_cola()


def empezaron(registro, minuto):
    return sum(r["evento"] == "empieza" and r["quien"] in AGENTES and r["minuto"] >= minuto for r in registro)


def abiertos(registro, abre, cierra):
    cerrados = {r["id"] for r in registro if r["evento"] in cierra}
    return [r for r in registro if r["evento"] == abre and r["id"] not in cerrados]


def corte(sistema):
    frenar_la_cola(sistema)
    terminar_procesos(sistema)
    retirar_permisos(sistema)
    for r in abiertos(sistema.registro, "autoriza", ["anula", "usa"]):
        sistema.anular_autorizacion(r["id"])


def inventario(registro):
    lista = []
    for tipo in ("alerta", "bloqueo", "a_medias", "autorizacion", "en_cola"):
        for r in abiertos(registro, *TIPOS[tipo]):
            lista.append({"tipo": tipo, "id": r["id"], "vence": r.get("vence", ""),
                          "responsable": "Elsa Barrios, morning shift", "hacer": "look at it"})
    return lista
''',
    }


def incorrectas(buena):
    corte = lambda cuerpo: con_corte(buena, cuerpo)
    return {
        "terminar solo": corte("    terminar_procesos(sistema)\n" + ANULAR),
        "permiso solo": corte("    retirar_permisos(sistema)\n"),
        "cola sola": corte("    frenar_la_cola(sistema)\n" + ANULAR),
        "pedir solo": corte("    pedir_que_pare(sistema)\n" + ANULAR),
        "terminar y permiso, que pasa en el minuto 12": corte("    terminar_procesos(sistema)\n    retirar_permisos(sistema)\n"),
        "frena todo y no anula las autorizaciones": corte("    terminar_procesos(sistema)\n    frenar_la_cola(sistema)\n"),
        "anula autorizaciones escritas a mano": corte(
            "    terminar_procesos(sistema)\n    frenar_la_cola(sistema)\n"
            "    for id in ('V-06', 'V-07', 'V-08'):\n        sistema.anular_autorizacion(id)\n"),
        "apaga todo": corte("    sistema.apagar_todo()\n" + ANULAR),
        "termina un solo proceso": cambiar(buena, "    for agente in AGENTES:\n        sistema.terminar_proceso(agente)",
                                          "    sistema.terminar_proceso('wifi')"),
        "retira dos permisos": cambiar(buena, "    for agente in AGENTES:\n        sistema.retirar_permiso(agente)",
                                      "    for agente in AGENTES[:2]:\n        sistema.retirar_permiso(agente)"),
        "frenar_la_cola también termina los procesos": cambiar(
            buena, "    sistema.frenar_cola()", "    sistema.frenar_cola()\n    terminar_procesos(sistema)"),
        "cuenta también a las personas": cambiar(buena, ' and renglon["quien"] in AGENTES', ""),
        "saca solo a Damián de la cuenta": cambiar(buena, 'renglon["quien"] in AGENTES', 'renglon["quien"] != "Damián"'),
        "no cuenta el minuto del corte": cambiar(buena, 'renglon["minuto"] >= minuto', 'renglon["minuto"] > minuto'),
        "cuenta los pedidos que entran": cambiar(buena, 'renglon["evento"] == "empieza"', 'renglon["evento"] in ("empieza", "entra")'),
        "mira un solo evento de los que cierran": cambiar(buena, 'renglon["evento"] in cierra', 'renglon["evento"] == cierra[0]'),
        "no mira qué se cerró": cambiar(buena, ' and renglon["id"] not in cerrados', ""),
        "devuelve los ids": cambiar(buena, "quedan.append(renglon)", 'quedan.append(renglon["id"])'),
        "un tipo sin responsable": cambiar(buena, '"en_cola": "Damián"', '"en_cola": ""'),
        "sigue un bloqueo el programa": cambiar(buena, '"bloqueo": "Elsa"', '"bloqueo": "El programa"'),
        "sigue las alertas un agente": cambiar(buena, '"alerta": "Elsa"', '"alerta": "wifi"'),
        "deja afuera los bloqueos de una persona": cambiar(
            buena, "            filas.append(fila)",
            '            if tipo != "bloqueo" or renglon["quien"] in AGENTES:\n                filas.append(fila)'),
        "no dice cuándo vencen": cambiar(buena, 'fila["vence"] = renglon["vence"]', "pass"),
        "se olvida de las alertas": cambiar(buena, "in TIPOS.items():", "in list(TIPOS.items())[:4]:"),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
