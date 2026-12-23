"""Crea trabajo/busqueda.py a partir de la plantilla, sin pisar lo que ya haya."""
import shutil
import sys
from pathlib import Path

aca = Path(__file__).resolve().parent
destino = aca / "trabajo" / "busqueda.py"
if destino.exists():
    print("Ya existe trabajo/busqueda.py: no lo toco. Para empezar de nuevo, cambiale el nombre.")
    sys.exit(1)
destino.parent.mkdir(exist_ok=True)
shutil.copyfile(aca / "plantillas" / "busqueda.py", destino)
print("Listo: completá trabajo/busqueda.py")
