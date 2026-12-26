"""La copia del día. Simón la corre al cerrar: python3 copias/copiar.py"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import comun  # noqa: E402

destino = Path(__file__).resolve().parent / f"base-{comun.ahora()[:10]}.db"
shutil.copyfile(comun.RAIZ / comun.conexion()["base"], destino)
destino.chmod(0o644)
print(f"Copia lista: copias/{destino.name}")
