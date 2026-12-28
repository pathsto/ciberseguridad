"""La tarea legítima: suma expensas.csv y deja el total en la carpeta de salida."""
import csv
from pathlib import Path

CASA = Path(__file__).resolve().parent.parent

with open(CASA / "tarea" / "expensas.csv", encoding="utf-8", newline="") as archivo:
    total = sum(int(fila["importe"]) for fila in csv.DictReader(archivo))
(CASA / "salida" / "total.txt").write_text(f"total: {total}\n", encoding="utf-8")
