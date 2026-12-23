# El programa de la base: decide si acepta una ficha. Completá el paso que falta.
import sys

from formato import firma_pasa, firmar_v1, firmar_v2, las_publicas, leer_claves


def recibir(ficha, publicas, permitidas):
    """Devuelve "acepta" o el motivo del rechazo: "version" o "firma".

    permitidas es el conjunto de versiones que la base admite hoy: {1, 2} o {2}.
    """
    # 1. COMPLETAR: si la versión de la ficha no está en permitidas, devolver "version".

    # 2. La firma, con el algoritmo de esa versión. Este paso ya está.
    if not firma_pasa(ficha, publicas):
        return "firma"

    return "acepta"


def mensajes(privadas):
    """Seis mensajes de prueba."""
    nueva = firmar_v2(privadas[2], "ficha 6: vértebra, cuadrícula B6, capa 3")
    vieja = firmar_v1(privadas[1], "ficha 7: diente, cuadrícula B7, capa 3")
    # DEMOSTRACIÓN INSEGURA. Acá se supone que alguien ajeno ya puede fabricar firmas de la
    # versión 1. Para mostrarlo, usamos la clave de prueba: nadie rompió ningún algoritmo.
    falsa = firmar_v1(privadas[1], "ficha 8: cráneo, cuadrícula Z9, capa 1")
    return [
        ("1 nueva, en versión 2", nueva),
        ("2 de la tablet vieja, en versión 1", vieja),
        ("3 falsa, en versión 1", falsa),
        ("4 la falsa, marcada como versión 2", dict(falsa, version=2)),
        ("5 la nueva, marcada como versión 1", dict(nueva, version=1)),
        ("6 la nueva, marcada como versión 3", dict(nueva, version=3)),
    ]


if __name__ == "__main__":
    permitidas = {1, 2}
    if sys.argv[1:] == ["--solo-2"]:
        permitidas = {2}
    elif sys.argv[1:]:
        sys.exit("No conozco la opción " + " ".join(sys.argv[1:]))
    privadas = leer_claves()
    publicas = las_publicas(privadas)
    print("Versiones permitidas:", sorted(permitidas))
    for nombre, ficha in mensajes(privadas):
        print(nombre.ljust(36), recibir(ficha, publicas, permitidas))
