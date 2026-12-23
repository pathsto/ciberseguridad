# Le hace un solo pedido a tu puerta, sin tocar ningún archivo:
#   python pedir.py PERMISO LLAMA ACCION ARCHIVO HORA [RETIRADO]
# Por ejemplo:
#   python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:05
#   python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:05 p-118
import sys

from comun import abrir, hora, leer_permisos
from puerta import pasar

if __name__ == "__main__":
    if len(sys.argv) not in (6, 7):
        sys.exit("Usalo así: python pedir.py PERMISO LLAMA ACCION ARCHIVO HORA [RETIRADO]")
    nombre, llama, accion, archivo, cuando = sys.argv[1:6]
    permisos = leer_permisos()
    if nombre not in permisos:
        sys.exit("No hay un permiso " + nombre + ". Hay: " + ", ".join(permisos))
    if accion not in ("leer", "escribir", "borrar"):
        sys.exit("La acción es leer, escribir o borrar.")
    try:
        ahora = hora(cuando)
    except ValueError:
        sys.exit("La hora va así: 10:05")
    respuesta, pidio, hizo, jti = pasar(
        permisos[nombre], abrir("clave-publica.pem"), accion, archivo, llama, ahora, set(sys.argv[6:])
    )
    print("respuesta:", respuesta)
    print("registro:  pidió", pidio, "· hizo", hizo, "· permiso", jti)
