"""Prueba tus pruebas y tu programa. No muestra la solución: dice qué no pasó.

Uso: comprobar.py pruebas [CARPETA]     corre tu pruebas.py contra programas armados
     comprobar.py programa [CARPETA]    revisa tu copias.py
     comprobar.py [CARPETA]             las dos cosas. Si no decís cuál, trabajo

Trabaja sobre copias en una carpeta temporal: no toca tus archivos ni tu clave.
"""
import json
import os
import random
import runpy
import shutil
import subprocess
import sys
import tempfile
import time

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id

import mantenimiento
import publicados

FECHA = "2026-11-03"
FALLAS = {
    "nonce": "el nonce repetido",
    "error": "el error de verificación ignorado",
    "codigo": "el código hecho con random",
    "frase": "la frase usada como clave",
}


def escribir(carpeta, nombre, texto):
    with open(os.path.join(carpeta, nombre), "w", encoding="utf-8") as archivo:
        archivo.write(texto)


def correr(carpeta, *pedido):
    return subprocess.run([sys.executable, "-B", *pedido], cwd=carpeta, timeout=120,
                          capture_output=True, text=True, encoding="utf-8", errors="replace",
                          env={**os.environ, "PYTHONIOENCODING": "utf-8"})


def revisar_pruebas(origen):
    """Corre las pruebas de quien estudia contra un programa bueno y contra otros con una sola falla."""
    def pasan(variante):
        with tempfile.TemporaryDirectory() as carpeta:
            shutil.copy(os.path.join(origen, "pruebas.py"), carpeta)
            escribir(carpeta, "copias.py", mantenimiento.programa(variante))
            escribir(carpeta, "clave.txt", os.urandom(32).hex() + "\n")
            escribir(carpeta, "cuaderno.txt", mantenimiento.leer("cuaderno.txt"))
            return correr(carpeta, "pruebas.py")

    limpio = pasan("resuelto")
    yield ("tus pruebas pasan con un programa sin las cinco fallas", limpio.returncode == 0,
           "Alguna falla con un programa bueno:\n" + (limpio.stdout + limpio.stderr)[-600:])
    for falla, nombre in FALLAS.items():
        nota = limpio.returncode == 0 and pasan(f"solo-{falla}").returncode != 0
        yield (f"tus pruebas notan {nombre}", nota,
               "Le puse solo esa falla a un programa bueno y tus pruebas pasan igual."
               if limpio.returncode == 0 else "Primero, tus pruebas tienen que pasar con el programa bueno.")
    if limpio.returncode == 0:
        for variante, nombre in (("solo-clave", "la clave escrita en el código"),
                                 ("frase-sha", "una frase pasada por SHA-256, con salt")):
            nota = pasan(variante).returncode != 0
            print(f"dato    {nombre}: tus pruebas {'la notan' if nota else 'no la notan'}")


def corta(funcion, *datos):
    """True si la función termina con un error en lugar de devolver algo."""
    try:
        funcion(*datos)
    except (Exception, SystemExit):
        return True
    return False


def abre(funcion, *datos):
    """Lo que devuelve, o el error como texto."""
    try:
        return funcion(*datos)
    except (Exception, SystemExit) as error:
        return f"{type(error).__name__}: {error}"


def alterar(copia, campo, lugar):
    dato = bytearray.fromhex(copia[campo])
    dato[lugar] ^= 1
    return {**copia, campo: dato.hex()}


def cuanto_tarda(funcion):
    tiempos = []
    for _ in range(3):
        antes = time.perf_counter()
        funcion()
        tiempos.append(time.perf_counter() - antes)
    return min(tiempos)


def revisar_programa(origen):
    with tempfile.TemporaryDirectory() as carpeta:
        shutil.copy(os.path.join(origen, "copias.py"), carpeta)
        clave_nueva = os.urandom(32)
        cuaderno = f"colada {random.randrange(100, 999)}; reparación; 12 kg\n"
        escribir(carpeta, "clave.txt", clave_nueva.hex() + "\n")
        escribir(carpeta, "cuaderno.txt", cuaderno)
        archivo = os.path.join(carpeta, "copias.py")
        codigo = runpy.run_path(archivo)
        faltan = {"leer_clave", "cifrar", "abrir", "cifrar_con_frase", "abrir_con_frase", "nuevo_codigo"} - set(codigo)
        if faltan:
            sys.exit(f"En copias.py faltan estas funciones, con el mismo nombre: {', '.join(sorted(faltan))}")
        cifrar, abrir = codigo["cifrar"], codigo["abrir"]
        con_frase, abrir_con_frase = codigo["cifrar_con_frase"], codigo["abrir_con_frase"]

        clave, otra = os.urandom(32), os.urandom(32)
        texto, frase = "colada 77; prueba ñ", "una frase de prueba " + os.urandom(2).hex()
        copia = cifrar(clave, texto, FECHA)
        larga = con_frase(frase, texto, FECHA)
        bien = abre(abrir, clave, copia, FECHA) == texto and abre(abrir_con_frase, frase, larga, FECHA) == texto
        yield ("cada copia intacta abre", bien,
               f"Dio: {abre(abrir, clave, copia, FECHA)!r} y {abre(abrir_con_frase, frase, larga, FECHA)!r}")

        nonces = [cifrar(clave, texto, FECHA)["nonce"] for _ in range(50)]
        yield ("cada cifrado usa un nonce nuevo", len(set(nonces)) == 50,
               f"Nonces distintos en 50 cifrados: {len(set(nonces))}. ¿Dónde y cuándo se elige?")

        malas = [(clave, alterar(copia, "cifrado", 0), FECHA), (clave, alterar(copia, "cifrado", -1), FECHA),
                 (clave, alterar(copia, "nonce", 0), FECHA), (clave, copia, "2026-11-04"), (otra, copia, FECHA)]
        cortes = sum(corta(abrir, *mala) for mala in malas)
        cortes += corta(abrir_con_frase, frase + "x", larga, FECHA)
        yield ("abrir corta con un error si algo no coincide", bien and cortes == 6,
               f"De 6 aperturas que no coinciden, cortó en {cortes}. Tiene que lanzar una excepción, no devolver algo.")

        sano = correr(carpeta, "copias.py", "guardar", FECHA)
        guardada = os.path.join(carpeta, f"copia-{FECHA}.json")
        vuelve = queda = False
        if sano.returncode == 0 and os.path.exists(guardada):
            escribir(carpeta, "cuaderno.txt", "otra cosa\n")
            correr(carpeta, "copias.py", "restaurar", FECHA)
            vuelve = leer(carpeta, "cuaderno.txt") == cuaderno
            with open(guardada, encoding="utf-8") as abierto:
                alterada = alterar(json.load(abierto), "cifrado", 0)
            escribir(carpeta, f"copia-{FECHA}.json", json.dumps(alterada))
            escribir(carpeta, "cuaderno.txt", "lo de hoy\n")
            correr(carpeta, "copias.py", "restaurar", FECHA)
            queda = leer(carpeta, "cuaderno.txt") == "lo de hoy\n"
        yield ("restaurar trae de vuelta una copia sana", vuelve,
               "guardar y después restaurar no dejó el mismo cuaderno.\n" + sano.stderr[-300:])
        yield ("restaurar no toca el cuaderno si la copia fue alterada", vuelve and queda,
               "El cuaderno cambió con una copia alterada, o la prueba anterior no pasó.")

        antes = random.getstate()
        random.seed(7)
        uno = codigo["nuevo_codigo"]()
        random.seed(7)
        marca = random.getstate()
        dos = codigo["nuevo_codigo"]()
        usa = random.getstate() != marca
        random.setstate(antes)
        yield ("el código no sale de random", uno != dos and not usa and len(uno) >= 22,
               "Con la misma semilla sale el mismo código, sigue usando random o es muy corto.")

        relleno = frase.encode().ljust(32, b"0")[:32]
        directo = not corta(AESGCM(relleno).decrypt, bytes.fromhex(larga["nonce"]),
                            bytes.fromhex(larga["cifrado"]), FECHA.encode())
        gemela = con_frase(frase, texto, FECHA)
        sueltos = [campo for campo in larga if campo not in ("nonce", "cifrado") and larga[campo] != gemela.get(campo)]
        minimo = cuanto_tarda(lambda: Argon2id(salt=os.urandom(16), length=32, iterations=2, lanes=1,
                                               memory_cost=19456).derive(b"x"))
        lenta = cuanto_tarda(lambda: con_frase(frase, texto, FECHA)) > minimo / 10
        pista = ("La frase, completada con ceros, todavía abre la copia." if directo else
                 "No veo en la copia un salt que cambie cada vez." if not sueltos else
                 "Es demasiado rápida para una frase: ¿qué función la convierte en clave?")
        yield ("la frase pasa por una función lenta con salt", bien and not directo and bool(sueltos) and lenta, pista)

        escrito = leer(carpeta, "copias.py").lower()
        leida = abre(codigo["leer_clave"]) == clave_nueva
        os.remove(os.path.join(carpeta, "clave.txt"))
        sin_archivo = corta(runpy.run_path(archivo)["leer_clave"])
        yield ("la clave sale de clave.txt y no está en el código",
               leida and sin_archivo and mantenimiento.CLAVE_VIEJA not in escrito,
               "La clave vieja sigue escrita en copias.py." if mantenimiento.CLAVE_VIEJA in escrito else
               "leer_clave no devolvió los 32 bytes de clave.txt, o devuelve algo aunque el archivo falte.")

        aceptados, abiertos = publicados.contar(abrir)
        total = len(publicados.leer_casos())
        yield (f"rechaza los {total} casos de Wycheproof y abre sus controles", aceptados == 0 and abiertos == total,
               f"Aceptó {aceptados} alterados y abrió {abiertos} controles.")


def leer(carpeta, nombre):
    with open(os.path.join(carpeta, nombre), encoding="utf-8") as archivo:
        return archivo.read()


if __name__ == "__main__":
    pedido = sys.argv[1:]
    partes = [pedido.pop(0)] if pedido and pedido[0] in ("pruebas", "programa") else ["pruebas", "programa"]
    origen = pedido[0] if pedido else "trabajo"
    for parte in partes:
        nombre = {"pruebas": "pruebas.py", "programa": "copias.py"}[parte]
        if not os.path.exists(os.path.join(origen, nombre)):
            sys.exit(f"No encuentro {os.path.join(origen, nombre)}. Corré esto desde la carpeta del laboratorio.")
    fallas = 0
    for parte in partes:
        print(f"== {parte}")
        for nombre, paso, pista in {"pruebas": revisar_pruebas, "programa": revisar_programa}[parte](origen):
            print("bien   " if paso else "REVISAR", nombre)
            if not paso:
                fallas += 1
                print("        ", pista)
    if fallas:
        sys.exit(1)
    print("Todo pasa.")
