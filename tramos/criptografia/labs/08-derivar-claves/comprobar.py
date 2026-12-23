"""Prueba la función derivar de tu copia de tren.py.

Usa secretos distintos en cada corrida. No muestra la solución: dice qué
prueba no pasó. Mira también de qué llamadas a HKDF salió cada clave.

Uso: comprobar.py [ARCHIVO]    si no decís cuál, trabajo/tren.py
"""
import os
import runpy
import sys

from cryptography.hazmat.primitives.kdf import hkdf

USOS = ("pasajeros", "caldera")
llamadas = []


def espiar(original):
    """Devuelve una clase igual a la original que anota cada derivación."""
    class Espia:
        def __init__(self, algorithm, length, *resto, **datos):
            self.motor = original(algorithm, length, *resto, **datos)
            self.info = datos.get("info", resto[-1] if resto else None) or b""

        def derive(self, key_material):
            salida = self.motor.derive(key_material)
            llamadas.append({"entrada": bytes(key_material), "info": bytes(self.info), "salida": salida})
            return salida

        def __getattr__(self, nombre):
            return getattr(self.motor, nombre)

    return Espia


def revisar(derivar):
    """Devuelve la lista de pruebas (nombre, si pasó, qué mirar) y un aviso o None."""
    secreto = os.urandom(32)
    claves, origen = {}, {}
    for uso in USOS:
        llamadas.clear()
        try:
            claves[uso] = derivar(secreto, uso)
        except Exception as error:
            sys.exit(f"derivar falló con {type(error).__name__}: {error}")
        if not isinstance(claves[uso], bytes) or len(claves[uso]) != 32:
            sys.exit("derivar tiene que devolver 32 bytes. ¿Falta el return? ¿Qué pusiste en length?")
        # De qué derivación hecha con el secreto salió esta clave, entera o como parte.
        origen[uso] = [una for una in llamadas if una["entrada"] == secreto and claves[uso] in una["salida"]]

    una, otra = (claves[uso] for uso in USOS)
    pruebas = [
        ("ninguna clave es el secreto", secreto not in (una, otra),
         "Quien se lleva esa clave se lleva el secreto, y con él todas las demás."),
        ("cada uso tiene su clave", una != otra,
         "Las dos claves son iguales. ¿Dónde usa derivar el dato «uso»?"),
        ("mismo secreto y mismo uso, misma clave", all(derivar(secreto, uso) == claves[uso] for uso in USOS),
         "Cambia en cada llamada: mañana no podrías volver a abrir la planilla. ¿Qué parte es al azar?"),
        ("otro secreto, otra clave", all(derivar(os.urandom(32), uso) != claves[uso] for uso in USOS),
         "La clave no depende del secreto: cualquiera que tenga el programa la calcula."),
        ("cada clave sale del secreto con HKDF", all(origen.values()),
         "No encuentro una llamada a HKDF que reciba el secreto y dé esa clave. "
         "Hay otras maneras de separar claves, pero este programa no puede comprobarlas."),
    ]
    infos = {uso: {una["info"] for una in origen[uso]} for uso in USOS}
    # Tampoco puede haber una parte: busca cualquier trozo de 8 bytes, tal cual o en hexadecimal.
    trozos = [secreto[i:i + 8] for i in range(25)]
    a_la_vista = not any(trozo in info or trozo.hex().encode() in info
                         for trozo in trozos for info in infos["pasajeros"] | infos["caldera"])
    pruebas.append(("el secreto no está en info", a_la_vista,
                    "info va a la vista: no puede llevar el secreto, ni una parte."))
    aviso = None
    if una != otra and all(origen.values()) and infos["pasajeros"] & infos["caldera"]:
        aviso = ("Aviso: las claves están separadas, pero info es igual en las dos. "
                 "Falta practicar lo que pide la consigna: que cambie info y nada más.")
    return pruebas, aviso


if __name__ == "__main__":
    archivo = sys.argv[1] if len(sys.argv) > 1 else os.path.join("trabajo", "tren.py")
    if not os.path.exists(archivo):
        sys.exit(f"No encuentro {archivo}. Copiá tren.py a la carpeta trabajo.")
    hkdf.HKDF = espiar(hkdf.HKDF)
    hkdf.HKDFExpand = espiar(hkdf.HKDFExpand)
    pruebas, aviso = revisar(runpy.run_path(archivo)["derivar"])
    fallas = 0
    for nombre, paso, pista in pruebas:
        print("bien   " if paso else "REVISAR", nombre)
        if not paso:
            fallas += 1
            print("        ", pista)
    if fallas:
        sys.exit(1)
    if aviso:
        print(aviso)
    print("Todo pasa.")
