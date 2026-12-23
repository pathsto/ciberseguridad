"""Muestra un registro en renglones cortos. Uso: python3 ver.py ARCHIVO

Deja afuera la hora, el modelo y el prompt, que están en el archivo.
"""
import json
import sys
from pathlib import Path

if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
    sys.exit("Decime un archivo de registro, por ejemplo: python3 ver.py registro.jsonl")
for renglon in Path(sys.argv[1]).read_text("utf-8").splitlines():
    linea = json.loads(renglon)
    resto = {c: v for c, v in linea.items() if c not in ("corrida", "paso", "hora", "modelo", "prompt", "hecho")}
    print(f"{linea['corrida']} {linea['paso']:>2} {linea['hecho']:<10}{json.dumps(resto, ensure_ascii=False)}")
