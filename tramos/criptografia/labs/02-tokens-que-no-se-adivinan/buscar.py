"""Busca la semilla de un token propio, con la función de trabajo/busqueda.py.

Uso: python3 buscar.py segundos|milisegundos <token> <desde> <hasta>
<desde> y <hasta> van en segundos, y los dos entran en la búsqueda.
"""
import sys
import time

if len(sys.argv) != 5 or sys.argv[1] not in ("segundos", "milisegundos"):
    print(__doc__)
    sys.exit(2)

modo, token = sys.argv[1], sys.argv[2].strip().lower()
try:
    desde, hasta = int(sys.argv[3]), int(sys.argv[4])
except ValueError:
    print("<desde> y <hasta> tienen que ser números enteros, sin puntos ni comas.")
    sys.exit(2)
if len(token) != 32:
    print("El token tiene que tener 32 caracteres y este tiene", len(token))
    sys.exit(2)
if hasta < desde:
    print("<hasta> es menor que <desde>: no hay nada para probar.")
    sys.exit(2)
if modo == "milisegundos":
    desde, hasta = desde * 1000, hasta * 1000 + 999

try:
    from trabajo.busqueda import buscar
except ModuleNotFoundError:
    print("Falta trabajo/busqueda.py: corré antes python3 preparar.py")
    sys.exit(2)

inicio = time.perf_counter()
semilla, intentos = buscar(token, desde, hasta)
tiempo = time.perf_counter() - inicio

if semilla is None:
    print("No apareció. Intentos:", intentos)
else:
    print("Apareció con la semilla", semilla, "en el intento", intentos)
print("Tardó", round(tiempo, 2), "segundos")
