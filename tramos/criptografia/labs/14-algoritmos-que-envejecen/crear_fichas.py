# Crea las claves de prueba y cinco fichas viejas, en la versión 1. Todo es inventado.
import os
import sys

from formato import TRABAJO, VIEJO, crear_claves, firmar_v1, guardar_claves, guardar_ficha

if os.path.exists(os.path.join(TRABAJO, "claves")):
    sys.exit("Ya hay fichas en trabajo/. Para empezar de nuevo, cambiale el nombre a la carpeta trabajo/claves.")

privadas = crear_claves()
guardar_claves(privadas)

hallazgos = [
    "vértebra, cuadrícula B4, capa 3",
    "diente, cuadrícula B5, capa 3",
    "costilla, cuadrícula C1, capa 2",
    "huella, cuadrícula C2, capa 5",
    "caparazón, cuadrícula D7, capa 4",
]
for numero, hallazgo in enumerate(hallazgos, start=1):
    ficha = firmar_v1(privadas[1], f"ficha {numero}: {hallazgo}")
    if numero == 4:
        # Alguien cambió la capa después de la firma. Puede ser un error de tipeo.
        ficha["datos"] = ficha["datos"].replace("capa 5", "capa 2")
    guardar_ficha(VIEJO, f"ficha-{numero}.json", ficha)
print("Cinco fichas en la versión 1, en trabajo/archivo-v1/")
