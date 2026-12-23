"""Comprueba las dos funciones de trabajo/busqueda.py con casos que cambian cada vez."""
import math
import random
import sys

from fabrica import con_secrets, con_semilla

try:
    from trabajo.busqueda import bits, buscar
except ModuleNotFoundError:
    print("Falta trabajo/busqueda.py: corré antes python3 preparar.py")
    sys.exit(2)

fallas = 0


def revisar(nombre, funcion, datos, correcto, ayuda):
    """Llama a la función con esos datos y dice bien o MAL."""
    global fallas
    try:
        bien = correcto(funcion(*datos))
    except Exception as error:
        bien = False
        if type(error) is not TypeError or "NoneType" not in str(error):
            ayuda = f"Python se detuvo con {type(error).__name__}: {error}"
    if bien:
        print("bien ", nombre)
    else:
        fallas += 1
        print("MAL  ", nombre + ".", ayuda)


desde = random.randrange(1_700_000_000, 1_800_000_000)
hasta = desde + random.randrange(300, 900)
medio = random.randrange(desde + 10, hasta - 10)
for nombre, semilla in (("buscar: una semilla del medio", medio),
                        ("buscar: la primera", desde),
                        ("buscar: la última", hasta)):
    esperado = (semilla, semilla - desde + 1)
    revisar(nombre, buscar, (con_semilla(semilla), desde, hasta), lambda r: r in (esperado, list(esperado)),
            "Tiene que devolver la semilla y los intentos, en ese orden, apenas la encuentra.")
revisar("buscar: un token que no está", buscar, (con_secrets(), desde, hasta),
        lambda r: r in ((None, hasta - desde + 1), [None, hasta - desde + 1]),
        "Tiene que probar todas las semillas y devolver None y cuántas probó.")

for _ in range(3):
    simbolos, largo = random.randrange(3, 90), random.randrange(3, 40)
    esperado = largo * math.log2(simbolos)
    revisar(f"bits: {largo} caracteres entre {simbolos} símbolos", bits, (simbolos, largo),
            lambda r: abs(r - esperado) < 0.06,
            "Contá primero cuántos códigos distintos hay y después pasalo a bits.")

print("Las dos funciones hacen lo que se pide." if not fallas else f"Para revisar: {fallas}")
sys.exit(1 if fallas else 0)
