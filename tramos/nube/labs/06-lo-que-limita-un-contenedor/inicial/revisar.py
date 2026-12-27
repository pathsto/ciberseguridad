"""Señala qué límites perdió un contenedor. Es el único programa que se completa."""
from leer import SOCKETS, es_del_sistema, origen_de


def revisar(config):
    hallazgos = []

    # Hecho: la cuenta va antes de los dos puntos. Si nadie eligió una, es root.
    cuenta = config["User"].split(":")[0]
    if cuenta in ("", "0", "root"):
        hallazgos.append("root")

    for montaje in config["Binds"]:
        origen = origen_de(montaje)
        # Hecho: también cuenta si el montaje termina en :ro.
        if origen in SOCKETS:
            hallazgos.append("socket")
        # COMPLETAR 1. Si no es el socket y es_del_sistema(origen), agregá "carpeta".

    # COMPLETAR 2. "red": usa la red de la máquina.

    # COMPLETAR 3. "privilegiado": pide el modo privilegiado.

    # COMPLETAR 4. "capability": suma alguna, sea cual sea.

    # COMPLETAR 5. "filtro": apaga el filtro de llamadas al sistema.

    # COMPLETAR 6. "memoria": no tiene tope.

    return hallazgos
