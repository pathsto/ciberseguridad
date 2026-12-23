"""Fabrica un token propio. Uso: python3 generar.py segundos|milisegundos|secrets"""
import sys
import time

from fabrica import con_secrets, con_semilla

modo = sys.argv[1] if len(sys.argv) == 2 else ""
ahora = time.time()  # segundos desde el 1 de enero de 1970, con decimales

if modo == "segundos":
    token = con_semilla(int(ahora))
elif modo == "milisegundos":
    token = con_semilla(int(ahora * 1000))
elif modo == "secrets":
    token = con_secrets()
else:
    print("Uso: python3 generar.py segundos|milisegundos|secrets")
    sys.exit(2)

# La hora se redondea para abajo a la media hora: quien busca no sabe el segundo.
aproximada = int(ahora) // 1800 * 1800
print("token:          ", token)
print("hora aproximada:", aproximada)
