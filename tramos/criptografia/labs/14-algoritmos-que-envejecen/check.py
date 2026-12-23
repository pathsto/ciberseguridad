# Prueba tu recibir.py y tu convertir.py con fichas nuevas. Dice qué caso revisar, no cómo corregirlo.
import secrets
import sys

from formato import crear_claves, firma_pasa, firmar_v1, firmar_v2, las_publicas

try:
    from recibir import recibir
except Exception as error:
    sys.exit(f"No pude leer recibir.py: {type(error).__name__}: {error}")
try:
    from convertir import convertir
except Exception as error:
    sys.exit(f"No pude leer convertir.py: {type(error).__name__}: {error}")

privadas, ajenas = crear_claves(), crear_claves()
publicas = las_publicas(privadas)
fallas = total = 0


def anotar(nombre, bien, dio):
    global fallas, total
    total += 1
    if bien:
        print("bien    ", nombre)
    else:
        fallas += 1
        print("REVISAR ", nombre + ". Tu programa devolvió:", dio)


def intentar(funcion, *datos):
    try:
        return funcion(*datos)
    except Exception as error:
        return f"un error, {type(error).__name__}: {error}"


def datos():
    return f"ficha {100 + secrets.randbelow(900)}: diente, capa {1 + secrets.randbelow(8)}"


v1, v2 = firmar_v1(privadas[1], datos()), firmar_v2(privadas[2], datos())
print("== recibir.py")
for nombre, ficha, permitidas, esperado in [
    ("una v2, con las dos permitidas", v2, {1, 2}, ["acepta"]),
    ("una v1, con las dos permitidas", v1, {1, 2}, ["acepta"]),
    ("una v2, con solo la 2 permitida", v2, {2}, ["acepta"]),
    ("una v1 con la firma en orden, con solo la 2 permitida", v1, {2}, ["version"]),
    ("una v2 con la firma en orden, con solo la 1 permitida", v2, {1}, ["version"]),
    ("una v2 cambiada después de firmar", dict(v2, datos=v2["datos"] + "0"), {2}, ["firma"]),
    ("una v1 cambiada después de firmar", dict(v1, datos=v1["datos"] + "0"), {1, 2}, ["firma"]),
    ("una v1 marcada como v2", dict(v1, version=2), {2}, ["firma"]),
    # En estas dos fallan las dos cosas: vale cualquiera de los dos motivos.
    ("una v2 marcada como v1, con solo la 2 permitida", dict(v2, version=1), {2}, ["version", "firma"]),
    ("una versión que no existe", dict(v2, version=3), {1, 2}, ["version", "firma"]),
]:
    dio = intentar(recibir, dict(ficha), publicas, set(permitidas))
    anotar(nombre, dio in esperado, dio)

print("== convertir.py")
dio = intentar(convertir, dict(v1), publicas, privadas[2])
bien = isinstance(dio, dict) and dio.get("version") == 2 and dio.get("datos") == v1["datos"] and firma_pasa(dio, publicas)
anotar("una v1 con la firma en orden se convierte", bien, dio if not isinstance(dio, dict) else "una ficha que no sirve")
for nombre, ficha in [
    ("una v1 cambiada después de firmar no se convierte", dict(v1, datos=v1["datos"] + "0")),
    ("una v1 firmada con otra clave no se convierte", firmar_v1(ajenas[1], datos())),
]:
    dio = intentar(convertir, ficha, publicas, privadas[2])
    anotar(nombre, dio is None, "una ficha convertida" if isinstance(dio, dict) else dio)

if fallas:
    sys.exit(f"Casos para revisar: {fallas} de {total}")
print("Todo coincide:", total, "casos")
