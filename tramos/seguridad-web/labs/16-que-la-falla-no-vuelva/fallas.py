"""Pone fallas al azar en una copia arreglada del taller y, cuando terminaste, las compara.

    python3 fallas.py poner CARPETA_NUEVA                  el ensayo de la clase
    python3 fallas.py poner CARPETA_NUEVA --evaluacion     otras fallas y un registro, para la evaluación
    python3 fallas.py comparar CARPETA                     recién después de escribir informe.md

«poner» se corre desde tu carpeta de trabajo: lleva tus pruebas y tu buscador, no tu aplicación.
Con --en, el informe y las explicaciones salen en inglés (in English).
Las respuestas están en banco.py y en registro_nuevo.py. No los abras antes de terminar.
"""
import argparse
import base64
import importlib.util
import json
import random
import secrets
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parent
CUANTAS = 5
MINIMO = 3
SELLO = ".fallas"
IGNORAR = shutil.ignore_patterns("__pycache__", ".venv", "*.db", SELLO)

T = {
    "es": {
        "informe": """# Informe

Completalo antes de correr `fallas.py comparar`.

## Lo que encontré

| Falla | Archivo y función | Causa | Qué permite | Cómo lo comprobé |
| --- | --- | --- | --- | --- |

## Las tres que arreglé

| Falla | Arreglo | Prueba que falla sin él |
| --- | --- | --- |

## Lo que mis pruebas no cubren

""",
        "listo": "Listo: {} tiene {} fallas. No sé si son las únicas.\nEscribí tu informe en informe.md antes de comparar.",
        "falta": "informe.md está como vino. Escribí lo que encontraste antes de comparar.",
        "uso": "== El uso común", "anda": "sigue andando", "roto": "dejó de andar: {}",
        "pruebas": "== Tus pruebas", "pasan": "con tu aplicación pasan las {}",
        "no_pasan": "con tu aplicación no pasan: {}",
        "aviso": "aviso  con la aplicación arreglada de referencia no pasan: {}. Esas no cuentan acá: miralas a mano.",
        "fallas": "== Las fallas que puse", "clase": "clase {}", "causa": "causa", "arreglo": "arreglo",
        "app": "tu aplicación", "abierta": "sigue abierta", "cerrada": "arreglada",
        "prueba": "tus pruebas", "ve": "la detectan", "no_ve": "no la detectan",
        "registro": "== El registro", "si": "lo demuestra", "no": "no lo demuestra",
        "total": "Arregladas y con una prueba que las detecta: {} de {}.",
        "cumple": "Cumplido.", "no_cumple": "Todavía no: hacen falta {}, con el uso común andando y tus pruebas en verde.",
        "cierre": "Compará esta lista con tu informe: qué faltó y qué anotaste que no está acá.",
    },
    "en": {
        "informe": """# Report

Fill it in before running `fallas.py comparar`.

## What I found

| Flaw | File and function | Cause | What it allows | How I checked it |
| --- | --- | --- | --- | --- |

## The three I fixed

| Flaw | Fix | Test that fails without it |
| --- | --- | --- |

## What my tests do not cover

""",
        "listo": "Done: {} has {} flaws. I do not know whether they are the only ones.\nWrite your report in informe.md before comparing.",
        "falta": "informe.md is as it came. Write down what you found before comparing.",
        "uso": "== Ordinary use", "anda": "still works", "roto": "stopped working: {}",
        "pruebas": "== Your tests", "pasan": "with your application all {} pass",
        "no_pasan": "with your application these do not pass: {}",
        "aviso": "note   with the fixed reference application these do not pass: {}. They do not count here: check them by hand.",
        "fallas": "== The flaws I put in", "clase": "class {}", "causa": "cause", "arreglo": "fix",
        "app": "your application", "abierta": "still open", "cerrada": "fixed",
        "prueba": "your tests", "ve": "detect it", "no_ve": "do not detect it",
        "registro": "== The log", "si": "it proves it", "no": "it does not prove it",
        "total": "Fixed and with a test that detects them: {} of {}.",
        "cumple": "Done.", "no_cumple": "Not yet: it takes {}, with ordinary use working and your tests passing.",
        "cierre": "Compare this list with your report: what was missing and what you wrote down that is not here.",
    },
}


def cargar(nombre, ruta):
    definicion = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(definicion)
    sys.modules[nombre] = modulo
    definicion.loader.exec_module(modulo)
    return modulo


def cambiar(carpeta, cambios):
    for archivo, viejo, nuevo in cambios:
        ruta = carpeta / archivo
        texto = ruta.read_text(encoding="utf-8")
        if texto.count(viejo) != 1:
            raise SystemExit(f"No pude armar el taller: {archivo} no es el del laboratorio.")
        ruta.write_text(texto.replace(viejo, nuevo), encoding="utf-8")


def armar_taller(destino, fallas, banco):
    """La carpeta taller/ de la aplicación arreglada, con esas fallas puestas."""
    shutil.copytree(LAB / "inicial" / "taller", destino / "taller", ignore=IGNORAR)
    shutil.copy(LAB / "inicial" / "cambio" / "facturas.py", destino / "taller")
    cambiar(destino, banco.ARREGLOS)
    for falla in fallas:
        cambiar(destino, falla.cambios)


def llevar(origen, destino):
    """Las pruebas y los programas de quien estudia, sin su aplicación."""
    shutil.copytree(origen / "pruebas", destino / "pruebas", ignore=IGNORAR)
    for archivo in origen.glob("*.py"):
        shutil.copy(archivo, destino)


def poner(destino, grupo, idioma, semilla=None):
    banco = cargar("banco", LAB / "banco.py")
    origen = Path.cwd()
    if not all((origen / nombre).exists() for nombre in ("apoyo.py", "buscador.py", "pruebas", "taller")):
        raise SystemExit("Corré esto desde tu carpeta de trabajo, la que tiene apoyo.py y pruebas/.")
    if destino.exists():
        raise SystemExit(f"{destino} ya existe. Elegí el nombre de una carpeta nueva.")
    semilla = secrets.token_hex(8) if semilla is None else semilla
    azar = random.Random(semilla)
    elegidas = azar.sample(banco.GRUPOS[grupo], CUANTAS)
    destino.mkdir(parents=True)
    armar_taller(destino, elegidas, banco)
    llevar(origen, destino)
    (destino / "informe.md").write_text(T[idioma]["informe"], encoding="utf-8")
    if grupo == "evaluacion":
        nuevo = cargar("registro_nuevo", LAB / "registro_nuevo.py")
        renglones, afirmaciones = nuevo.armar(random.Random(semilla))
        (destino / "registro.jsonl").write_text("\n".join(renglones) + "\n", encoding="utf-8")
        lista = "\n".join(f"{n}. {textos[idioma][0]}" for n, (_, textos) in enumerate(afirmaciones, 1))
        (destino / "afirmaciones.md").write_text(f"{nuevo.REGLAS[idioma]}\n{lista}\n", encoding="utf-8")
    sello = {"grupo": grupo, "idioma": idioma, "semilla": semilla, "fallas": [falla.id for falla in elegidas]}
    (destino / SELLO).write_text(base64.b64encode(json.dumps(sello).encode()).decode() + "\n", encoding="ascii")
    print(T[idioma]["listo"].format(destino.name, len(elegidas)))


# --- Parte interna: corre en otro proceso, dentro de una copia ---

def interno(modo, salida):
    sys.path.insert(0, str(Path.cwd()))
    if modo == "pruebas":
        resultado = unittest.TestResult()
        unittest.TestLoader().discover("pruebas", pattern="test*.py").run(resultado)
        malas = sorted({prueba.id() for prueba, _ in resultado.failures + resultado.errors}
                       | {prueba.id() for prueba in resultado.unexpectedSuccesses})
        dato = {"cuantas": resultado.testsRun, "malas": malas}
    else:
        banco = cargar("banco", LAB / "banco.py")
        apoyo = cargar("apoyo_original", LAB / "inicial" / "apoyo.py")
        grupo = banco.GRUPOS[modo]
        dato = {"abiertas": [f.id for f in grupo if banco.intentar(f.sonda, apoyo.Taller, True)],
                "roto": banco.uso_comun(apoyo.Taller)}
    Path(salida).write_text(json.dumps(dato), encoding="utf-8")


def pedir(carpeta, modo):
    """Corre este programa adentro de esa carpeta, que siempre es una copia, y lee lo que dejó."""
    with tempfile.TemporaryDirectory() as tmp:
        salida = Path(tmp) / "resultado.json"
        proceso = subprocess.run(
            [sys.executable, "-I", str(Path(__file__).resolve()), "--interno", modo, str(salida)],
            cwd=carpeta, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        if not salida.exists():
            raise SystemExit(f"No se pudo correr ({modo}):\n{proceso.stderr.strip()}")
        return json.loads(salida.read_text(encoding="utf-8"))


def corto(malas):
    return ", ".join(sorted({nombre.split(" ")[0].split(".")[-1] for nombre in malas}))


def comparar(carpeta):
    if not (carpeta / SELLO).exists():
        raise SystemExit(f"{carpeta} no salió de «fallas.py poner».")
    sello = json.loads(base64.b64decode((carpeta / SELLO).read_text(encoding="ascii")))
    textos = T[sello["idioma"]]
    informe = carpeta / "informe.md"
    if not informe.exists() or informe.read_text(encoding="utf-8").split() == textos["informe"].split():
        print(textos["falta"])
        return 2
    banco = cargar("banco", LAB / "banco.py")
    puestas = [falla for id_ in sello["fallas"] for falla in banco.GRUPOS[sello["grupo"]] if falla.id == id_]

    with tempfile.TemporaryDirectory() as tmp:
        propia = Path(tmp) / "propia"
        shutil.copytree(carpeta, propia, ignore=IGNORAR)
        app = pedir(propia, sello["grupo"])
        propias = pedir(propia, "pruebas")

        def con(nombre, fallas):
            """Lo que dicen las pruebas de quien estudia sobre la aplicación de referencia, con esas fallas."""
            copia = Path(tmp) / nombre
            copia.mkdir()
            armar_taller(copia, fallas, banco)
            llevar(carpeta, copia)
            return set(pedir(copia, "pruebas")["malas"])
        limpia = con("limpia", [])
        detectadas = {falla.id for falla in puestas if con("con-" + falla.id, [falla]) - limpia}

    bien = not app["roto"]
    print(textos["uso"])
    print("bien  " if bien else "FALLA ", textos["anda"] if bien else textos["roto"].format(", ".join(app["roto"])))
    verde = bool(propias["cuantas"]) and not propias["malas"]
    print(textos["pruebas"])
    print("bien  " if verde else "FALLA ", textos["pasan"].format(propias["cuantas"]) if verde
          else textos["no_pasan"].format(corto(propias["malas"])))
    if limpia:
        print(textos["aviso"].format(corto(limpia)))
    print(textos["fallas"])
    completas = 0
    ancho = max(len(textos[n]) for n in ("causa", "arreglo", "app", "prueba")) + 1
    for numero, falla in enumerate(puestas, 1):
        titulo, causa, arreglo = getattr(falla, sello["idioma"])
        cerrada, vista = falla.id not in app["abiertas"], falla.id in detectadas
        completas += cerrada and vista
        print(f"{numero}. {titulo} ({textos['clase'].format(falla.clase)})")
        for nombre, valor in (("causa", causa), ("arreglo", arreglo),
                              ("app", textos["cerrada" if cerrada else "abierta"]),
                              ("prueba", textos["ve" if vista else "no_ve"])):
            print(f"   {textos[nombre] + ':':{ancho}} {valor}")
    if sello["grupo"] == "evaluacion":
        nuevo = cargar("registro_nuevo", LAB / "registro_nuevo.py")
        print(textos["registro"])
        for numero, (si, afirmacion) in enumerate(nuevo.armar(random.Random(sello["semilla"]))[1], 1):
            print(f"{numero}. {textos['si' if si else 'no']}: {afirmacion[sello['idioma']][1]}")
    print(textos["total"].format(completas, len(puestas)))
    cumple = bien and verde and completas >= MINIMO
    print(textos["cumple"] if cumple else textos["no_cumple"].format(MINIMO))
    print(textos["cierre"])
    return 0 if cumple else 1


def main():
    for hoja in (sys.stdout, sys.stderr):
        hoja.reconfigure(encoding="utf-8", errors="replace")
    opciones = argparse.ArgumentParser(prog="fallas.py")
    ordenes = opciones.add_subparsers(dest="orden", required=True)
    orden_poner = ordenes.add_parser("poner", help="arma una carpeta nueva con fallas al azar")
    orden_poner.add_argument("carpeta", type=Path)
    orden_poner.add_argument("--evaluacion", action="store_true", help="las fallas y el registro de la evaluación")
    orden_poner.add_argument("--en", action="store_true", help="explanations in English")
    orden_comparar = ordenes.add_parser("comparar", help="muestra las fallas y revisa tus arreglos y pruebas")
    orden_comparar.add_argument("carpeta", type=Path, nargs="?", default=Path("."))
    pedido = opciones.parse_args()
    if pedido.orden == "poner":
        poner(pedido.carpeta.resolve(), "evaluacion" if pedido.evaluacion else "practica", "en" if pedido.en else "es")
        return 0
    try:
        import flask  # noqa: F401
    except ImportError:
        print("No encuentro Flask. Activá el entorno virtual y probá de nuevo.")
        return 2
    return comparar(pedido.carpeta.resolve())


if __name__ == "__main__":
    if sys.argv[1:2] == ["--interno"]:
        interno(*sys.argv[2:4])
    else:
        sys.exit(main())
