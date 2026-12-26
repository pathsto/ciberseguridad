"""Comprueba el archivo de versiones y las pruebas de una carpeta. Uso: comprobar.py [carpeta].

Trabaja en una carpeta temporal, sin conexión y con los paquetes originales del laboratorio:
no toca tu carpeta ni tus entornos.
"""
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
PAQUETES = LAB / "inicial" / "paquetes"
NECESARIOS = ("taller-fechas", "taller-importes", "taller-plantillas", "taller-textos")
CASO = {"numero": 12, "cliente": "Bruno Paz", "trabajo": "Cambio de batería", "nota": "Llamar antes",
        "fecha": "2027-03-18", "repuesto": 1234500, "total": 2750000}
SECRETO, TOTAL = "$ 12.345,00", "$ 27.500,00"


def limpio():
    """El ambiente sin la configuración de pip ni de Python de esta máquina."""
    ambiente = {k: v for k, v in os.environ.items() if not k.upper().startswith(("PIP_", "PYTHON"))}
    ambiente.update(PIP_CONFIG_FILE=os.devnull, PIP_DISABLE_PIP_VERSION_CHECK="1",
                    PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
    return ambiente


def correr(orden, carpeta, **extra):
    try:
        p = subprocess.run([str(x) for x in orden], cwd=carpeta, env={**limpio(), **extra}, timeout=180,
                           text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    except subprocess.TimeoutExpired:
        return 1, "tardó más de tres minutos"
    return p.returncode, p.stdout


def cambiar_wheel(origen, destino):
    """Copia un wheel con un renglón de más en su módulo, y rehace la lista que lleva adentro."""
    with zipfile.ZipFile(origen) as z:
        archivos = {nombre: z.read(nombre) for nombre in z.namelist()}
    modulo = next(n for n in archivos if n.endswith(".py"))
    registro = next(n for n in archivos if n.endswith("/RECORD"))
    archivos[modulo] += b"\nCAMBIADO = True\n"
    archivos[registro] = "".join(
        f"{n},sha256={base64.urlsafe_b64encode(hashlib.sha256(d).digest()).rstrip(b'=').decode()},{len(d)}\n"
        if n != registro else f"{n},,\n" for n, d in archivos.items()).encode()
    with zipfile.ZipFile(destino, "w") as z:
        for nombre, dato in archivos.items():
            z.writestr(nombre, dato)


def pruebas(python, carpeta, **extra):
    """(cuántas corrieron, si pasaron todas, la salida)."""
    codigo, salida = correr([python, "-m", "unittest", "discover", "-s", "pruebas"], carpeta, **extra)
    cuantas = re.search(r"^Ran (\d+) test", salida, re.M)
    return int(cuantas[1]) if cuantas else 0, codigo == 0, salida


def ultimo(texto):
    renglones = [r for r in texto.strip().splitlines() if r.strip()]
    return "\n".join("      " + r for r in renglones[-6:])


def main(carpeta):
    for hoja in (sys.stdout, sys.stderr):
        hoja.reconfigure(encoding="utf-8", errors="replace")
    carpeta = Path(carpeta).resolve()
    for falta in ("requirements.txt", "presupuesto.py", "pruebas"):
        if not (carpeta / falta).exists():
            print(f"No encuentro {falta} en {carpeta}. ¿Es tu carpeta de trabajo?")
            return 2
    fallas = 0

    def decir(bien, texto, detalle=""):
        nonlocal fallas
        fallas += not bien
        print("bien " if bien else "FALLA", texto + ("\n" + ultimo(detalle) if detalle and not bien else ""),
              flush=True)

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t).resolve()
        # Solo los archivos de texto: así pip no encuentra otros paquetes que los que se le dan.
        pedido = tmp / "pedido"
        pedido.mkdir()
        for archivo in carpeta.glob("*.txt"):
            shutil.copy(archivo, pedido)
        entorno = tmp / "entorno"
        codigo, salida = correr([sys.executable, "-m", "venv", entorno], tmp)
        if codigo:
            print("No pude crear un entorno virtual:\n" + ultimo(salida))
            return 2
        python = entorno / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        pip = [python, "-m", "pip"]
        opciones = ["--no-index", "--require-hashes", "-r", "requirements.txt"]

        print("== El archivo de versiones")
        codigo, salida = correr([*pip, "install", *opciones, "--find-links", PAQUETES], pedido)
        instalado = codigo == 0
        decir(instalado, "con --require-hashes se instala desde los paquetes revisados", salida)
        if instalado:
            _, lista = correr([*pip, "list", "--format", "json"], tmp)
            versiones = {p["name"].replace("_", "-"): p["version"] for p in json.loads(lista[lista.index("["):])}
            faltan = [n for n in NECESARIOS if n not in versiones]
            decir(not faltan, "están los cuatro paquetes que usa la aplicación", "faltan: " + ", ".join(faltan))
            quedo = versiones.get("taller-plantillas", "ninguna")
            decir(quedo == "2.3.1", "taller-plantillas quedó en la versión corregida", f"quedó: {quedo}")
            for original in sorted(PAQUETES.glob("*.whl")):
                nombre, version = original.name.split("-")[:2]
                nombre = nombre.replace("_", "-")
                if versiones.get(nombre) != version:
                    continue
                espejo = tmp / f"espejo-{nombre}"
                shutil.copytree(PAQUETES, espejo)
                cambiar_wheel(original, espejo / original.name)
                codigo, salida = correr([*pip, "download", *opciones, "--find-links", espejo,
                                         "-d", tmp / f"bajada-{nombre}"], pedido)
                decir(codigo != 0 and "DO NOT MATCH" in salida,
                      f"si cambian {nombre} sin cambiarle la versión, pip lo rechaza", salida)
            # El paquete cambiado de la práctica, por si su hash quedó en la lista.
            codigo, salida = correr([*pip, "download", *opciones, "--find-links", LAB / "inicial" / "espejo",
                                     "-d", tmp / "bajada-espejo"], pedido)
            decir(codigo != 0 and "DO NOT MATCH" in salida, "el paquete cambiado del espejo se rechaza", salida)

        print("== La aplicación y tus pruebas")
        if not instalado or faltan:
            decir(False, "no se pueden correr hasta que se instalen los cuatro paquetes")
        else:
            copia = tmp / "copia"
            copia.mkdir()
            for nombre in ("pruebas", "datos"):
                if (carpeta / nombre).is_dir():
                    shutil.copytree(carpeta / nombre, copia / nombre, ignore=shutil.ignore_patterns("__pycache__"))
            for archivo in carpeta.glob("*.py"):
                shutil.copy(archivo, copia)

            def hoja(nota, *resto):
                (tmp / "caso.json").write_text(json.dumps({**CASO, "nota": nota}), encoding="utf-8")
                return correr([python, "presupuesto.py", tmp / "caso.json", *resto], copia)[1]

            comun = hoja("Llamar antes")
            decir(all(x in comun for x in ("Bruno Paz", "Llamar antes", TOTAL, "23/03/2027"))
                  and SECRETO not in comun, "el presupuesto común sale como antes", comun)
            interna = hoja("Llamar antes", "--interna")
            decir(SECRETO in interna and TOTAL in interna, "la hoja interna sale como antes", interna)
            rara = hoja("¿Y {repuesto}?")
            decir(TOTAL in rara and SECRETO not in rara,
                  "una nota con {repuesto} no muestra lo que paga el taller", rara)

            cuantas, pasan, salida = pruebas(python, copia)
            decir(pasan and cuantas > 0, f"con tus versiones pasan tus {cuantas} pruebas", salida)
            # La falla del aviso A de vuelta, con el número de la versión corregida:
            # tiene que notarla una prueba que mire lo que hace la aplicación.
            con_falla = tmp / "con-falla"
            with zipfile.ZipFile(PAQUETES / "taller_plantillas-2.3.1-py3-none-any.whl") as z:
                z.extractall(con_falla)
            with zipfile.ZipFile(PAQUETES / "taller_plantillas-2.3.0-py3-none-any.whl") as z:
                z.extract("taller_plantillas.py", con_falla)
            _, pasan_igual, _ = pruebas(python, copia, PYTHONPATH=str(con_falla))
            if pasan and cuantas:
                decir(not pasan_igual, "si vuelve la falla del aviso A, " + (
                    "ninguna prueba se entera" if pasan_igual else "falla al menos una"))
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
