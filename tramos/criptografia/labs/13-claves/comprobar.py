"""Prueba las tres funciones que completaste en trabajo/claves.py.

Usa claves y textos distintos en cada corrida, y mira con qué clave se cifró cada
cosa. No muestra la solución: dice qué prueba no pasó. No toca tu depósito.

Uso: comprobar.py [ARCHIVO]    si no decís cuál, trabajo/claves.py
"""
import copy
import os
import runpy
import secrets
import sys

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

NOMBRES = ["norte", "sur", "lomada", "encinar", "orilla", "cañada"]


class Espia:
    """Se usa en lugar de AESGCM: hace lo mismo y anota qué cifró cada clave."""
    cifrados = []

    def __init__(self, clave):
        self.clave, self.motor = bytes(clave), AESGCM(clave)

    @staticmethod
    def generate_key(bit_length):
        return AESGCM.generate_key(bit_length=bit_length)

    def encrypt(self, nonce, datos, asociados):
        Espia.cifrados.append((self.clave, bytes(nonce), bytes(datos)))
        return self.motor.encrypt(nonce, datos, asociados)

    def decrypt(self, nonce, datos, asociados):
        return self.motor.decrypt(nonce, datos, asociados)


class Falla(Exception):
    """Una prueba que no pasó, con la pista para mirar."""


def pedir(condicion, pista):
    if not condicion:
        raise Falla(pista)


def quien_cifro(datos):
    """La última clave con la que se cifraron esos bytes, o None."""
    return next((clave for clave, _, uno in reversed(Espia.cifrados) if uno == datos), None)


def intentar(funcion, *datos):
    """Devuelve el resultado, o None si se rechaza con InvalidTag."""
    try:
        return funcion(*datos)
    except InvalidTag:
        return None


def pedir_ficha(ficha, id_maestra, funcion):
    pedir(isinstance(ficha, dict) and isinstance(ficha.get("envuelta"), bytes),
          f"{funcion} tiene que devolver una ficha con «maestra» y «envuelta». ¿Falta completar o falta el return?")
    pedir(ficha.get("maestra") == id_maestra,
          f"La ficha dice que la maestra es {ficha.get('maestra')!r} y se usó {id_maestra!r}.")


def pedir_par(par, id_maestra, funcion):
    pedir(isinstance(par, tuple) and len(par) == 2 and isinstance(par[0], bytes),
          f"{funcion} tiene que devolver una caja y una ficha, en ese orden. ¿Falta completar o falta el return?")
    pedir_ficha(par[1], id_maestra, funcion)


def a_la_vista(secreto, caja, ficha):
    escrito = caja + repr(ficha).encode() + b"".join(v for v in ficha.values() if isinstance(v, bytes))
    return secreto in escrito or secreto.hex().encode() in escrito


def pedir_guardado(maestra, texto, caja, ficha):
    """Mira cómo se cifró un archivo. Devuelve su clave de datos."""
    clave = quien_cifro(texto.encode())
    pedir(clave is not None, "No encuentro el texto cifrado con la función cifrar.")
    pedir(clave != maestra, "El texto se cifró con la maestra. ¿Qué clave es solo de ese archivo?")
    pedir(quien_cifro(clave) is not None, "No encuentro la clave de datos cifrada. ¿Qué va en «envuelta»?")
    pedir(quien_cifro(clave) == maestra, "La clave de datos no se cifró con la maestra.")
    pedir(not a_la_vista(clave, caja, ficha), "La clave de datos quedó sin cifrar, a la vista.")
    pedir(not a_la_vista(texto.encode(), caja, ficha), "El texto quedó sin cifrar, a la vista.")
    return clave


def revisar(codigo):
    """Corre las pruebas en orden. Devuelve (nombre, pista), con pista vacía si pasó."""
    vieja, nueva = AESGCM.generate_key(bit_length=256), AESGCM.generate_key(bit_length=256)
    una, otra = secrets.SystemRandom().sample(NOMBRES, 2)
    textos = {nombre: f"cosecha {secrets.randbelow(900) + 100} g; señal {secrets.token_hex(4)}" for nombre in (una, otra)}
    guardar, abrir = codigo["guardar"], codigo["abrir"]
    estado = {}

    def cada_uno_abre():
        for nombre, texto in textos.items():
            par = guardar(vieja, "m7", nombre, texto)
            pedir_par(par, "m7", "guardar")
            estado[nombre] = par
            estado["clave de " + nombre] = pedir_guardado(vieja, texto, *par)
            pedir(intentar(abrir, vieja, nombre, *copy.deepcopy(par)) == texto,
                  "abrir no devolvió el texto guardado. ¿El nombre es el mismo al cifrar y al abrir?")

    def una_clave_por_archivo():
        pedir(estado["clave de " + una] != estado["clave de " + otra], "Dos archivos usan la misma clave de datos.")
        pedir(intentar(abrir, vieja, una, *copy.deepcopy(estado[otra])) is None,
              "Un archivo abrió con el nombre de otro. ¿Qué nombre se pasó al cifrar?")

    def maestra_nueva():
        for nombre, texto in textos.items():
            caja, ficha = estado[nombre]
            otra_ficha = codigo["cambiar_maestra"](vieja, nueva, "m8", nombre, copy.deepcopy(ficha))
            pedir_ficha(otra_ficha, "m8", "cambiar_maestra")
            pedir(not a_la_vista(estado["clave de " + nombre], caja, otra_ficha), "La clave de datos quedó sin cifrar, a la vista.")
            pedir(intentar(abrir, nueva, nombre, caja, copy.deepcopy(otra_ficha)) == texto,
                  "Con la ficha nueva y la maestra nueva, la caja de siempre no abre. ¿La clave de datos es la misma?")
            pedir(intentar(abrir, vieja, nombre, caja, copy.deepcopy(otra_ficha)) is None,
                  "La ficha nueva todavía abre con la maestra vieja.")
            estado["ficha nueva de " + nombre] = otra_ficha

    def datos_nuevos():
        nombre, texto = una, textos[una]
        caja, ficha = estado[nombre][0], estado["ficha nueva de " + nombre]
        robada = estado["clave de " + nombre]
        par = codigo["cambiar_clave_de_datos"](nueva, "m8", nombre, caja, copy.deepcopy(ficha))
        pedir_par(par, "m8", "cambiar_clave_de_datos")
        pedir(par[0] != caja, "La caja es la misma de antes: quien copió la clave de datos la sigue abriendo.")
        clave = pedir_guardado(nueva, texto, *par)
        pedir(clave != robada, "La clave de datos es la misma de antes: quien la copió abre también la caja nueva.")
        pedir(intentar(abrir, nueva, nombre, *copy.deepcopy(par)) == texto, "La caja nueva no abre, o no trae el mismo texto.")

    def nonces():
        usados = [(clave, nonce) for clave, nonce, _ in Espia.cifrados]
        pedir(len(usados) == len(set(usados)), "Se repitió un nonce con la misma clave.")

    pruebas = [
        ("parte 2: cada archivo abre, con su clave de datos envuelta", cada_uno_abre),
        ("parte 2: los archivos no comparten clave ni se confunden", una_clave_por_archivo),
        ("parte 3: con la maestra nueva abre la misma caja", maestra_nueva),
        ("parte 4: la clave de datos copiada no abre la caja nueva", datos_nuevos),
        ("ningún nonce se repite con la misma clave", nonces),
    ]
    for nombre, prueba in pruebas:
        try:
            prueba()
        except Falla as falla:
            yield nombre, str(falla)
            return
        except Exception as error:
            yield nombre, f"Se cortó con {type(error).__name__}: {error}"
            return
        yield nombre, ""


if __name__ == "__main__":
    archivo = sys.argv[1] if len(sys.argv) > 1 else os.path.join("trabajo", "claves.py")
    if not os.path.exists(archivo):
        sys.exit(f"No encuentro {archivo}. Copiá claves.py a la carpeta trabajo.")
    codigo = runpy.run_path(archivo)
    # Las funciones de la copia buscan AESGCM en su propio módulo: ahí va el espía.
    codigo["cifrar"].__globals__["AESGCM"] = Espia
    for nombre, pista in revisar(codigo):
        print("REVISAR" if pista else "bien   ", nombre)
        if pista:
            print("        ", pista)
            sys.exit("Corregí eso y volvé a correrlo: las pruebas que siguen dependen de esta.")
    print("Todo pasa.")
