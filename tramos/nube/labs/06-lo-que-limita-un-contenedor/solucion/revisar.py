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
        elif es_del_sistema(origen):
            hallazgos.append("carpeta")

    if config["NetworkMode"] == "host":
        hallazgos.append("red")

    if config["Privileged"]:
        hallazgos.append("privilegiado")

    if config["CapAdd"]:
        hallazgos.append("capability")

    if "seccomp=unconfined" in config["SecurityOpt"]:
        hallazgos.append("filtro")

    if config["Memory"] == 0:
        hallazgos.append("memoria")

    return hallazgos
