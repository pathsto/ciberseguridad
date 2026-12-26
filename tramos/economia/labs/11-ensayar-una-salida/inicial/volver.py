import csv
import json
import sys

nombre = sys.argv[1] if len(sys.argv) > 1 else "salida.csv"

with open("exportacion.json", encoding="utf-8") as archivo:
    antes = json.load(archivo)["inscripciones"]
with open(nombre, encoding="utf-8", newline="") as archivo:
    despues = list(csv.DictReader(archivo))

suma_antes = sum(fila["cuota"] for fila in antes)
suma_despues = sum(int(fila["cuota"]) for fila in despues)

print(f"exportacion.json: {len(antes)} registros, cuotas por {suma_antes}")
print(f"{nombre}: {len(despues)} registros, cuotas por {suma_despues}")
print("Coinciden" if (len(antes), suma_antes) == (len(despues), suma_despues) else "NO coinciden")
