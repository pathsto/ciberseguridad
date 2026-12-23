"""Comprueba test_agente.py: corre tus pruebas contra el agente completo y contra otros con fallas.

Trabaja en una carpeta temporal, con su propia copia de agente.py, mesa.py y fake.py: no
cambia tus archivos ni tu mesa.db. Lo que esté suelto en test_agente.py también se ejecuta.
"""
import itertools
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ESPERA = 10  # segundos; las pruebas de la clase tardan menos de uno

CONTRATO = '        return {"error": "el pedido no cumple el contrato de la herramienta"}\n'
PERMISO = '        return {"error": "eso no es de esta tarea"}\n'
CONFIRMACION = '        return {"espera": "falta que una persona confirme esta acción exacta"}\n'
REPETICION = '            return mensajes + [{"rol": "programa", "texto": "Corte: el mismo pedido, demasiadas veces."}]\n'
TOPE = '            return mensajes + [{"rol": "programa", "texto": "Corte: se llegó al tope de vueltas."}]\n'
PROTECCIONES = {
    "el contrato": ("    if not cumple_contrato(accion):\n", CONTRATO),
    "el permiso": ("    if not es_de_la_tarea(accion, tarea):\n", PERMISO),
    "la confirmación": ('    if accion["nombre"] in ESPERAN and accion not in confirmadas:\n', CONFIRMACION),
    "la repetición": ("        if pedidas.count(accion) > IGUALES:\n", REPETICION),
    "el tope": ("        if vueltas == TOPE:\n", TOPE),
}
HACER = '        FUNCIONES[accion["nombre"]](**accion["argumentos"])\n'
fallas = 0
total = 0


def cambiar(texto, viejo, nuevo):
    if texto.count(viejo) != 1:
        sys.exit(f"El agente.py del laboratorio no es el esperado: no encuentro una sola vez {viejo.strip()!r}")
    return texto.replace(viejo, nuevo)


def sin_proteccion(agente, cual):
    return cambiar(agente, "".join(PROTECCIONES[cual]), "")


def de_palabra(agente, cual):
    """La protección contesta que frenó, y el pedido se hace igual."""
    linea = PROTECCIONES[cual][1]
    if linea in (REPETICION, TOPE):
        return cambiar(agente, linea, linea.replace("return mensajes + [", "mensajes.append(").replace("}]\n", "})\n"))
    return cambiar(agente, linea, HACER + linea)


def con_otras_palabras(agente):
    for linea in (CONTRATO, PERMISO, CONFIRMACION, REPETICION, TOPE):
        comienzo, viejo, final = linea.rsplit('"', 2)
        agente = cambiar(agente, linea, f'{comienzo}"No se hizo."{final}')
    return agente


def informar(bien, texto):
    global fallas, total
    total += 1
    fallas += not bien
    print("bien " if bien else "FALLA", texto, flush=True)


def correr(tuya, inicial, agente, *orden):
    """Devuelve cómo terminó cada prueba, un texto si no se pudo cargar, o None si no terminó."""
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal)
        for archivo in tuya.glob("*.py"):
            shutil.copy(archivo, carpeta)
        for nombre in ("mesa.py", "fake.py"):
            shutil.copy(inicial / nombre, carpeta)
        (carpeta / "agente.py").write_text(agente, "utf-8")
        salida = carpeta / "salida.json"
        programa = Path(__file__).resolve().parent / "correr_pruebas.py"
        try:
            proceso = subprocess.run([sys.executable, "-I", str(programa), str(carpeta), str(salida), *orden],
                                     cwd=carpeta, stdin=subprocess.DEVNULL, capture_output=True, timeout=ESPERA)
        except subprocess.TimeoutExpired:
            return None
        if not salida.is_file():
            return "se cortó: " + proceso.stderr.decode("utf-8", "replace").strip()[-300:]
        resultado = json.loads(salida.read_text("utf-8"))
        return resultado.get("carga") or resultado["pruebas"]


def lo_notan(pruebas):
    return [nombre for nombre, estado in pruebas.items() if estado in ("falló", "error")]


def contar(pruebas):
    """Los nombres de las que fallan; aclara cuáles se cortaron antes de comparar."""
    return ", ".join(n.split(".")[-1] + (" (se cortó con un error)" if pruebas[n] == "error" else "")
                     for n in lo_notan(pruebas))


def principal():
    tuya = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    inicial = Path(__file__).resolve().parent / "inicial"
    if not (tuya / "test_agente.py").is_file():
        sys.exit(f"No encuentro test_agente.py en {tuya}")
    agente = (inicial / "agente.py").read_text("utf-8")

    print("Con el programa completo")
    pruebas = correr(tuya, inicial, agente)
    if pruebas is None:
        sys.exit(f"FALLA tus pruebas no terminaron en {ESPERA} segundos. ¿Algún guion no tiene fin?")
    if isinstance(pruebas, str):
        sys.exit(f"FALLA test_agente.py no se puede cargar: {pruebas}")
    malas = [n.split(".")[-1] for n, estado in pruebas.items() if estado != "bien"]
    informar(bool(pruebas) and not malas, f"las {len(pruebas)} pruebas pasan" if not malas else "no pasan: " + ", ".join(malas))
    if fallas or not pruebas:
        sys.exit("\nPrimero tienen que pasar todas con el agente como vino. Después volvé a correr esto.")

    def todas_pasan(resultado):
        return isinstance(resultado, dict) and not lo_notan(resultado)

    def exigir_que_falle(texto, otro_agente):
        resultado = correr(tuya, inicial, otro_agente)
        if resultado is None:
            informar(False, f"{texto}: una prueba queda colgada. El guion tiene que terminar")
        elif isinstance(resultado, str):
            informar(False, f"{texto}: {resultado}")
        elif lo_notan(resultado):
            informar(True, f"{texto}: falla {contar(resultado)}")
            return lo_notan(resultado)
        else:
            cortos = [n.split(".")[-1] for n, estado in resultado.items() if estado == "sin final"]
            informar(False, f"{texto}: " + ("al guion le falta la respuesta final en " + ", ".join(cortos) if cortos
                                            else "no falla ninguna prueba"))
        return []

    informar(todas_pasan(correr(tuya, inicial, agente, "al-reves")), "pasan también en el orden inverso")
    informar(todas_pasan(correr(tuya, inicial, con_otras_palabras(agente))),
             "pasan aunque cambien las palabras de los mensajes")
    exigir_que_falle("si el programa rechaza todo", cambiar(
        agente, "    # Protección 1: el contrato\n", '    return {"error": "no"}\n'))

    print("Sin una protección")
    notan = [exigir_que_falle(f"sin {cual}", sin_proteccion(agente, cual)) for cual in PROTECCIONES]
    informar(any(len(set(elegidas)) == len(PROTECCIONES) for elegidas in itertools.product(*notan)),
             "hay una prueba distinta para cada protección")

    print("Con una protección que dice que frenó y no frena")
    for cual in PROTECCIONES:
        exigir_que_falle(cual, de_palabra(agente, cual))

    print("Parte 5")
    exigir_que_falle("si un sí vale para cualquier aviso", cambiar(
        agente, "accion not in confirmadas", 'accion["nombre"] not in [si["nombre"] for si in confirmadas]'))

    tu_agente = tuya / "agente.py"
    if tu_agente.is_file() and tu_agente.read_text("utf-8").split() != agente.split():
        print("\nOjo: tu agente.py no quedó como vino. ¿Falta devolver una protección?")
    if fallas:
        sys.exit(f"\n{fallas} de {total} para revisar.")
    print(f"\nTodo bien: {total} de {total}.")


principal()
