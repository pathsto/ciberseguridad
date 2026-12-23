"""Prueba la función recuperar de tu copia, con avisos distintos en cada corrida.

No hace falta la biblioteca cryptography. No muestra la solución: dice qué prueba no pasó.

Uso: comprobar.py [ARCHIVO]    si no decís cuál, trabajo/recuperar.py
"""
import os
import random
import runpy
import sys

LUGARES = ["la pared norte", "el molino viejo", "la cantera", "el puente", "la torre del agua"]


def mezclar(datos, secuencia):
    return bytes(uno ^ otro for uno, otro in zip(datos, secuencia))


def revisar(recuperar):
    """Devuelve la lista de pruebas: (nombre, si pasó, qué mirar)."""
    secuencia = os.urandom(200)
    secreto = f"puesto {random.randint(1, 9)}: nido en {random.choice(LUGARES)}, {random.randint(2, 5)} huevos".encode()
    largo = f"puesto {random.randint(1, 9)}: prueba {random.randint(1000, 9999)}, todo en orden, sin nada para contar hoy".encode()
    corto = largo[:random.randint(12, 18)]

    def probar(conocido, cola_1=b"", cola_2=b""):
        try:
            dio = recuperar(mezclar(conocido, secuencia) + cola_1, mezclar(secreto, secuencia) + cola_2, conocido)
        except Exception as error:
            return f"{type(error).__name__}: {error}"
        return bytes(dio) if isinstance(dio, (bytes, bytearray)) else dio

    entero = probar(largo)
    if entero is None:
        sys.exit("recuperar devuelve None: falta completarla, o falta el return.")
    parte = probar(corto)
    con_tag = probar(corto, os.urandom(16), os.urandom(16))
    pista = "Escribí en papel qué queda al combinar los dos cifrados, y qué falta sacar."
    return [
        ("recupera el aviso entero si el conocido es más largo", entero == secreto, f"Dio {entero!r}. {pista}"),
        ("con uno conocido corto, recupera hasta ahí", parte == secreto[:len(corto)], f"Dio {parte!r}. {pista}"),
        ("sirve también con los 16 bytes del tag al final", con_tag == secreto[:len(corto)], f"Dio {con_tag!r}. {pista}"),
    ]


if __name__ == "__main__":
    archivo = sys.argv[1] if len(sys.argv) > 1 else os.path.join("trabajo", "recuperar.py")
    if not os.path.exists(archivo):
        sys.exit(f"No encuentro {archivo}. Copiá recuperar.py a la carpeta trabajo.")
    fallas = 0
    for nombre, paso, pista in revisar(runpy.run_path(archivo)["recuperar"]):
        print("bien   " if paso else "REVISAR", nombre)
        if not paso:
            fallas += 1
            print("        ", pista)
    if fallas:
        sys.exit(1)
    print("Todo pasa.")
