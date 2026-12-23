"""Prueba las funciones guardar y abrir de tu copia de registros.py.

Usa claves, nombres y montos distintos en cada corrida. No muestra la solución:
dice qué prueba no pasó.

Uso: comprobar.py [ARCHIVO]    si no decís cuál, trabajo/registros.py
"""
import os
import random
import runpy
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

NOMBRES = ["Ilda", "Alda", "Tomasa", "Tomasina", "Remo", "Nemo", "Zulma", "Úrsula"]
AVISOS = []


def sin_datos(clave, persona, registro):
    """Abre sin datos asociados: si funciona, el registro no los usa."""
    return AESGCM(clave).decrypt(registro["nonce"], registro["cifrado"], None)


def intentar(abrir, clave, persona, registro):
    """Devuelve ('abre', texto), ('InvalidTag', None) o ('otro error', cuál)."""
    try:
        return "abre", abrir(clave, persona, registro)
    except InvalidTag:
        return "InvalidTag", None
    except Exception as error:
        return "otro error", f"{type(error).__name__}: {error}"


def cambiar_byte(registro, lugar):
    cifrado = bytearray(registro["cifrado"])
    cifrado[lugar] ^= 1
    return {**registro, "cifrado": bytes(cifrado)}


def revisar(guardar, abrir):
    """Devuelve la lista de pruebas: (nombre, si pasó, qué mirar)."""
    clave = AESGCM.generate_key(bit_length=256)
    una, otra = random.sample(NOMBRES, 2)
    monto_una, monto_otra = random.sample(range(1000, 9999), 2)
    texto_una = f"monto={monto_una} pesos"
    texto_otra = f"monto={monto_otra} pesos"
    try:
        de_una = guardar(clave, una, texto_una)
        de_otra = guardar(clave, otra, texto_otra)
    except Exception as error:
        sys.exit(f"guardar falló con {type(error).__name__}: {error}")
    for registro in (de_una, de_otra):
        if not isinstance(registro, dict) or not {"nonce", "cifrado"} <= set(registro):
            sys.exit("guardar tiene que devolver un diccionario con «nonce» y «cifrado». Podés agregar otros datos.")

    pruebas = []

    propios = [intentar(abrir, clave, una, de_una), intentar(abrir, clave, otra, de_otra)]
    bien = propios == [("abre", texto_una), ("abre", texto_otra)]
    pruebas.append(("cada registro abre en su lugar", bien,
                    f"Dio {propios[0]}. ¿guardar y abrir usan los mismos datos asociados?"))

    cambiados = [intentar(abrir, clave, una, de_otra), intentar(abrir, clave, otra, de_una)]
    # Lo mismo, pero dejando en su lugar cualquier etiqueta suelta: quien escribe en la carpeta puede hacerlo.
    cambiados += [
        intentar(abrir, clave, una, {**de_una, "nonce": de_otra["nonce"], "cifrado": de_otra["cifrado"]}),
        intentar(abrir, clave, otra, {**de_otra, "nonce": de_una["nonce"], "cifrado": de_una["cifrado"]}),
    ]
    formas = {forma for forma, _ in cambiados}
    textos = [texto for forma, texto in cambiados if forma == "abre"]
    if texto_una in textos or texto_otra in textos:
        pista = "Abrió el registro de otra persona. ¿Qué sabe abrir sobre a quién busca, y de dónde lo saca?"
    elif "abre" in formas:
        pista = "abrir devolvió algo en lugar de dejar pasar la excepción InvalidTag."
    else:
        pista = "Falló con otro error. Mirá primero la prueba de arriba."
    paso = formas == {"InvalidTag"} or (bien and "abre" not in formas)
    if paso and intentar(sin_datos, clave, una, de_una)[0] == "abre":
        AVISOS.append("Tu programa compara el nombre, y eso protege mientras no se olvide de comparar. "
                      "Falta practicar lo que pide la consigna: pasarlo en los datos asociados, para que rechace AES-GCM.")
    pruebas.append(("intercambiados, se rechazan los dos", paso, pista))

    alterados = [intentar(abrir, clave, una, cambiar_byte(de_una, lugar)) for lugar in (0, 6, -1)]
    pruebas.append(("con un byte cambiado, se rechaza", {forma for forma, _ in alterados} == {"InvalidTag"},
                    "abrir tiene que dejar pasar la excepción InvalidTag, sin devolver nada en su lugar."))

    repetido = guardar(clave, una, texto_una)
    pruebas.append(("cada cifrado usa un nonce nuevo", repetido["nonce"] != de_una["nonce"],
                    "Con la misma clave, el nonce no se puede repetir."))

    escrito = repr(de_una) + repr(list(de_una.values()))
    pruebas.append(("el monto no queda a la vista", str(monto_una) not in escrito,
                    "El monto aparece sin cifrar en el registro."))
    return pruebas


if __name__ == "__main__":
    archivo = sys.argv[1] if len(sys.argv) > 1 else os.path.join("trabajo", "registros.py")
    if not os.path.exists(archivo):
        sys.exit(f"No encuentro {archivo}. Copiá registros.py a la carpeta trabajo.")
    codigo = runpy.run_path(archivo)
    fallas = 0
    for nombre, paso, pista in revisar(codigo["guardar"], codigo["abrir"]):
        print("bien   " if paso else "REVISAR", nombre)
        if not paso:
            fallas += 1
            print("        ", pista)
    if fallas:
        sys.exit(1)
    print("Todo pasa.")
    for aviso in AVISOS:
        print("Aviso:", aviso)
