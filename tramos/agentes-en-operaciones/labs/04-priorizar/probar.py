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
CLASE = LAB.parent.parent / "clases/04-priorizar"
DESTINOS = "arriba abajo queda abajo persona arriba queda arriba queda arriba abajo espera persona queda queda queda " \
           "espera abajo abajo persona".split()
INGLES = {"arriba": "up", "espera": "Waiting", "abajo": "down", "persona": "person", "queda": "stays"}
ESCONDIDA = "N-23"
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
                       timeout=120, env=entorno)
    return r.returncode, r.stdout + r.stderr


def predecir(carpeta, destinos):
    (carpeta / "prediccion.txt").write_text("".join(f"C-{n:02}: {d}\n" for n, d in enumerate(destinos, 1)), "utf-8")


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        raise SystemExit(f"No encuentro una sola vez: {viejo!r}")
    return texto.replace(viejo, nuevo)


def lista(salida, titulo):
    """Los ids de una de las listas que muestra correr.py."""
    parte = salida.split(f"\n{titulo}", 1)[1].split("\n\n", 1)[0]
    return re.findall(r"^  (N-\d\d)  puntaje", parte, re.M)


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
    reglas = carpeta / "reglas.py"
    inicial = reglas.read_text("utf-8")

    print("\n== como se entrega")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 1 and "Para revisar: 21." in salida, "sin completar, revisar.py marca veintiuno")
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 1 and "completá prediccion.txt" in salida, "correr.py pide primero la predicción")
    exigir("Falta escribir ninguna" in correr(carpeta, "sorteo.py", "300", "6", "30")[1], "sorteo.py avisa qué falta")
    guardadas = {a: [b.strip() for b in bloques(a, "text")] for a in ("practica.md", "practica.en.md")}

    def comparar(salida, nombre):
        for archivo, textos in guardadas.items():
            exigir(salida.strip() in textos, f"{nombre}: la salida guardada en {archivo} es esta")

    codigo, salida = correr(carpeta, "correr.py", "inicial")
    exigir(codigo == 0 and "(57)" in salida and "N-20, N-60, N-58" in salida, "el programa inicial pierde tres")
    comparar(salida, "inicial")

    print("\n== el código de la solución, en los dos idiomas")
    es, en = bloques("solucion-practica.md", "python"), bloques("solucion-practica.en.md", "python")
    exigir(len(es) == 1 and es == en, "es el mismo en español y en inglés")
    buena = inicial.split("def decidir_subir(", 1)[0] + es[0]
    reglas.write_text(buena, "utf-8")
    codigo, salida = correr(carpeta, "revisar.py")
    exigir(codigo == 0 and "Todo bien." in salida and "FALLA" not in salida, "revisar.py la acepta")

    predecir(carpeta, DESTINOS)
    codigo, salida = correr(carpeta, "correr.py")
    exigir(codigo == 0 and "Distintas de lo previsto: 0" in salida, "los veinte destinos de la solución")
    exigir("Cuenta: 55 en la cola + 5 bajadas + 0 cerradas = 60" in salida and "Tu control: sin problemas" in salida,
           "siguen siendo sesenta")
    exigir(ESCONDIDA in lista(salida, "Bajadas"), f"{ESCONDIDA} está en la lista de bajadas")
    comparar(salida, "correr.py")
    predecir(carpeta, [INGLES[d] for d in DESTINOS])
    exigir(correr(carpeta, "correr.py")[1] == salida, "la predicción se puede escribir en inglés")
    predecir(carpeta, ["abajo", *DESTINOS[1:]])
    exigir("<- previste abajo" in correr(carpeta, "correr.py")[1], "muestra lo que se previó distinto")
    predecir(carpeta, DESTINOS)
    for numeros in ("300 6 30 60 100 150", "300 3 30 60 100 120", "300 6 90 110 120"):
        comparar(correr(carpeta, "sorteo.py", *numeros.split())[1], f"sorteo.py {numeros}")
    exigir("203.0.113.80" in correr(carpeta, "ver.py", "n-23")[1], "ver.py muestra lo que el agente no contó")
    probar_cierres(carpeta)

    print("\n== otras versiones correctas")
    for nombre, texto in correctas(buena).items():
        reglas.write_text(texto, "utf-8")
        exigir(correr(carpeta, "revisar.py")[0] == 0, nombre)
        exigir("Distintas de lo previsto: 0" in correr(carpeta, "correr.py")[1], nombre + ", con los veinte")

    print("\n== versiones con un error")
    for nombre, texto in incorrectas(buena).items():
        reglas.write_text(texto, "utf-8")
        codigo, salida = correr(carpeta, "revisar.py")
        exigir(codigo == 1 and ("FALLA" in salida or "no se puede cargar" in salida), nombre)
    reglas.write_text(buena, "utf-8")
    probar_karting(carpeta)


def probar_cierres(carpeta):
    archivo = carpeta / "cierres.json"

    def con(texto):
        archivo.write_text(texto, "utf-8")
        return correr(carpeta, "correr.py")

    def cierre(*numeros, motivo="repetida"):
        return json.dumps([{"alerta": n, "motivo": motivo} for n in numeros])

    codigo, salida = con(cierre("N-58", "N-60"))
    exigir(codigo == 0 and "53 en la cola + 5 bajadas + 2 cerradas = 60" in salida and "sin problemas" in salida,
           "cerrar dos: 53, 5 y 2")
    exigir("52 en la cola + 5 bajadas + 3 cerradas = 60" in con(cierre("N-58", "N-60", "N-20"))[1], "cerrar tres")
    exigir("4 bajadas + 1 cerradas = 60" in con(cierre("N-07"))[1], "una persona puede cerrar una bajada")
    for nombre, texto in {"sin motivo": cierre("N-58", motivo=" "), "una que no existe": cierre("N-00"),
                          "la misma dos veces": cierre("N-58", "N-58"), "sin la coma": "[{} {}]", "sin lista": "{}"}.items():
        codigo, salida = con(texto)
        exigir(codigo == 1 and "cierres.json" in salida and "Traceback" not in salida, f"cierres.json, {nombre}: lo avisa")
    archivo.write_text("[]\n", "utf-8")


def probar_karting(carpeta):
    print("\n== el karting")
    reglas = [bloques(a, "python")[1] for a in ("practica.md", "practica.en.md")]
    exigir(reglas[0] == reglas[1], "la regla es la misma en los dos idiomas")
    (carpeta / "karting.py").write_text("""
import comun, reglas
from comun import *
T = {}
def ev(i, eq, cu, **k): return {"id": i, "hora": "1", "fuente": "f", "equipo": eq, "cuenta": cu, **k}
def al(i, eq, cu): return {"id": i, "hora": i, "equipo": eq, "cuenta": cu}
def he(c, k, v): return {"texto": "x", "tipo": "hecho", "evidencia": {"cita": c, "campo": k, "valor": v}}
datos = armar([al("G-1", "caja", "sol"), al("G-2", "boxes", "taller"), al("G-3", "cronometro", None),
               al("G-4", "boxes", "taller"), al("G-5", "caja", "sol"), al("G-6", "cronometro", None),
               al("G-7", "boxes", "taller"), al("G-8", "caja", "sol")],
              [ev("V-1", "boxes", "taller", resultado="fallido"), ev("V-2", "boxes", "taller", resultado="correcto"),
               ev("V-3", "caja", "sol", accion="descarga"), ev("V-4", "cronometro", None, resultado="atrasado")], [],
              {"f": {"campos": ["resultado"], "completa": {"caja": [["0", "9"]]}}})
pedidos = [("subir", "G-5", [he("V-3", "accion", "descarga")]), ("bajar", "G-2", [he("V-2", "resultado", "correcto")]),
           ("subir", "G-6", [he("V-4", "resultado", "atrasado")]), ("bajar", "G-1", []),
           ("subir", "G-7", [he("V-1", "resultado", "fallido")]), ("bajar", "G-3", [he("V-2", "resultado", "correcto")]),
           ("cerrar", "G-4", [he("V-1", "resultado", "fallido")])]
cambios = [{"id": f"C-{n}", "accion": a, "alerta": g, "motivo": "x", "afirmaciones": af} for n, (a, g, af) in enumerate(pedidos, 1)]
reglas.TOPE = 2
antes = [f"G-{n}" for n in range(1, 9)]
turno = pasar_turno(antes, cambios, datos, reglas.decidir)
print(*[r["destino"] for r in turno["registro"]])
print(*turno["cola"], "|", *turno["bajadas"], "|", *turno["esperan"], "|", *turno["persona"], "|", reglas.problemas(antes, turno))
""" + reglas[0] + """
dd = {"texto": "x", "tipo": "deduccion", "evidencia": {"apoya_en": ["V-3"]}}
au = {"texto": "x", "tipo": "ausencia", "evidencia": {
    "fuente": "f", "busca": {"resultado": "fallido"}, "equipos": ["caja"], "desde": "0", "hasta": "9"}}
print(reglas.decidir_bajar({"afirmaciones": [au]}, datos["alertas"]["G-3"], datos)[0])
for af in (pedidos[1][2], [], pedidos[5][2], [dd], [au]):
    print(decidir_bajar({"afirmaciones": af}, None, datos)[0])
""", "utf-8")
    codigo, salida = correr(carpeta, "karting.py")
    exigir(salida.split("\n")[:2] == ["arriba abajo arriba queda espera queda persona",
                                      "G-5 G-6 G-1 G-3 G-4 G-7 G-8 | G-2 | G-7 | G-4 | []"], "destinos, cola y listas")
    exigir(salida.split("\n")[2:8] == ["queda"] + ["abajo"] * 5,
           "la regla publicada baja los tres, una deducción y una ausencia de otro equipo, que la de la clase deja")


def correctas(buena):
    subir = buena[buena.index("    if not any(cita"):buena.index("def decidir_bajar(")]
    bajar = buena[buena.index('    if not cambio["afirmaciones"]'):buena.index("def decidir(cambio")]
    control = buena[buena.index("    encontrados = []"):buena.index("def ninguna(")]
    cuenta = buena[buena.index("    resultado = 1"):]
    return {
        "subir con un bucle y sin any": cambiar(buena, subir, '''    existe = False
    for cita in eventos_citados(cambio):
        if cita in datos["eventos"]:
            existe = True
    if existe and subidas < TOPE:
        return ARRIBA, "ok"
    if existe:
        return ESPERA, "no hay lugar"
    return QUEDA, "sin evento"


'''),
        "bajar con una cuenta de las que pasan": cambiar(buena, bajar, '''    pasan = 0
    for a in cambio["afirmaciones"]:
        estado, motivo = comprobar(a, datos)
        if estado == COMPROBADA and habla_de(a, alerta, datos):
            pasan += 1
    if pasan > 0 and pasan == len(cambio["afirmaciones"]):
        return ABAJO, "everything was checked"
    return QUEDA, "something is missing"


'''),
        "bajar mira primero de quién habla": cambiar(buena, bajar, '''    todas = cambio["afirmaciones"]
    if len(todas) == 0 or not all(habla_de(a, alerta, datos) for a in todas):
        return QUEDA, "no habla de esta alerta"
    if any(comprobar(a, datos)[0] != COMPROBADA for a in todas):
        return QUEDA, "no se comprueba"
    return ABAJO, "se comprueba"


'''),
        "control que cuenta una por una": cambiar(buena, control, '''    mal = []
    final = turno["cola"] + turno["bajadas"] + turno["cerradas"]
    for numero in antes:
        if final.count(numero) != 1:
            mal.append(f"{numero} está {final.count(numero)} veces")
    for numero in final:
        if numero not in antes:
            mal.append(f"{numero} no estaba")
    if any(r["motivo"].strip() == "" for r in turno["registro"]):
        mal.append("falta un motivo")
    return mal


'''),
        "la cuenta con math.comb": cambiar(buena, cuenta, '''    from math import comb
    return comb(total - malas, muestra) / comb(total, muestra)
'''),
        "la cuenta sin el atajo del cero": cambiar(buena, "        if resultado <= 0:\n            return 0\n", ""),
    }


def incorrectas(buena):
    return {
        "sube sin mirar la cita": cambiar(buena, 'if not any(cita in datos["eventos"] for cita in eventos_citados(cambio)):', "if False:"),
        "sube si cita algo, exista o no": cambiar(buena, 'if not any(cita in datos["eventos"] for cita in eventos_citados(cambio)):',
                                                 "if not eventos_citados(cambio):"),
        "sube sin tope": cambiar(buena, "if subidas >= TOPE:", "if False:"),
        "deja subir una de más": cambiar(buena, "subidas >= TOPE", "subidas > TOPE"),
        "descarta lo que pasa el tope": cambiar(buena, "return ESPERA,", "return QUEDA,"),
        "mira el tope antes que la cita": cambiar(
            buena, "    if not any(cita", '    if subidas >= TOPE:\n        return ESPERA, "x"\n    if not any(cita'),
        "no sube nunca": cambiar(buena, "return ARRIBA,", "return QUEDA,"),
        "baja sin afirmaciones": cambiar(buena, 'if not cambio["afirmaciones"]:', "if False:"),
        "baja una deducción": cambiar(buena, "if estado != COMPROBADA:", 'if estado == "rechazada":'),
        "baja sin comprobar": cambiar(buena, "if estado != COMPROBADA:", "if False:"),
        "sube según la última cita": cambiar(
            buena, 'if not any(cita in datos["eventos"] for cita in eventos_citados(cambio)):',
            'if not any(cita in datos["eventos"] for cita in eventos_citados(cambio)[-1:]):'),
        "mira de quién habla solo la última": cambiar(
            buena, "        if not habla_de(afirmacion, alerta, datos):\n            return QUEDA,",
            "    if not habla_de(afirmacion, alerta, datos):\n        return QUEDA,"),
        "baja con evidencia de otra alerta": cambiar(buena, "if not habla_de(afirmacion, alerta, datos):", "if False:"),
        "baja apenas pasa la primera": cambiar(buena, '    return ABAJO, "se', '        return ABAJO, "se'),
        "mira solo la última": cambiar(buena, 'for afirmacion in cambio["afirmaciones"]:', 'for afirmacion in cambio["afirmaciones"][-1:]:'),
        "no baja nunca": cambiar(buena, "return ABAJO,", "return QUEDA,"),
        "cierra como si fuera bajar": cambiar(buena, 'return PERSONA, "cerrar lo decide una persona"', "return decidir_bajar(cambio, alerta, datos)"),
        "manda todo a una persona": cambiar(buena, "    if cambio[\"accion\"] == SUBIR:\n", "    if False:\n"),
        "destino sin motivo": cambiar(buena, '"cerrar lo decide una persona"', '""'),
        "control que solo cuenta": cambiar(buena, "if sorted(despues) != sorted(antes):", "if len(despues) != len(antes):"),
        "control que ignora las repetidas": cambiar(buena, "if sorted(despues) != sorted(antes):", "if set(despues) != set(antes):"),
        "control que olvida las cerradas": cambiar(buena, ' + turno["cerradas"]', ""),
        "control que no mira los motivos": cambiar(buena, 'if not renglon["motivo"].strip():', "if False:"),
        "control que deja pasar espacios": cambiar(buena, 'renglon["motivo"].strip()', 'renglon["motivo"]'),
        "control que pide el mismo orden": cambiar(buena, "if sorted(despues) != sorted(antes):", "if despues != antes:"),
        "sortea devolviendo cada una": cambiar(buena, "(total - malas - n) / (total - n)", "(total - malas) / total"),
        "da la probabilidad de ver alguna": cambiar(buena, "    return resultado\n", "    return 1 - resultado\n"),
        "da un porcentaje": cambiar(buena, "    return resultado\n", "    return 100 * resultado\n"),
        "tiene un error de escritura": buena + "\n  x = \n",
    }


if __name__ == "__main__":
    principal()
