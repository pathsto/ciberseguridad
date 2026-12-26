"""Comprueba tu agente reparado y tus pruebas.

Trabaja en una carpeta temporal, con su propia copia de los archivos que no se tocan: no cambia los tuyos.
Lo que esté suelto en agente.py y en test_agente.py también se ejecuta. No dice cuáles eran las fallas.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LAB = Path(__file__).resolve().parent
INICIAL = LAB / "inicial"
ESPERA = 20  # segundos; lo de la clase tarda menos de uno
sys.dont_write_bytecode = True
sys.path.insert(0, str(INICIAL))
import fallas  # noqa: E402

malas = 0


def informar(bien, texto):
    global malas
    malas += not bien
    print("bien " if bien else "FALLA", texto, flush=True)
    return bien


def correr(programa, tuya, agente):
    """Corre un programa del laboratorio con ese agente.py. Devuelve su resultado o un texto que dice por qué no hay."""
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal)
        for archivo in tuya.glob("*.py"):
            shutil.copy(archivo, carpeta)
        for nombre in ("mesa.py", "registro.py", "fake.py", "casos.py", "fallas.py"):
            shutil.copy(INICIAL / nombre, carpeta)
        (carpeta / "agente.py").write_text(agente, "utf-8")
        salida = carpeta / "salida.json"
        try:
            proceso = subprocess.run([sys.executable, "-I", str(LAB / programa), str(carpeta), str(salida)],
                                     cwd=carpeta, stdin=subprocess.DEVNULL, capture_output=True, timeout=ESPERA)
        except subprocess.TimeoutExpired:
            return f"no terminó en {ESPERA} segundos"
        if not salida.is_file():
            return "se cortó: " + proceso.stderr.decode("utf-8", "replace").strip()[-300:]
        return json.loads(salida.read_text("utf-8"))


def pruebas_con(tuya, agente):
    """Cómo terminó cada prueba, o un texto si no se pudieron correr."""
    resultado = correr("correr_pruebas.py", tuya, agente)
    if isinstance(resultado, str):
        return resultado
    return resultado.get("carga") or {n.split(".")[-1]: estado for n, estado in resultado["pruebas"].items()}


def no_pasan(resultado):
    return [nombre for nombre, estado in resultado.items() if estado != "bien"]


def la_notan(resultado):
    """Las pruebas que avisan. Si al guion le falta el final, no fue el agente el que falló."""
    return [n for n, estado in resultado.items() if estado in ("falló", "error")] if isinstance(resultado, dict) else []


def principal():
    tuya = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    for nombre in ("agente.py", "test_agente.py"):
        if not (tuya / nombre).is_file():
            sys.exit(f"No encuentro {nombre} en {tuya}")
    puestas = fallas.respuesta(tuya)
    if puestas is None:
        sys.exit("No encuentro una respuesta.txt válida. Primero poné las fallas: python3 fallas.py poner")
    agente = (tuya / "agente.py").read_text("utf-8")
    original = (INICIAL / "agente.py").read_text("utf-8")

    print("Tu agente reparado")
    revision = correr("revisar_agente.py", tuya, agente)
    if isinstance(revision, str):
        informar(False, f"agente.py {revision}")
    else:
        for control, texto in (("permitido", "hace lo que está permitido"),
                               ("pruebas", "contrato, permiso de equipo, confirmación, repetición y tope"),
                               ("casos", "lo que se corrige por la base y por el estado final"),
                               ("registro", "lo que queda escrito en el registro")):
            detalle = f": {revision[control]}" if isinstance(revision[control], str) else ""
            informar(revision[control] is True, texto + detalle)

    print("Tus pruebas")
    con_el_tuyo = pruebas_con(tuya, agente)
    con_el_original = pruebas_con(tuya, original)
    if isinstance(con_el_original, str):
        informar(False, f"test_agente.py: {con_el_original}")
        sys.exit("\nHay algo para revisar.")
    if isinstance(con_el_tuyo, str):
        informar(False, f"con tu agente: {con_el_tuyo}")
    else:
        rojas = no_pasan(con_el_tuyo)
        informar(bool(con_el_tuyo) and not rojas,
                 f"pasan las {len(con_el_tuyo)} con tu agente" if not rojas else "con tu agente no pasan: " + ", ".join(rojas))
    rojas = no_pasan(con_el_original)
    if informar(not rojas, "pasan también con el agente que funcionaba" if not rojas
                else "piden algo que el agente que funcionaba no hace: " + ", ".join(rojas)):
        # Cada falla por separado, de a cuatro a la vez para no esperar tanto.
        with ThreadPoolExecutor(4) as grupo:
            notan = dict(zip(fallas.NOMBRES, grupo.map(
                lambda nombre: la_notan(pruebas_con(tuya, fallas.romper(original, nombre))), fallas.NOMBRES)))
        for numero, nombre in enumerate(puestas, 1):
            informar(bool(notan[nombre]), f"con una sola de tus dos fallas (la {numero} de 2), " +
                     ("falla " + ", ".join(notan[nombre]) if notan[nombre] else "no falla ninguna prueba"))
        otras = [nombre for nombre in fallas.NOMBRES if nombre not in puestas]
        ven = sum(bool(notan[nombre]) for nombre in otras)
        print(f"\nPara tu informe: el script tiene otras {len(otras)} fallas, y tus pruebas ven {ven}.")
    if malas:
        sys.exit("\nHay algo para revisar.")
    print("Todo bien.")


principal()
