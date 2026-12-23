# Adelanta el reloj simulado: python3 reloj.py 15
import sys

import mesa

if len(sys.argv) != 2 or not sys.argv[1].isdecimal():
    sys.exit("Uso: python3 reloj.py MINUTOS")
mesa.cambiar("UPDATE reloj SET minuto = minuto + ?", (int(sys.argv[1]),))
print("Son las", mesa.hora(mesa.ahora()))
