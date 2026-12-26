import csv
import json

with open("exportacion.json", encoding="utf-8") as archivo:
    inscripciones = json.load(archivo)["inscripciones"]

columnas = list(inscripciones[0])

with open("salida.csv", "w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=columnas)
    escritor.writeheader()
    escritor.writerows(inscripciones)

print("Listo: salida.csv")
