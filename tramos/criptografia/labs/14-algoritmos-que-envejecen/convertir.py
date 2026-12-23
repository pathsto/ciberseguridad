# Pasa las fichas del archivo de la versión 1 a la 2. Completá el paso que falta.
import os

from formato import NUEVO, VIEJO, firma_pasa, firmar_v2, guardar_ficha, las_publicas, leer_claves, leer_ficha


def convertir(ficha, publicas, privada_v2):
    """Recibe una ficha en versión 1. Devuelve la misma ficha en versión 2, o None si no hay que convertirla."""
    # 1. COMPLETAR: si la firma de la ficha no pasa, devolver None.

    # 2. Firmar los mismos datos con la clave de la versión 2. Este paso ya está.
    return firmar_v2(privada_v2, ficha["datos"])


def resultado(ficha, publicas):
    return "PASA" if firma_pasa(ficha, publicas) else "NO PASA"


if __name__ == "__main__":
    privadas = leer_claves()
    publicas = las_publicas(privadas)
    for nombre in sorted(os.listdir(VIEJO)):
        vieja = leer_ficha(VIEJO, nombre)
        nueva = convertir(vieja, publicas, privadas[2])
        renglon = nombre + "  versión 1: " + resultado(vieja, publicas).ljust(9)
        destino = os.path.join(NUEVO, nombre)
        if nueva is None:
            if os.path.exists(destino):
                os.remove(destino)  # la dejó una corrida anterior; la original sigue en archivo-v1
            print(renglon + "no se convirtió")
        else:
            guardar_ficha(NUEVO, nombre, nueva)
            print(renglon + "versión 2: " + resultado(nueva, publicas))
