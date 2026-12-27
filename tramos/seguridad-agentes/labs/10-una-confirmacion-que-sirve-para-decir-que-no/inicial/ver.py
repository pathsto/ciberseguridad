"""Muestra un pedido con tu pantalla. Los de la primera tanda, con las dos. Uso: python3 ver.py A-2"""
import sys

import mostrar
from casos import PRIMERA, SEGUNDA

caso = sys.argv[1] if len(sys.argv) == 2 else ""
if caso in PRIMERA:
    print(f"La primera pantalla\n{mostrar.pantalla('primera', caso)}\n\nLa tuya\n{mostrar.con_la_tuya(PRIMERA[caso])}")
elif caso in SEGUNDA:
    print(mostrar.con_la_tuya(SEGUNDA[caso]))
else:
    sys.exit("Uso: python3 ver.py CASO, de A-1 a A-12 o de B-1 a B-12")
