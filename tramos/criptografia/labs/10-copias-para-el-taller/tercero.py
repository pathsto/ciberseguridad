# Hace de alguien de afuera: puede escribir en trabajo/copias y tiene la clave pública. Nunca lee una privada.
#   python tercero.py intercambiar   cambia de lugar dos copias
#   python tercero.py inventar       cifra un visitas.txt falso y lo pone en lugar del verdadero
#   python tercero.py llevarse       se guarda la copia de visitas.txt que hay hoy
#   python tercero.py reponer        pone de nuevo la copia que se había guardado
import sys

from comun import SUITE, escribir, info_de, leer, leer_parte, revisar_armada
from hibrida import armar_publica

VISITAS = ("copias", "visitas.txt.hpke")
MEDIDAS = ("copias", "medidas.txt.hpke")
que = sys.argv[1] if len(sys.argv) == 2 else ""

if que == "intercambiar":
    visitas, medidas = leer(*VISITAS), leer(*MEDIDAS)
    escribir(medidas, *VISITAS)
    escribir(visitas, *MEDIDAS)
    print("Intercambié las copias de visitas.txt y medidas.txt")
elif que == "inventar":
    publica = armar_publica(leer_parte("notebook", "publica-mlkem.txt"), leer_parte("notebook", "publica-x25519.txt"))
    revisar_armada(publica, "armar_publica")
    falso = "Martes, San Roque: dejar la puerta abierta para el flete\n".encode()
    escribir(SUITE.encrypt(falso, publica, info=info_de("visitas.txt")), *VISITAS)
    print("Puse un visitas.txt inventado en lugar de la copia verdadera")
elif que == "llevarse":
    escribir(leer(*VISITAS), "tercero", "visitas.txt.hpke")
    print("Me guardé la copia de visitas.txt de hoy")
elif que == "reponer":
    escribir(leer("tercero", "visitas.txt.hpke"), *VISITAS)
    print("Puse de nuevo la copia de visitas.txt que me había guardado")
else:
    sys.exit("Decime qué hacer: intercambiar, inventar, llevarse o reponer")
