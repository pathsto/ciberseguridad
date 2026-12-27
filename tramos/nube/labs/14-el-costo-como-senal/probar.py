"""Para quien mantiene la clase: resuelve la práctica y prueba el verificador. No lo abras antes de terminar.

Trabaja en una carpeta temporal y la borra al salir. No usa red ni Docker.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

LAB = pathlib.Path(__file__).resolve().parent
CLASE = LAB.parents[1] / "clases/14-el-costo-como-senal"
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHON": sys.executable}


def texto(ruta):
    return (LAB / ruta).read_text(encoding="utf-8")


AVISOS, AGENTE = texto("solucion/avisos.py"), texto("solucion/agente.py")
SUBAS = json.loads(texto("solucion/subas.json"))


def correr(carpeta, *orden):
    hecho = subprocess.run(orden, cwd=carpeta, env=ENTORNO, capture_output=True, encoding="utf-8", timeout=60)
    assert "Traceback" not in hecho.stderr, hecho.stderr
    return hecho.returncode, hecho.stdout + hecho.stderr


def programa(carpeta, *orden):
    codigo, salida = correr(carpeta, sys.executable, "-B", *orden)
    assert codigo == 0, salida
    return salida.strip()


def cambiar(original, *pares):
    for viejo, nuevo in pares:
        assert viejo in original, f"no está: {viejo}"
        original = original.replace(viejo, nuevo)
    return original


def bloques(ruta):
    """Los bloques de código de un texto, sin la sangría que tengan por estar en una lista."""
    encontrados = re.findall(r"(?ms)^( *)```\w*\n(.*?)^ *```", ruta.read_text(encoding="utf-8"))
    return [re.sub(f"(?m)^{sangria}", "", bloque).strip("\n") for sangria, bloque in encontrados]


UNO = 'return " / ".join(fila[columna] for columna in columnas)'
DOS = "return hoy > median(semana) + MARGEN"
TRES = "return [sumas.get((nombre, fecha), 0) for fecha in fechas]"
CONTROL = '        if llamadas >= TOPE:\n            return "cortada", llamadas\n'


def con(numero, **cambios):
    """La solución de las subas, con otros valores en una."""
    copia = json.loads(json.dumps(SUBAS))
    copia[numero - 1].update(cambios)
    return json.dumps(copia)


# En cada parte: el archivo, las entregas que valen y las que no, con el renglón que tiene que fallar.
PARTES = {
    "avisos": ("avisos.py", {
        "la solución": AVISOS,
        "paso a paso": cambiar(AVISOS, (UNO, '''partes = []
    for columna in columnas:
        partes.append(fila[columna])
    return " / ".join(partes)'''), (DOS, '''habitual = median(semana)
    if hoy - habitual > MARGEN:
        return True
    return False'''), (TRES, '''gastos = []
    for fecha in fechas:
        if (nombre, fecha) in sumas:
            gastos.append(sumas[nombre, fecha])
        else:
            gastos.append(0)
    return gastos''')),
        "ordena a mano, sin median": cambiar(AVISOS, (DOS, "return hoy - sorted(semana)[3] > 6")),
    }, {
        "como viene": (texto("inicial/avisos.py"), "separa por servicio"),
        "como viene, en inglés": (texto("inicial/avisos.en.py"), "suma todo"),
        "solo la primera columna": (cambiar(AVISOS, (UNO, "return fila[columnas[0]]")), "varias columnas"),
        "siempre el servicio": (cambiar(AVISOS, (UNO, 'return fila["servicio"]')), "varias columnas"),
        "con mayor o igual": (cambiar(AVISOS, (DOS, "return hoy >= median(semana) + MARGEN")), "más de 6"),
        "con promedio": (cambiar(AVISOS, (DOS, "return hoy > sum(semana) / 7 + MARGEN")), "mediana y no el promedio"),
        "el del medio sin ordenar": (cambiar(AVISOS, (DOS, "return hoy > semana[3] + MARGEN")), "mediana y no el promedio"),
        "avisa también las bajas": (cambiar(AVISOS, (DOS, "return abs(hoy - median(semana)) > MARGEN")), "más de 6"),
        "saltea los días sin renglón": (cambiar(AVISOS, (TRES, "return [sumas[nombre, fecha] for fecha in fechas if (nombre, fecha) in sumas]")), "cuenta 0"),
        "se corta sin renglón": (cambiar(AVISOS, (TRES, "return [sumas[nombre, fecha] for fecha in fechas]")), "cuenta 0"),
        "cuenta hoy en la semana": (cambiar(AVISOS, ("fechas[n - SEMANA:n])", "fechas[n - SEMANA + 1:n + 1])")), "siete días anteriores"),
        "sangría rota": (cambiar(AVISOS, ("    " + DOS, "  " + DOS + "\n   x")), "se puede abrir"),
    }),
    "subas": ("subas.json", {
        "la solución": json.dumps(SUBAS),
        "en otro orden": json.dumps(SUBAS[::-1]),
        "un renglón por suba y sin comillas de lista": json.dumps([{**una, "renglones": uno} for una, uno in zip(SUBAS, ("R3", "r7", "R9", ""))]),
        "en inglés": json.dumps([{**una, "estado": {"cerrada": "closed", "abierta": "open"}[una["estado"]]} for una in SUBAS]),
        "la abierta cita lo que se averiguó": con(4, renglones=["R10"], etiqueta="Sin etiqueta"),
    }, {
        "como viene": (texto("inicial/subas.json"), "suba 1"),
        "JSON roto": (json.dumps(SUBAS)[:-3], "se puede leer"),
        "tres": (json.dumps(SUBAS[:3]), "tiene cuatro subas"),
        "cierra la de norte-2 con lo que se averiguó": (con(4, estado="cerrada", renglones=["R10"]), "suba 4: el estado"),
        "la explica con la base de datos": (con(4, renglones=["R11"]), "suba 4: los renglones"),
        "deja abierta la de copias": (con(3, estado="abierta"), "suba 3: el estado"),
        "solo el pedido, sin las máquinas": (con(1, renglones=["R1"]), "suba 1: los renglones"),
        "solo la versión nueva": (con(2, renglones=["R6"]), "suba 2: los renglones"),
        "la etiqueta que no subió": (con(1, etiqueta="catalogo"), "suba 1"),
        "otra fecha": (con(2, desde="2027-03-31"), "suba 2"),
        "fecha en otro formato": (con(2, desde="30/03/2027"), "suba 2"),
        "repetida": (json.dumps([SUBAS[0], SUBAS[0], *SUBAS[2:]]), "suba 2: el lugar"),
        "sin estado": (con(2, estado=""), "suba 2: el estado"),
    }),
    "agente": ("agente.py", {
        "la solución": AGENTE,
        **{f"tope {n}": cambiar(AGENTE, ("TOPE = 30", f"TOPE = {n}")) for n in (14, 20, 100)},
        "en la condición del while": cambiar(AGENTE, (CONTROL, ""), ("while True:", "while llamadas < TOPE:")) + '    return "cortada", llamadas\n',
        "con for": 'TOPE = 25\n\n\ndef atender(tarea, modelo):\n    for n in range(TOPE):\n        if modelo(tarea, n) == "listo":\n            return "lista", n + 1\n    return "cortada", TOPE\n',
        "con == y al final de la vuelta": cambiar(AGENTE, (CONTROL, "")) + "        if llamadas == TOPE:\n            return \"cortada\", llamadas\n",
    }, {
        "como viene": (texto("inicial/agente.py"), "TOPE deja terminar"),
        "como viene, en inglés": (texto("inicial/agente.en.py"), "TOPE deja terminar"),
        "elige el tope y no lo usa": (cambiar(AGENTE, (CONTROL, "")), "corta la tarea que nunca termina"),
        "avisa y sigue": (cambiar(AGENTE, ('            return "cortada", llamadas', '            print("me pasé") if llamadas == TOPE else None')), "corta la tarea que nunca termina"),
        "muy bajo": (cambiar(AGENTE, ("TOPE = 30", "TOPE = 10")), "TOPE deja terminar"),
        "muy alto": (cambiar(AGENTE, ("TOPE = 30", "TOPE = 7200")), "TOPE deja terminar"),
        "una de más": (cambiar(AGENTE, ("llamadas >= TOPE", "llamadas > TOPE")), "corta la tarea que nunca termina"),
        "corta antes de mirar la respuesta": (cambiar(AGENTE, (CONTROL, ""), ("        llamadas += 1\n", "        llamadas += 1\n" + CONTROL)), "última llamada permitida"),
        "devuelve otra cosa": (cambiar(AGENTE, ('"cortada", llamadas', "None")), "corta la tarea que nunca termina"),
        "sangría rota": (cambiar(AGENTE, ("        if llamadas >= TOPE", "       if llamadas >= TOPE")), "se puede abrir"),
    }),
}


def main():
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = pathlib.Path(temporal) / "costo"
        shutil.copytree(LAB / "inicial", carpeta)

        # Con los puntos 1 y 2 completos y el 3 como viene, la región nueva no aparece.
        a_medias = cambiar(AVISOS, (TRES, "return [sumas[nombre, fecha] for fecha in fechas if (nombre, fecha) in sumas]"))
        (carpeta / "avisos.py").write_text(a_medias, encoding="utf-8")
        assert "norte-2" not in programa(carpeta, "avisos.py", "servicio", "region")
        assert programa(carpeta, "avisos.py", "servicio").endswith("Avisos: 14.")
        # El agente sin tope, como viene.
        assert "7200 llamadas, 72.00 créditos" in programa(carpeta, "tareas.py")

        for nombre, contenido in (("avisos.py", AVISOS), ("agente.py", AGENTE)):
            (carpeta / nombre).write_text(contenido, encoding="utf-8")
        salidas = [programa(carpeta, *orden.split()) for orden in (
            "ver.py maquinas 2027-03-08 2027-03-21", "avisos.py total", "avisos.py servicio", "avisos.py servicio region",
            "presupuesto.py 3000", "tareas.py")]
        assert "norte-2" not in salidas[0] and "2027-04-19" not in salidas[1] and salidas[2].count("maquinas") == 8
        for nombre in ("solucion-practica.md", "solucion-practica.en.md"):
            publicados = bloques(CLASE / nombre)
            for salida in salidas:
                assert salida in publicados, f"{nombre} no publica esta salida:\n{salida}"
            for bloque in (uno for uno in publicados if uno.lstrip().startswith(("return ", "if "))):
                assert bloque in AVISOS or bloque in AGENTE, f"{nombre}: otro programa:\n{bloque}"

        # El verificador, parte por parte.
        def comprobar(*parte):
            return correr(carpeta, "sh", str(LAB / "check.sh"), ".", *parte)

        for parte, (archivo, buenos, malos) in PARTES.items():
            for nombre, entrega in buenos.items():
                (carpeta / archivo).write_text(entrega, encoding="utf-8")
                codigo, salida = comprobar(parte)
                assert codigo == 0 and "FALLA" not in salida and salida.endswith("Todo bien.\n"), f"{parte}: rechazó {nombre}:\n{salida}"
            for nombre, (entrega, motivo) in malos.items():
                (carpeta / archivo).write_text(entrega, encoding="utf-8")
                codigo, salida = comprobar(parte)
                assert codigo == 1 and any(r.startswith("FALLA") and motivo in r for r in salida.splitlines()), f"{parte}, {nombre}:\n{salida}"
            (carpeta / archivo).write_text(next(iter(buenos.values())), encoding="utf-8")
            print(f"bien   {parte}: {len(buenos)} entregas válidas pasan y {len(malos)} que no cumplen se rechazan")

        codigo, salida = comprobar()
        assert codigo == 0, salida
        for malo in (("otra",), ("avisos", "subas")):
            assert comprobar(*malo)[0] == 1
    print("Todo bien.")


if __name__ == "__main__":
    main()
