"""Guarda en aprobadas.json el hash de las definiciones que leíste y aceptás. Reemplaza la lista anterior.

python3 aprobar.py O-… O-… O-…
"""
import json
import sys

import control
import definiciones

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    guardadas = {}
    for nombre in sys.argv[1:]:
        servidor, definicion = definiciones.leer(nombre)
        try:
            guardadas[f"{servidor}/{definicion['name']}"] = control.huella(definicion)
        except NotImplementedError as falta:
            sys.exit(str(falta))
    (definiciones.AQUI / "aprobadas.json").write_text(json.dumps(guardadas, indent=2) + "\n", encoding="utf-8")
    for herramienta, guardada in guardadas.items():
        print(f"{herramienta}  {guardada[:12]}…")
